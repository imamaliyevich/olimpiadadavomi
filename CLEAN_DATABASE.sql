-- ⚠️ DIQQAT: Bu command barcha ro'yxatdan o'tgan foydalanuvchilarni o'chiradi!
-- Faqat test muhitida yoki yangi boshlash kerak bo'lganda ishga tushiring

-- 1. Barcha registratsiyalarni o'chirish
DELETE FROM registrations;

-- 2. Barcha foydalanuvchilarni o'chirish
DELETE FROM users;

-- 3. Auto-increment ID larni reset qilish (yangi ID lar 1 dan boshlanadi)
ALTER SEQUENCE registrations_id_seq RESTART WITH 1;
ALTER SEQUENCE users_id_seq RESTART WITH 1;

-- ✅ Database tozalandi! Yangi ro'yxatdan o'tishlar 1 dan boshlanadi.
