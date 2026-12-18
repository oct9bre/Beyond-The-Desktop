import logging
from pathlib import Path


def setup_logger(module_name):
    logger = logging.getLogger(module_name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        my_format = logging.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
        curr_dir = Path(__file__).resolve().parent

        # File Handler (سجل لكل العمليات)
        file_handler=logging.FileHandler(curr_dir/f'{module_name}.log')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(my_format)
        
        # Console Handler (للتحذيرات فقط)
        console_handler=logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        console_handler.setFormatter(my_format)

        # Distruber
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger


