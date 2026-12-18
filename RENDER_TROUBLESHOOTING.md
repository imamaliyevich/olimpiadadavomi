# 🔧 Render.com Muammolarini Hal Qilish

## ✅ Nima tuzatildi:

1. **Bot.py** - error handling yaxshilandi (welcome message)
2. **GitHub** - yangi repositoryga push qilindi
3. **Logging** - xatoliklarni ko'rish uchun batafsil log qo'shildi

---

## 🔍 Render.com'da tekshirish:

### 1. **Render Dashboard'ga o'ting:**
   - https://dashboard.render.com/

### 2. **Botni toping va loglarni oching:**
   - Sizning service'ingizni bosing
   - **"Logs"** tab'ini oching

### 3. **Qidiradigan xatoliklar:**

#### ❌ Repository not found:
```
Error: Repository not found
```
**Yechim:**
- Settings → Repository → Update repository URL
- Yangi URL: `https://github.com/imamaliyevich/olimpiadadavomi`
- Saqlang va **"Manual Deploy"** → **"Clear build cache & deploy"**

#### ❌ Database connection error:
```
Error: could not connect to database
```
**Yechim:**
- Settings → Environment → `DATABASE_URL` ni tekshiring
- Database parol to'g'ri ekanligini tasdiqlang

#### ❌ Bot token error:
```
Error: Unauthorized
```
**Yechim:**
- Settings → Environment → `TELEGRAM_BOT_TOKEN` ni tekshiring
- BotFather'dan yangi token oling (agar kerak bo'lsa)

#### ✅ To'g'ri ishlayotgan log:
```
Bot started...
Application started
```

---

## 🚀 Render.com'ni qayta deploy qilish:

### Variant 1: Avtomatik deploy (tavsiya etiladi)
```bash
# Local'da:
git add .
git commit -m "your message"
git push
```
Render.com avtomatik ravishda yangilanadi (5-10 daqiqa).

### Variant 2: Manual deploy
1. Render Dashboard → Sizning service
2. **"Manual Deploy"** tugmasini bosing
3. **"Deploy latest commit"** ni tanlang

### Variant 3: Clear cache va deploy (muammolar bo'lsa)
1. Render Dashboard → Sizning service
2. **"Manual Deploy"** tugmasini bosing
3. **"Clear build cache & deploy"** ni tanlang

---

## 🔐 Environment Variables (Render.com)

Quyidagilarni tekshiring:

```
TELEGRAM_BOT_TOKEN = 9230709437:AAEpyqeTHTOoTcjm3mGJ0yWqDUcE24OCwlY
ADMIN_USER_ID = 5561294515
ADMIN_USER_ID_2 = 874138338
CHANNEL_USERNAME = @Eljas_school
DATABASE_URL = postgresql://postgres.gcvdvsxr...
SECRET_KEY = (istalgan random string)
DEBUG = False  ⚠️ PRODUCTION'DA False bo'lishi kerak!
```

---

## 📋 Render Service Settings tekshirish:

### Build Command:
```bash
pip install -r requirements.txt
```

### Start Command:
```bash
python manage.py runbot
```

### Python Version:
```
3.11  # yoki runtime.txt'da belgilangan versiya
```

---

## 🐛 Debugging (agar hali ishlamasa):

### 1. Local'da test qiling:
```bash
python manage.py runbot
```
Agar local'da ishlamasa - kodda muammo bor.

### 2. Render logs'ni to'liq o'qing:
Render Dashboard → Logs → oxirgi 100 qatorni o'qing

### 3. Database connection test:
```bash
python test_pg_connection.py
```

### 4. Bot webhook'ni disable qiling:
Render.com webhook mode ishlatadi, polling emas.

---

## ✅ Local'da test qilish (Render muammolarini tekshirish uchun):

```bash
# 1. Virtual environment
python -m venv venv
venv\Scripts\activate

# 2. Dependencies
pip install -r requirements.txt

# 3. .env faylini tekshirish
python check_setup.py

# 4. Database connection
python test_pg_connection.py

# 5. Botni ishga tushirish
python manage.py runbot
```

Telegram'da `/start` yuboring.

---

## 🎯 Render.com'da bot ishlayotganini bilish:

### Logs'da ko'rinadigan to'g'ri xabarlar:
```
Starting Telegram bot...
Bot started...
Application started
Scheduler started
```

### Logs'da xatolik bo'lmasa:
- Bot ishlab turibdi ✅
- Telegram'da `/start` yuboring
- Javob kelmasa → Webhookni tekshiring

---

## 🌐 Webhook vs Polling

**Render.com uchun:** Webhook mode (web service)

Agar siz web service ishlatayotgan bo'lsangiz:
- `app.py` yoki `web_server.py` ishga tushadi
- Webhook URL: `https://your-app.onrender.com/webhook`

Agar background worker ishlatayotgan bo'lsangiz:
- `manage.py runbot` ishga tushadi (polling mode)
- Webhook kerak emas

---

## 📞 Qo'shimcha yordam:

1. **Render logs** - https://dashboard.render.com → Logs
2. **Telegram Bot API status** - https://t.me/BotNews
3. **Local test** - `python manage.py runbot`

---

**Oxirgi yangilanish:** 18-dekabr, 2026  
**Status:** ✅ Kod yangilandi va GitHub'ga push qilindi
