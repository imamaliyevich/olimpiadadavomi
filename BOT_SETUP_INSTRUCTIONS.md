# 🤖 Olimpiada Bot - To'liq Qo'llanma

## ✅ Bot Hozir Tayyor!

Bot avtomatik ishga tushadi. Faqat quyidagilarni bajaring:

---

## 1️⃣ Render Dashboard - Environment Variables

Render dashboard'ga kirib, **Environment** bo'limida quyidagi o'zgaruvchilarni qo'shing:

### Kerakli O'zgaruvchilar:

```
TELEGRAM_BOT_TOKEN=9230709437:AAEpyqeTHTOoTcjm3mGJ0yWqDUcE24OCwlY
ADMIN_USER_ID=5561294515
CHANNEL_USERNAME=@Eljas_school
DATABASE_URL=postgresql://postgres.gcvdvsxraqtbxvxibyxs:Eljas_maktabi2026@aws-1-ap-northeast-1.pooler.supabase.com:5432/postgres
WEBHOOK_URL=https://olimpiada-juzd.onrender.com
```

**Eslatma:** `render.yaml` da WEBHOOK_URL allaqachon o'rnatilgan, lekin agar kerak bo'lsa Render dashboard'da ham qo'shishingiz mumkin.

---

## 2️⃣ Botni Telegram'da Sinab Ko'ring

1. Telegram'da botingizga o'ting
2. `/start` yuboring
3. Bot javob berishi kerak!

**Bot nomi:** Sizning bot username'ingiz

---

## 3️⃣ UptimeRobot - Server Uyqudan Uyg'otish

Render free plan'da server 15 daqiqada uxlaydi. Buni oldini olish uchun:

### UptimeRobot Sozlamalari:

1. **UptimeRobot.com**'ga kiring
2. **Add New Monitor** bosing
3. Quyidagilarni kiriting:
   - **Monitor Type:** HTTP(s)
   - **Friendly Name:** Olimpiada Bot
   - **URL:** `https://olimpiada-juzd.onrender.com/ping`
   - **Monitoring Interval:** 5 daqiqa (yoki eng kichik interval)
4. **Create Monitor** bosing

✅ Endi server doim ishlaydi!

---

## 4️⃣ Webhook Tekshirish

Webhook to'g'ri o'rnatilganligini tekshirish uchun:

**URL:** https://olimpiada-juzd.onrender.com/webhook-info

Natijada ko'rishingiz kerak:
```json
{
  "url": "https://olimpiada-juzd.onrender.com/webhook",
  "has_custom_certificate": false,
  "pending_update_count": 0
}
```

---

## 5️⃣ Bot Buyruqlari

### Oddiy Foydalanuvchilar Uchun:

- `/start` - Ro'yxatdan o'tishni boshlash
- Tugmalar orqali ma'lumot kiritish

### Admin Uchun:

- `/start` - Admin panel
- `/admin` - Admin panel
- Ro'yxatlarni ko'rish va Excel yuklash

---

## 🚀 Nima Ishlaydi?

✅ **Webhook mode** - Tez va barqaror
✅ **Auto-initialization** - Avtomatik ishga tushadi
✅ **Fast response** - Tez javob beradi
✅ **PostgreSQL** - To'g'ridan-to'g'ri database
✅ **Excel export** - Admin uchun yuklab olish
✅ **Edit mode** - Ma'lumotlarni tahrirlash
✅ **Confirmation flow** - Tasdiqlash jarayoni

---

## 🔧 Muammo Bo'lsa?

### Render Logs Tekshirish:

1. Render Dashboard > Services > olimpiada-bot
2. **Logs** tab'ini oching
3. Xatoliklarni ko'ring

### Webhook Qayta O'rnatish:

Agar bot javob bermasa:

**URL:** https://olimpiada-juzd.onrender.com/set-webhook

Browser'da ochsangiz webhook qayta o'rnatiladi.

---

## 📊 Tezlik Optimizatsiyasi

✅ **Gunicorn threads:** 2 thread tez ishlash uchun
✅ **Empty webhook response:** 200 OK faqat
✅ **Preload app:** Bot oldindan yuklanadi
✅ **Max connections:** 40 parallel connection

---

## ✨ Tayyor!

Botingiz hozir to'liq ishlamoqda. Foydalanuvchilar `/start` yuborib ro'yxatdan o'tishlari mumkin!

**Admin ID:** 5561294515 (siz)
**Kanal:** @Eljas_school

---

## 🎯 Keyingi Qadamlar:

1. ✅ Render'da environment variables qo'shing
2. ✅ Botni `/start` bilan sinab ko'ring
3. ✅ UptimeRobot'da monitor qo'shing
4. ✅ Foydalanuvchilarga bot linkini bering!

**Bot Link:** https://t.me/YOUR_BOT_USERNAME

---

**Muallif:** Kiro AI
**Sana:** 2026-12-01
