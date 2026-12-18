import pandas as pd
import numpy as np
from modules.logger_config import setup_logger

def clean_data(raw_data:pd.DataFrame, z_threshold=3)->pd.DataFrame:
    # 1. إنشاء نسخة من البيانات للعمل عليها (لا تلمس البيانات الخام!)
    df_clean = raw_data.copy()
    #Haneling negaives
    negative_mask = df_clean["RS_01"] < 0
    df_clean.loc[negative_mask, "RS_01"] = np.nan
    #Handling Outliers
    mean=df_clean["RS_01"].mean()
    std=df_clean["RS_01"].std()
    z_score=(df_clean["RS_01"]-mean)/std
    outliner_mask=z_score > z_threshold
    df_clean.loc[outliner_mask,"RS_01"]=np.nan
    df_clean["RS_01"]=df_clean["RS_01"].interpolate(method="linear")

    return df_clean






