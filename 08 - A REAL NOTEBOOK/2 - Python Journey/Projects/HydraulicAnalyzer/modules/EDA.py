import scipy
import numpy as np
import pandas as pd
from modules.logger_config import setup_logger

def seteda(df_data:pd.DataFrame)->pd.DataFrame:
    logger=setup_logger('eda')
    df_rain=df_data[["RS_01"]].copy()
    #mean
    mean=df_rain["RS_01"].mean()
    #median
    median=df_rain["RS_01"].median()
    #trimed mean
    trimed_mean=scipy.stats.trim_mean(df_rain["RS_01"],0.1)
    #devitaion
    mean_deviation=df_rain["RS_01"]-mean
    median_deviation=df_rain["RS_01"]-median

    #scale
    std=df_rain["RS_01"].std()
    #mad
    mad=np.abs(np.median(median_deviation))
    if mad == 0:
        logger.warning("MAD is zero! More than 50% of data is identical. Using a fallback scale.")
        # نستخدم قيمة صغيرة جداً لمنع القسمة على صفر، أو نستخدم الـ Mean Absolute Deviation كبديل
        mad = 1e-9
    #standarizaion
    df_rain['z_score']= mean_deviation/std
    df_rain['mz_score']=0.6745*((median_deviation)/mad)
    #comparisson and 
    df_rain['score_diff'] = np.abs(df_rain['z_score'] - df_rain['mz_score'])

    deceptive_mask=(df_rain["mz_score"] > 3.5) & (df_rain["z_score"] < 2)
    deceptive_point=df_rain.loc[deceptive_mask,'score_diff']
    deceptive_count=sum(deceptive_mask)
    #
    if deceptive_count > 0:
        logger.warning(f"Analysis Complete | Found {deceptive_count} deceptive outliers!")
        logger.info(f"Max Difference between Z and MZ: {df_rain['score_diff'].max():.2f}")
        
    else:
        logger.info("Analysis Complete | Z and MZ scores are consistent.")
    return df_rain






