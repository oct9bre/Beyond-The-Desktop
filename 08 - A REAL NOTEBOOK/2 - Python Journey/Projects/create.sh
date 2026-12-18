#!/bin/bash

# المسار الرئيسي لمشاريعك
BASE_PATH="/mnt/c/Users/User/Desktop/Python course/Projects"

# 1. الدخول للمسار أو الخروج في حال الفشل
cd "$BASE_PATH" || { echo "Error path not found"; exit 1; }

# 2. إنشاء هيكل المشروع الذكي (بناءً على أفكارك)
# {models,data,reports} ستقوم بإنشاء 3 مجلدات دفعة واحدة
read -p "Enter Project Name: " PROJ_NAME

mkdir -p "$PROJ_NAME"/{models,scripts,data_raw,data_clean,reports}

# 3. إنشاء ملفات البداية إذا لم تكن موجودة
touch "$PROJ_NAME/models"/logger_setup.py
touch "$PROJ_NAME/reports"/report.md
touch "$PROJ_NAME/data_raw"/raw_data.py
touch "$PROJ_NAME/data_clean"/clean_data.py
touch "$PROJ_NAME"/{README.md,main.py,.gitignore} 

echo "✅ $PROJ_NAME Project file is ready" 

read -p "Add it to git (y/n): " CHOISE

if [[ "$CHOISE" == "y" || "$CHOISE" == "Y" ]]; then
    cd "$PROJ_NAME" && git init
    echo "Git repository initialized!"
    cd ..
else echo "No git :'( "
fi

code "$BASE_PATH/$PROJ_NAME"

