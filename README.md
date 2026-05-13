# Appointment System API

نظام حجز مواعيد طبية مبني على FastAPI.

## المتطلبات
- Python 3.11+
- PostgreSQL
- Redis

## التثبيت

```bash
# 1. استنسخ الريبو
git clone https://github.com/your-username/appointment-system.git
cd appointment-system

# 2. أنشئ virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. ثبت المكتبات
pip install -r requirements.txt

# 4. انسخ ملف الـ environment
cp .env.example .env
# عدّل القيم في .env حسب بيئتك

# 5. شغّل السيرفر
uvicorn app.main:app --reload
```

## الـ API Endpoints

| Method | Endpoint | الوصف | الصلاحية |
|--------|----------|-------|-----------|
| POST | `/api/v1/appointments/` | حجز موعد جديد | مريض |
| GET | `/api/v1/appointments/` | عرض مواعيدي | أي مستخدم |
| GET | `/api/v1/appointments/all` | عرض كل المواعيد | أدمن |
| GET | `/api/v1/appointments/{id}` | عرض موعد محدد | مريض/دكتور/أدمن |
| PUT | `/api/v1/appointments/{id}/status` | تحديث حالة الموعد | دكتور |
| POST | `/api/v1/appointments/{id}/cancel` | إلغاء موعد | مريض/دكتور/أدمن |

## هيكل المشروع

```
appointment-system/
├── app/
│   ├── api/routes/        # الـ Endpoints
│   ├── core/              # Auth, Config, Redis, Security
│   ├── database/          # DB connection
│   ├── models/            # SQLAlchemy models
│   ├── schemas/           # Pydantic schemas
│   ├── services/          # Business logic
│   ├── utils/             # Logger وغيره
│   └── main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```
