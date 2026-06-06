# 🐳 CGP Project - Docker Setup Guide

دليل تشغيل المشروع باستخدام Docker على Mac.

---

## 📦 الملفات المُنشأة

ضع هذه الملفات في **المجلد الرئيسي** للمشروع `~/Downloads/cgp-project/`:

```
cgp-project/
├── app.py
├── config.py
├── requirements.txt
├── seed.py
├── models/
├── routes/
├── templates/
├── static/
├── database/
├── Dockerfile          ← جديد ✨
├── docker-compose.yml  ← جديد ✨
└── .dockerignore       ← جديد ✨
```

---

## 🚀 خطوات التشغيل

### الخطوة 1: تأكد إن Docker Desktop شغّال

افتح **Docker Desktop** على الـ Mac وتأكد إنه running (الأيقونة في الـ menu bar).

تحقق من الـ terminal:
```bash
docker --version
docker info
```

---

### الخطوة 2: روح لمجلد المشروع

```bash
cd ~/Downloads/cgp-project
```

---

### الخطوة 3: ابني وشغّل الـ container (أمر واحد!)

```bash
docker-compose up --build -d
```

**شرح الأمر:**
- `up` → يشغّل الـ services
- `--build` → يبني الـ image من Dockerfile
- `-d` → يشغّل في الخلفية (detached mode)

⏳ أول مرة بياخذ 2-3 دقائق (تنزيل Python image + تثبيت packages).

---

### الخطوة 4: تعبئة قاعدة البيانات (أول مرة فقط)

```bash
docker exec -it cgp_flask_app python seed.py
```

ستظهر رسالة:
```
✅  Database seeded successfully!
──────────────────────────────────
  Admin  : admin@cgp.com  / admin123
  User   : user@cgp.com   / user123
  Mentor : sara@cgp.com   / mentor123
```

---

### الخطوة 5: افتح المشروع في المتصفح

🌐 **http://localhost:5050**

---

## 🔧 أوامر مفيدة

### عرض الـ logs (مهم لو فيه مشكلة)
```bash
docker-compose logs -f
```

### إيقاف المشروع
```bash
docker-compose down
```

### إعادة تشغيل بدون rebuild
```bash
docker-compose restart
```

### إعادة بناء كامل (بعد تغيير الكود)
```bash
docker-compose down
docker-compose up --build -d
```

### دخول الـ container (للـ debugging)
```bash
docker exec -it cgp_flask_app bash
```

### حذف كل شي والبدء من جديد
```bash
docker-compose down -v
docker-compose up --build -d
```

---

## ⚙️ Development Mode (تطوير مباشر بدون rebuild)

لو تبي الكود يتحدث تلقائياً عند التغيير:

1. افتح `docker-compose.yml`
2. شيل التعليقات `#` من الـ volumes في القسم المُعلَّم
3. غيّر الـ CMD في `Dockerfile` إلى:
   ```dockerfile
   CMD ["python", "app.py"]
   ```
4. شغّل: `docker-compose up --build`

---

## 🐛 حل المشاكل الشائعة

### ❌ "port 5050 already in use"
شخص ثاني ياخذ البورت. تحقق:
```bash
lsof -i :5050
```
أو غيّر البورت في `docker-compose.yml` (مثلاً 5051:5050).

### ❌ "permission denied" على database
```bash
chmod -R 777 database/
```

### ❌ التطبيق ما يرد
شوف الـ logs:
```bash
docker-compose logs cgp_app
```

---

## 📊 معلومات تقنية

| العنصر | القيمة |
|--------|--------|
| **Container Name** | `cgp_flask_app` |
| **Network** | `cgp_network` |
| **Host Port** | `5050` |
| **Container Port** | `5050` |
| **Database** | SQLite (`./database/cgp.db`) |
| **Server** | Gunicorn (2 workers) |

---

## 🔐 بيانات الدخول الافتراضية

| الدور | البريد | كلمة المرور |
|-------|--------|-------------|
| Admin | admin@cgp.com | admin123 |
| User | user@cgp.com | user123 |
| Mentor | sara@cgp.com | mentor123 |

⚠️ **مهم:** غيّر الـ `SECRET_KEY` في `docker-compose.yml` قبل النشر للإنتاج.
