# 📊 Database Yangilash Ko'rsatmasi

## Supabase Database'ga Specialty Columns Qo'shish

### 1️⃣ Supabase Dashboard'ga Kiring

1. https://supabase.com/dashboard kirish
2. Proyektingizni tanlang
3. Chap tarafdan **SQL Editor** ni bosing

### 2️⃣ SQL Commandni Ishga Tushiring

Quyidagi SQL commandni SQL Editor'ga ko'chirib, **RUN** bosing:

```sql
-- Add specialty subject columns to registrations table
ALTER TABLE registrations 
ADD COLUMN IF NOT EXISTS specialty_subject1 VARCHAR(100),
ADD COLUMN IF NOT EXISTS specialty_subject2 VARCHAR(100);

-- Add comments
COMMENT ON COLUMN registrations.specialty_subject1 IS 'First specialty subject for grades 8-10';
COMMENT ON COLUMN registrations.specialty_subject2 IS 'Second specialty subject for grades 8-10';
```

### 3️⃣ Tekshirish

Command muvaffaqiyatli ishlaganini tekshirish uchun:

```sql
-- Check columns
SELECT column_name, data_type 
FROM information_schema.columns 
WHERE table_name = 'registrations';
```

Natijada `specialty_subject1` va `specialty_subject2` columnlari ko'rinishi kerak!

---

## ✅ Tayyor!

Database yangilandi. Endi bot to'liq ishlaydi!

---

**Eslatma:** Agar column allaqachon mavjud bo'lsa, `IF NOT EXISTS` tufayli xatolik bo'lmaydi - command xavfsiz.
