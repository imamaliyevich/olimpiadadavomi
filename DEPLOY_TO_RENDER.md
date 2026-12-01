# 🚀 RENDER.COM GA DEPLOY QILISH - TEZKOR

## 1️⃣ GitHub'ga Push Qiling

```bash
cd c:\Users\ASUS\Desktop\olimpiada

# Git init (agar kerak bo'lsa)
git init

# Barcha fayllarni qo'shing
git add .

# Commit
git commit -m "Ready for Render deployment"

# Remote qo'shish (sizning URL'ingizni kiriting!)
git remote add origin https://github.com/YOUR_USERNAME/olimpiada-bot.git

# Push
git branch -M main
git push -u origin main
```

---

## 2️⃣ Render.com'da Service Yarating

1. https://render.com → Sign in with GitHub
2. **"New +"** → **"Background Worker"**
3. Repository: `olimpiada-bot` ni tanlang
4. **Service sozlamalari:**
   - Name: `olimpiada-bot`
   - Region: `Frankfurt` yoki `Singapore`
   - Branch: `main`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python manage.py runbot`

---

## 3️⃣ Environment Variables

**Render Dashboard → Environment → Add Environment Variable:**

```env
TELEGRAM_BOT_TOKEN=9230709437:AAEpyqeTHTOoTcjm3mGJ0yWqDUcE24OCwlY
ADMIN_USER_ID=5561294515
CHANNEL_USERNAME=@Eljas_school
DATABASE_URL=postgresql://postgres.gcvdvsxraqtbxvxibyxs:Eljas_maktabi2026@aws-1-ap-northeast-1.pooler.supabase.com:5432/postgres
SECRET_KEY=generate-new-secret-key-here
DEBUG=False
```

**SECRET_KEY generatsiya qilish:**
```python
# Python shell'da:
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

---

## 4️⃣ Deploy Qiling

1. **"Create Background Worker"** tugmasini bosing
2. Build jarayonini kuzating (5-10 daqiqa)
3. Logs'da "Bot started..." ko'rinishini kuting

---

## 5️⃣ Test Qiling

Telegram'da:
- `/start` → Bot javob berishi kerak
- Ro'yxatdan o'tib ko'ring
- Admin panel test qiling

---

## ✅ Tayyor!

Bot 24/7 ishlaydi. Yangilanishlar uchun:
```bash
git add .
git commit -m "Update"
git push
```

Render avtomatik yangilanadi! 🎉
