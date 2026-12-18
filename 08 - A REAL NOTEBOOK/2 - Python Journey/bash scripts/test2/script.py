#%%
import subprocess
from dataclasses import dataclass
import sys
from pathlib import Path
import csv
@dataclass
class Dam:
    id: str
    name: str
    level: float

    def check_status(self):
        return "High" if self.level > 100 else "Normal"

# 1. استخدام sed لتنظيف البيانات (كما فعلت في Bash)
# سنقوم بحذف الكلمات الزائدة ونبقي القيم فقط مفصولة بفاصلة

curr_dir=Path(__file__).resolve().parent

file_path=(curr_dir/"clean_data.csv")

with open (file_path,"r") as file:
    reader=csv.reader(file)
    for row in reader:
        dam_obj = Dam(row[0], row[1], float(row[2]))

        print(f"Dam: {dam_obj.name} | Status: {dam_obj.check_status()}")

for line in sys.stdin:
    line = line.strip()
    if line:
        data = line.split(',')
        d = Dam(data[0], data[1], float(data[2]))
        print(f"Streamed Dam: {d.name} -> Level: {d.level}")
#%%
# 2. تحويل السطر النظيف إلى كائن Dataclass

