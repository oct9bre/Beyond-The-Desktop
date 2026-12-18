import pandas as pd
from ingestion import load_all_raw_data
def basic_cleaning(df: pd.DataFrame):
    """
    الدرع الأول: تنظيف البيانات من القيم المستحيلة في الفيزياء
    """
    if df is None: return None
    # نسخة للعمل عليها
    clean_df = df.copy()
    
    # 1. تحويل عمود القراءات إلى أرقام حصراً
    # errors='coerce' ستحول "error" و "98.62" وأي نص إلى NaN تلقائياً
    clean_df['reading'] = pd.to_numeric(clean_df['reading'], errors='coerce')
    
    # 2. التخلص من أي صف يحتوي على NaN (سواء كانت مفقودة أصلاً أو تحولت بسبب الخطأ)
    clean_df = clean_df.dropna(subset=['reading'])
    
    # 3. الدرع الفيزيائي: Boolean Masking
    # استبعاد السالب واستبعاد الانفجارات (أكبر من 1000)
    logical_mask = (clean_df['reading'] >= 0) & (clean_df['reading'] <= 1000)
    clean_df = clean_df[logical_mask]
    
    return clean_df

#[2] تجربة الدرع على البيانات الحقيقية
# 1. احصل على "خزانة" البيانات
data_vault = load_all_raw_data()

# 2. اختر أحد الملفات (مثلاً raw_pulses)
raw_df = data_vault["raw_pulses"]

# 3. مرره عبر الدرع (Cleaning)
clean_df = basic_cleaning(raw_df)

# 4. النتيجة (التفتيش)
print(f"📏 قبل التنظيف: {len(raw_df)} صف")
print(f"✨ بعد التنظيف: {len(clean_df)} صف")
print(f"🗑️ عدد النقاط التي تم التخلص منها: {len(raw_df) - len(clean_df)}")
