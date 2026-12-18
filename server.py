from fastapi import FastAPI, APIRouter, Depends, HTTPException, Header, BackgroundTasks, status
from pydantic import BaseModel
import logging
import uvicorn
import config
from worker import execute_browser_redeem

logging.basicConfig(level=logging.INFO)
app = FastAPI()
router = APIRouter(prefix="/jobs")

processed_keys = set()

class ManualRedeemRequest(BaseModel):
    user_id: str
    reward_code: str
    reason: str = "Bot request"

def verify_token(authorization: str = Header(...)):
    if authorization != f"Bearer {config.API_SECRET_TOKEN}":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Unauthorized")

@router.post("/manual-redeem", status_code=status.HTTP_202_ACCEPTED, dependencies=[Depends(verify_token)])
async def trigger_manual_redeem(
    payload: ManualRedeemRequest,
    background_tasks: BackgroundTasks,
    idempotency_key: str = Header(..., alias="Idempotency-Key")
):
    if idempotency_key in processed_keys:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Duplicate request")
    
    processed_keys.add(idempotency_key)
    background_tasks.add_task(execute_browser_redeem, payload.user_id, payload.reward_code)
    
    return {"status": "queued", "idempotency_key": idempotency_key}

@router.get("/health")
async def health_check():
    return {"status": "running"}

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host=config.API_HOST, port=config.API_PORT)
