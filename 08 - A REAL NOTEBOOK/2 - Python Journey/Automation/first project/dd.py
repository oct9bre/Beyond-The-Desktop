from pathlib import Path
import pandas as pd

def clean_and_process_water_data(readings_path, prices_path):
    """
    تأخذ مسارات الملفات، تنظفها، تدمجها، وتخرج تقريرًا جاهزًا.
    """
    # 1. قراءة البيانات
    df_reading = pd.read_csv(readings_path)
    df_prices = pd.read_csv(prices_path)

    # 2. التنظيف (الذي أبدعت فيه)
    df_prices["Region_Name"] = df_prices["Region_Name"].astype("category")
    df_reading["Region"] = df_reading["Region"].str.strip().str.title().astype("category")

    # 3. الربط والمعالجة
    df_combined = df_reading.merge(df_prices, how="inner", left_on="Region", right_on="Region_Name")
    df_combined["Usage"] = df_combined["Usage"].fillna(0)
    
    # 4. إضافة منطق الأقنعة (Hacks)
    maintenance_mask = (df_combined["Usage"] == 0) | (df_combined["Usage"] > 1000)
    df_combined["Status"] = "Good"
    df_combined.loc[maintenance_mask, "Status"] = "Needs Check"

    return df_combined

# --- الجزء الذي سألت عنه: البحث التلقائي عن المسارات ---
# Path(__file__).parent تعني: "ابحث في المجلد الذي يتواجد فيه هذا السكريبت حالياً"
base_dir = Path(__file__).parent 
readings_file = base_dir / "data" / "raw" / "readings.csv"
prices_file = base_dir / "data" / "raw" / "prices.csv"

# تشغيل الدالة
final_df = clean_and_process_water_data(readings_file, prices_file)