#!/bin/bash

# إنشاء المجلد الرئيسي للمشروع
mkdir -p hydro_dz

# الدخول إلى المجلد
cd hydro_dz

# إنشاء ملف __init__.py الرئيسي والملفات الأساسية في الجذر
# touch __init__.py factory.py config.py

# إنشاء مجلد core وملفاته
mkdir -p core
touch core/__init__.py core/constants.py core/units.py core/exceptions.py

# إنشاء مجلد hydraulics وملفاته (المحرك العلمي)
mkdir -p hydraulics
touch hydraulics/__init__.py hydraulics/surface.py hydraulics/pressurized.py hydraulics/groundwater.py

# إنشاء مجلد models وملفاته (الكلاسات البرمجية)
mkdir -p models
touch models/__init__.py models/shapes.py models/pumps.py models/wells.py

# إنشاء مجلد hydrology وملفاته (خاص بالجزائر والـ PFE)
mkdir -p hydrology
touch hydrology/__init__.py hydrology/rainfall.py hydrology/runoff.py

echo "✅ Boom! الهيكل التنظيمي لمشروع hydro_dz جاهز تماماً."