# دليل النشر السريع على PythonAnywhere

## 🚀 الطريقة السريعة (10 دقائق)

### 1. حساب مجاني
- سجل في [pythonanywhere.com](https://www.pythonanywhere.com)
- اختر خطة "Beginner" المجانية

### 2. رفع المشروع
```bash
# في PythonAnywhere console
git clone https://github.com/username/repository.git
# أو ارفع الملفات يدوياً
```

### 3. تثبيت المكتبات
```bash
pip install Django==4.2 Pillow==11.0.0 django-crispy-forms==2.1 crispy-bootstrap5==0.7 python-decouple==3.8
```

### 4. إعداد الموقع
1. Dashboard → Web → Add new web app
2. اختر Django + Python 3.9
3. اختر اسم النطاق
4. في WSGI file، ضع:
```python
import os, sys
path = '/home/yourusername/project'
if path not in sys.path: sys.path.append(path)
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### 5. تشغيل
```bash
python manage.py migrate
python manage.py collectstatic --noinput
```
اضغط "Reload" web app

### ✅ انتهى!
موقعك يعمل على: `https://yourname.pythonanywhere.com`

## 📱 ميزات الخطة المجانية:
- Django مدعوم مباشرة
- قاعدة بيانات SQLite
- 524KB ذاكرة (كافي للمواقع البسيطة)
- SSL مجاني
