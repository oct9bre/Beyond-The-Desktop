#%%
import pandas as pd
from pathlib import Path
#from logger_setup import logger

#%%
curr_dir=Path(__file__).resolve().parent.parent

data_file=(curr_dir/"data_clean"/"clean_data.csv")
try:
    data=pd.read_csv(data_file)
except FileNotFoundError:
    #logger.critical("File Not Found")
    pass#pasjust for now i will log later

df_data=pd.DataFrame(data)
#logger.info("Data loaded Succesfully")

df_data["Date"]=pd.to_datetime(df_data.iloc[:,0])
#logger.info("Data Ready for analysing")
df_data=df_data.drop(columns=["YYYY-MM-DD","hh:mm"])
#logger.info("Deleted Uselles Collumns:["YYYY-MM-DD","hh:mm"]")
expected_days = (df_data["Date"].max() - df_data["Date"].min()).days + 1
actual_rows=len(df_data)

if expected_days==actual_rows:
    #logger.info("Contunenty is Complecte!")
    print(1)
else:
    #logger.warning("There is: {abs(expected_days-actual_rows)} missing Days")
    pass
df_data.columns=df_data.columns.str.strip()
# 1. تنظيف القيم المستحيلة
df_data["Value"] = pd.to_numeric(df_data["Value"], errors='coerce') # تحويل أي نص غريب لـ NaN
df_data.loc[df_data["Value"] < 0, "Value"] = pd.NA

# 2. تقرير جودة البيانات (للـ Logger الخاص بك لاحقاً)
missing_percentage = df_data["Value"].isna().mean() * 100
# logger.warning(f"بيانات مفقودة بنسبة: {missing_percentage:.2f}%")
yearly_quality=df_data.groupby(df_data["Date"].dt.year)["Value"].count()/365*100
good_years = yearly_quality[yearly_quality > 85]
print(f"لديك {len(good_years)} سنة صالحة للدراسة من أصل {len(yearly_quality)} سنة.")
valid_years_list = good_years.index.tolist()
df_filtered = df_data[df_data['Date'].dt.year.isin(valid_years_list)]
annual_maxima = df_filtered.groupby(df_filtered['Date'].dt.year)['Value'].max()
print(annual_maxima)

# تحويل البيانات إلى DataFrame
data = {
    'Year': [1979, 1980, 1995, 1996, 1997, 1998, 1999, 2000],
    'Qmax': [687.83, 439.82, 133.90, 237.50, 355.00, 84.12, 124.993, 289.707]
}
df_gumbel = pd.DataFrame(data)

# 1. الترتيب التنازلي
df_gumbel = df_gumbel.sort_values(by='Qmax', ascending=False).reset_index(drop=True)

# 2. إضافة الرتبة (m)
df_gumbel['Rank'] = df_gumbel.index + 1

# 3. حساب فترة التكرار (T) بسنوات
n = len(df_gumbel)
df_gumbel['Return_Period'] = (n + 1) / df_gumbel['Rank']


print(df_gumbel[['Year', 'Qmax', 'Return_Period']])


import matplotlib.pyplot as plt
import numpy as np

# حساب المتغير المختزل (Reduced Variate) لتمثيل خط غامبل المستقيم
df_gumbel['y_v'] = -np.log(-np.log(1 - (1/df_gumbel['Return_Period'])))

# رسم البيانات الحقيقية (النقاط)
plt.figure(figsize=(10, 6))
plt.scatter(df_gumbel['Return_Period'], df_gumbel['Qmax'], color='red', label='Data Points (Sidi Belatar)')

# إعدادات المحاور (استخدام مقياس لوغاريتمي لفترة التكرار يسهل القراءة)
plt.xscale('log')
plt.xlabel('Return Period (Years)')
plt.ylabel('Discharge Q (m3/s)')
plt.title('Gumbel Distribution - Oued Chelif')
plt.grid(True, which="both", ls="-", alpha=0.5)
plt.legend()

plt.show()


import numpy as np

# قيمك العظمى الثمانية
q_max_values = np.array([687.83, 439.82, 355.00, 289.707, 237.50, 133.90, 124.993, 84.12])

def estimate_gumbel_flood(return_period, data):
    mu = np.mean(data)
    sigma = np.std(data, ddof=1)
    
    # معامل غامبل المختزل بناءً على فترة التكرار
    y_t = -np.log(-np.log(1 - 1/return_period))
    
    # ملاحظة: للمشاريع الأكاديمية الدقيقة نستخدم قيم Sn و Yn من جداول غامبل بناءً على n=8
    # هنا سنستخدم الصيغة المبسطة للتوضيح
    # Q_t = mu + K * sigma
    
    # (هذا مثال تقريبي، في دراستك استخدم قيم الجداول)
    K = (y_t - 0.4843) / 0.9043  # قيم تقريبية لـ n=8
    return mu + K * sigma

q_50 = estimate_gumbel_flood(50, q_max_values)
q_100 = estimate_gumbel_flood(100, q_max_values)

print(f"فيضان الـ 50 سنة المتوقع: {q_50:.2f} m3/s")
print(f"فيضان الـ 100 سنة المتوقع: {q_100:.2f} m3/s")
