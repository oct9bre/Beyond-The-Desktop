import logging
from pathlib import Path

# 1. إنشاء الـ Logger الأساسي
logger = logging.getLogger("PulseLogger")
logger.setLevel(logging.DEBUG) # نجعل المدخلات مفتوحة للجميع

# 2. إنشاء "سيف" للملف (File Handler)
curr_dir = Path(__file__).resolve().parent
file_handler = logging.FileHandler(curr_dir / "master.log", encoding='utf-8')
file_handler.setLevel(logging.ERROR) # لا يحفظ في الملف إلا الأخطاء الكبيرة!

# 3. إنشاء "سيف" للشاشة (Stream Handler)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO) # يطبع المعلومات العادية في الشاشة

# 4. ربط السيوف بالـ Logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# 5. التجربة!
logger.info("هذه ستظهر في الشاشة فقط")
logger.error("هذه ستظهر في الشاشة وفي الملف أيضاً!")