# 🔄 Database Reset va 2 Admin Qo'shish - To'liq Qo'llanma

## ⚠️ MUHIM: Quyidagi tartibda bajaring!

---

## 1️⃣ Supabase Database'ni Tozalash

### Supabase Dashboard'ga Kiring

1. https://supabase.com/dashboard
2. Proyektingizni tanlang  
3. Chap sidebar'dan **SQL Editor** ni bosing
4. **New Query** bosing

### SQL Command'ni Ishga Tushiring

Quyidagi SQL commandni paste qiling va **RUN** bosing:

```sql
-- ⚠️ DIQQAT: Bu barcha ma'lumotlarni o'chiradi!

-- 1. Barcha registratsiyalarni o'chirish
DELETE FROM registrations;

-- 2. Barcha foydalanuvchilarni o'chirish
DELETE FROM users;

-- 3. Auto-increment ID larni reset qilish
ALTER SEQUENCE registrations_id_seq RESTART WITH 1;
ALTER SEQUENCE users_id_seq RESTART WITH 1;

-- 4. Specialty columns qo'shish (agar yo'q bo'lsa)
ALTER TABLE registrations 
ADD COLUMN IF NOT EXISTS specialty_subject1 VARCHAR(100),
ADD COLUMN IF NOT EXISTS specialty_subject2 VARCHAR(100);
```

### Tekshirish

```sql
-- Ma'lumotlar o'chirilganini tekshirish
SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM registrations;
-- Natija: 0 ta bo'lishi kerak
```

✅ **Database tozalandi!**

---

## 2️⃣ Render Environment Variables'ni Yangilash

### Render Dashboard'ga Kiring

1. https://dashboard.render.com
2. **olimpiada-bot** service'ni tanlang
3. **Environment** tab'ga o'ting

### Variables'ni Qo'shish/Yangilash

Quyidagi variables borligini tekshiring va yangilang:

```
TELEGRAM_BOT_TOKEN = 9230709437:AAEpyqeTHTOoTcjm3mGJ0yWqDUcE24OCwlY
ADMIN_USER_ID = 5561294515
ADMIN_USER_ID_2 = 874138338
CHANNEL_USERNAME = @Eljas_school
DATABASE_URL = postgresql://postgres.gcvdvsxraqtbxvxibyxs:Eljas_maktabi2026@aws-1-ap-northeast-1.pooler.supabase.com:5432/postgres
WEBHOOK_URL = https://olimpiada-juzd.onrender.com
```

**ADMIN_USER_ID_2** yangi qo'shilgan! Uni qo'shing:
- Key: `ADMIN_USER_ID_2`
- Value: `874138338`

### Save Changes

**Save Changes** bosing. Service avtomatik restart bo'ladi (30 sekund).

✅ **Environment variables yangilandi!**

---

## 3️⃣ Deploy Kutish

GitHub'ga push allaqachon bajarilgan. Render avtomatik deploy qilyapti.

**Logs'ni kuzating:**
1. Render Dashboard → **Logs** tab
2. `Your service is live 🎉` chiqishini kuting
3. Taxminan 1-2 daqiqa

✅ **Deploy tugadi!**

---

## 4️⃣ Bot Sinash

### 2 ta Admin Test

**Admin 1 (ID: 5561294515):**
- Telegram'da `/start` yuboring
- Admin panel ko'rinishi kerak
- Excel export sinab ko'ring

**Admin 2 (ID: 874138338):**
- Telegram'da `/start` yuboring  
- Admin panel ko'rinishi kerak
- Excel export sinab ko'ring

### Oddiy Foydalanuvchi Test

Boshqa Telegram akkountdan:
- `/start` yuboring
- Til tanlang
- Kanal a'zoligini tasdiqlang
- 8/9/10-sinf tanlang
- 2 ta ixtisoslik fan tanlang
- Ma'lumotlarni to'ldiring

### Admin'ga Notification Kelishi

Ro'yxatdan o'tish tugagandan keyin:
- **Ikkala admin'ga ham** notification keladi
- Notification'da barcha ma'lumotlar va ixtisoslik fanlar bo'ladi

✅ **Bot to'liq ishlayapti!**

---

## 📊 Nima O'zgardi?

### ✅ Database

- **Tozalandi:** Barcha eski ma'lumotlar o'chirildi
- **Reset:** ID lar 1 dan boshlanadi
- **Yangi columns:** `specialty_subject1`, `specialty_subject2`

### ✅ 2 ta Admin

- **Admin 1:** 5561294515 (siz)
- **Admin 2:** 874138338

Ikkala admin ham:
- `/start` bosib admin panel ocha oladi
- Excel export ola oladi (ikkala admin'ga ham yuboriladi)
- Yangi ro'yxatdan o'tish notification oladi

### ✅ Specialty Subjects (8-9-10 sinflar)

- 2 ta fan tanlash
- 9 ta fan mavjud
- Tasdiqlash va Excel'da ko'rsatiladi

---

## 🎯 Keyingi Qadamlar

1. ✅ Database tozalang (SQL command)
2. ✅ Render'da ADMIN_USER_ID_2 qo'shing
3. ✅ Deploy kutish (1-2 daqiqa)
4. ✅ Ikkala admin'dan sinab ko'ring
5. ✅ Oddiy foydalanuvchidan ro'yxatdan o'ting
6. ✅ Notification va Excel export'ni tekshiring

---

## 🚨 Muammolar?

### Bot javob bermasa:
- Render logs tekshiring
- `/webhook-info` ochib webhook holatini ko'ring

### Admin panel ochilmasa:
- ADMIN_USER_ID va ADMIN_USER_ID_2 to'g'ri yozilganligini tekshiring
- Render'da Save Changes qilganingizni tasdiqlang

### Excel file kelmasa:
- Logs'da xatolik borligini tekshiring
- Ikkala admin ID ham to'g'riligini tasdiqlang

---

**Tayyor! Bot yangi boshdan ishlaydi, ikkala admin ham to'liq huquqlarga ega! 🎉**
