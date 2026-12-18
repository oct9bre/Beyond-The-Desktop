import pandas as pd
import numpy as np
from pathlib import Path

def generate_sample_data():
    # 1. توليد بيانات (200 نقطة ضغط)
    rows = 200
    pressure = np.random.normal(100, 10, rows) # توزيع طبيعي
    
    # إضافة قيم "خبيثة" لاختبار التنظيف لاحقاً (Cleaning Test)
    pressure[5] = -999  # قيمة سالبة مستحيلة
    pressure[50] = 1500 # ضغط انفجاري شاذ
    
    df = pd.DataFrame({
        'sensor_id': 'HYD-001',
        'timestamp': pd.date_range(start='2026-01-23', periods=rows, freq='min'),
        'reading': pressure
    })

    # 2. تحديد المسار (الذهاب للمجلد المجاور)
    # نحن في: pulse_engine/pulse_engine.py
    # نريد الذهاب إلى: HydraulicAnalyzer/data/raw/
    current_dir = Path(__file__).resolve().parent
    target_path = current_dir.parent / "HydraulicAnalyzer" / "data" / "raw" / "raw_pulses.csv"

    # 3. التأكد من وجود المجلد قبل الحفظ
    target_path.parent.mkdir(parents=True, exist_ok=True)

    # 4. الحفظ
    df.to_csv(target_path, index=False)
    print(f"✅ تم ضخ البيانات التجريبية في: {target_path}")

if __name__ == "__main__":
    generate_sample_data()