import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
from modules.logger_config import setup_logger
logger=setup_logger('Ingestion')
def ingestion_data():
    #ingersting raw data
    try: 
        curr_dir=Path(__file__).resolve().parent.parent
        raw_data_file=curr_dir/"data/raw/Potsdam_Station.txt"
        #turnung txt data to a dataframe
        logger.info(f"Attempting to process file:{raw_data_file}")
        df_data=pd.read_csv(raw_data_file,sep=";")
        # حساب عدد القيم المفقودة قبل التغيير لتوثيقها
        missing_count = (df_data["RTH_01"] == -999).sum()
        if missing_count > 0:
            logger.warning(f"Found {missing_count} missing entries (-999) in RTH_01. Replacing with NaN.")
        #pre cleaning
         #   logger.warning('Found Empty Read in collumn: RTH_01..Procced to Clean it')
        df_data["RTH_01"] = df_data['RTH_01'].replace(-999,np.nan)
        df_data["RWH_01"] = df_data['RWH_01'].replace(-999,np.nan)
        logger.info(f'{df_data["RTH_01"].count()}from RTH_01 Values Replaceed now')

        if "eor" in df_data.columns:
            df_data = df_data.drop(columns="eor") 
            logger.info("Metadata column 'eor' removed.")
        df_data["MESS_DATUM_BEGINN"] = pd.to_datetime(df_data["MESS_DATUM_BEGINN"],format='%Y%m%d%H%M')
        df_data["MESS_DATUM_ENDE"] = pd.to_datetime(df_data["MESS_DATUM_ENDE"], format='%Y%m%d%H%M')
        logger.info(f'Changet Columns MESS_DATUM To Datetime Format')
        df_data.set_index("MESS_DATUM_BEGINN", inplace=True)
        df_data.sort_index(inplace=True)
        logger.info(f"Ingestion successful. Rows: {len(df_data)}, Columns: {list(df_data.columns)}")
        return df_data
    except FileNotFoundError:
        # لاحظ هنا نستخدم الـ logger الذي عرفناه في البداية
        logger.error(f"Critical Error: File not found at {raw_data_file}")
        return None 
    except Exception as e:
        logger.error(f"Unexpected error during ingestion: {e}")
        return None

    

def basic_info(df_data:pd.DataFrame):
    if df_data is None:
        logger.error("Basic Info failed: DataFrame is None")
        return
    null_sum=df_data.isna().sum()
    time_span = df_data.index[-1] - df_data.index[0]

    logger.info(f"Data Summary | Total Missing: {null_sum} | Time Span: {time_span}")
    # تحويل البيانات من دقائق إلى ساعات وأخذ القيمة العظمى فقط
    df_hourly = df_data['RS_01'].resample('h').max()
    # الآن لنرى أكبر 10 ساعات مطراً في هذا الشهر
    top_rain = df_hourly.sort_values(ascending=False).head(5)
    logger.info(f"Top 5 heavy rain hours:\n{top_rain}")
    return None




