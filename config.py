import os

# 1. إعدادات الخادم الداخلي الذي سيتصل به بوتك
API_HOST = "0.0.0.0"
API_PORT = int(os.getenv("PORT", 8000))
API_SECRET_TOKEN = os.getenv("API_SECRET_TOKEN", "CHANGE_THIS_TO_A_STRONG_SECRET_KEY")

# 2. الرابط الوحيد للموقع المستهدف
TARGET_URL = os.getenv("TARGET_URL", "https://www.midasbuy.com/midasbuy/qa/buy/pubgm#/pages/shop/redeem") # <-- ضع رابط موقعك هنا
SESSION_FILE = "auth_state.json"

# 3. أسماء الحقول والأزرار في صفحة الموقع المستهدف (CSS Selectors)
SELECTOR_USER_INPUT = "#user-id-input"      # حقل إدخال معرف المستخدم أو اللاعب
SELECTOR_CODE_INPUT = "#reward-code-input"  # حقل إدخال كود الاسترداد (إن وجد)
SELECTOR_SUBMIT_BTN = "#redeem-submit-btn"  # زر التأكيد أو الشحن
