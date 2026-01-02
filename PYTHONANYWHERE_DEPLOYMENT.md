# دليل النشر على PythonAnywhere (مجاني)

## الخطوة 1: إنشاء حساب
1. اذهب إلى [pythonanywhere.com](https://www.pythonanywhere.com)
2. سجل حساب مجاني "Beginner"
3. تأكيد البريد الإلكتروني

## الخطوة 2: إعداد المشروع
1. من Dashboard اذهب إلى "Web" tab
2. اضغط "Add a new web app"
3. اختر:
   - Framework: Django
   - Python version: 3.9 أو أحدث
   - Domain: اختر اسم فريد (مثل: yourname.pythonanywhere.com)

## الخطوة 3: رفع الملفات
### الطريقة الأولى: Git (موصى به)
```bash
# في PythonAnywhere console
git clone https://github.com/yourusername/yourproject.git
cd yourproject
```

### الطريقة الثانية: رفع يدوي
1. اضغط "Files" tab
2. ارفع مجلد المشروع كـ zip
3. استخرج الملفات

## الخطوة 4: إعداد الـ Virtual Environment
```bash
# في PythonAnywhere console
mkvirtualenv --python=/usr/bin/python3.9 myproject
pip install -r requirements_prod.txt
```

## الخطوة 5: تعديل الإعدادات
1. افتح `config/settings.py`
2. غير `DEBUG = False`
3. أضف اسم النطاق لـ `ALLOWED_HOSTS`:
```python
ALLOWED_HOSTS = ['yourname.pythonanywhere.com']
```

## الخطوة 6: إعداد قاعدة البيانات
```bash
# في PythonAnywhere console
python manage.py migrate
python manage.py collectstatic --noinput
```

## الخطوة 7: إعداد WSGI
1. من "Web" tab اضغط "WSGI configuration file"
2. استبدل المحتوى بـ:
```python
import os
import sys

path = '/home/yourusername/yourproject'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

## الخطوة 8: تشغيل الموقع
1. اضغط "Reload" web app
2. افتح الرابط: `https://yourname.pythonanywhere.com`

## ملاحظات هامة:
- الملفات الثابتة تعمل تلقائياً
- قاعدة البيانات SQLite تعمل مباشرة
- لا حاجة لإعداد Nginx أو Gunicorn
- يمكنك رفع ملفات في مجلد `media/`

## مشاكل شائعة وحلول:
1. **500 Error**: تحقق من ملفات الـ logs
2. **Static files not loading**: شغل `collectstatic` مرة أخرى
3. **Database error**: تأكد من صلاحيات الملفات

## تحسينات إضافية:
- ربط نطاق خاص (مدفوع)
- استخدام PostgreSQL (مدفوع)
- إضافة SSL certificate (مجاني)
