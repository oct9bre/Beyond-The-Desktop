 #!/usr/bin/python3

import sys
from pathlib import Path
import logging

logger=logging.getLogger('Status')
logger.setLevel(logging.DEBUG)

my_format=logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')

curr_dir=Path(__file__).resolve().parent

file_handler=logging.FileHandler(curr_dir/'Sensor.log')
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(my_format)

console_handler=logging.StreamHandler()
console_handler.setLevel(logging.WARNING)
console_handler.setFormatter(my_format)

logger.addHandler(file_handler)
logger.addHandler(console_handler)

try:
    if not curr_dir.exists():
        raise FileNotFoundError(f"File Not Found")
except FileNotFoundError as fnf:
    logger.critical(f"{fnf}")
def check_sensor(value):
    try:
        value = float(value)
        if value > 100 or value < 0:
            raise ValueError(f"Invalid Data")
        if value <= 100 >=0 :
            logger.info(f"Value Checked !{value}")
    except ValueError as ve:
        logger.warning(f'{ve}')
    except Exception:
        logger.critical("Somthig Went Wrong..Fix me !!")

check_sensor(25)
check_sensor(150) # سيولد Warning
check_sensor(50)
check_sensor("fff")
