import sys
import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime
import modules.ingestion as ing
import modules.mycleaning as clean
import modules.EDA as eda

def  runsystem():
    try:
        print("1. جارٍ معالجه البيانات...")
        raw_data = ing.ingestion_data()
        print("1. جارٍ تنظيف البيانات...")
        clean_data = clean.clean_data(raw_data)
        print("1. جارٍ تحليل القيم الشاذه البيانات...")
        eda_data = eda.seteda(clean_data)
        print('✅ تم تنفيذ المشروع بنجاح')
    except Exception as e:
        # هنا نخبر النظام أن هناك خطأ ونرسله للـ Logger
        print(f"❌ فشل النظام في المرحلة: {str(e)}")
        # هذا السطر مهم جداً لـ Bash ليعرف أن البرنامج فشل
        sys.exit(1)

if __name__ == "__main__":
    runsystem()
    

    