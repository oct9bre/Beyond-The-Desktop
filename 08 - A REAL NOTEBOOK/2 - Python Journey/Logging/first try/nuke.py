import logging
from pathlib import Path

curr_dir = Path(__file__).resolve().parent

# 1. إنشاء الـ Logger
logger = logging.getLogger("NukeLog")
logger.setLevel(logging.DEBUG)

# 2. إنشاء التنسيق (The Formatter)
# هنا نحدد كيف ستبدو الرسالة
my_format = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')

# 3. إعداد الـ File Handler
file_handler = logging.FileHandler(curr_dir / "Nuke.log", encoding='utf-8')
file_handler.setLevel(logging.DEBUG)
file_handler.setFormatter(my_format) # نلبس الملف "الزي الرسمي"

# 4. إعداد الـ Console Handler (للشاشة)
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.WARNING)
console_handler.setFormatter(my_format) # نلبس الشاشة نفس الزي

# 5. الربط
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# التجربة
logger.warning("The Station is at RISK")
logger.debug("Working..")
