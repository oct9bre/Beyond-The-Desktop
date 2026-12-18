import logging
from pathlib import Path

curr_dir=Path(__file__).resolve().parent

logging.basicConfig(
    filename=curr_dir/"info.log",level=logging.INFO,encoding='utf-8',
    format='%(asctime)s | %(levelname)s | %(message)s') 

logging.debug("أنا رسالة دي باج")
logging.info("أنا رسالة إنفو")
logging.warning("انتبه! هذا تحذير")
logging.error("خطأ كبير!")
logging.critical("النظام ينهار!")
print(f"بدون: {Path(__file__).parent}")
print(f"مع: {Path(__file__).resolve().parent}")