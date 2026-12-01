# 🔧 Supabase Permission Muammosini Hal Qilish

## Muammo
```
permission denied for table users
```

Bu xatolik Supabase'da `service_role` key'ga jadvallar uchun ruxsat berilmaganligini anglatadi.

## ✅ Yechim 1: RLS (Row Level Security) ni O'chirish (Eng Oson)

### 1. Supabase Dashboard'ga kiring
   - https://app.supabase.com/project/gcvdvsxraqtbxvxibyxs

### 2. Table Editor'ga o'ting
   - Chap menyu -> "Table Editor"

### 3. `users` jadvalini tanlang
   - Ustiga bosing

### 4. RLS ni o'chiring
   - Yuqori o'ng burchakda "..." (3 nuqta) tugmasini bosing
   - "Edit table" ni tanlang
   - "Enable Row Level Security (RLS)" checkboxni **OCHING** (unchecked)
   - "Save" bosing

### 5. `registrations` jadvali uchun ham takrorlang
   - Xuddi shu qadamlarni `registrations` jadvali uchun ham bajaring

---

## ✅ Yechim 2: RLS Policy Qo'shish (Xavfsizroq)

Agar RLS'ni yoqilgan holda qoldirmoqchi bo'lsangiz:

### SQL Editor'da quyidagi kodni ishlating:

```sql
-- Users table uchun policy
CREATE POLICY "Service role full access to users"
ON public.users
FOR ALL
TO service_role
USING (true)
WITH CHECK (true);

-- Registrations table uchun policy
CREATE POLICY "Service role full access to registrations"
ON public.registrations
FOR ALL
TO service_role
USING (true)
WITH CHECK (true);
```

### Qadamlar:
1. Supabase Dashboard -> SQL Editor
2. Yuqoridagi kodni kiriting
3. "Run" bosing

---

## ✅ Yechim 3: Anon Key Ishlatish

Agar yuqoridagi usullar ishlamasa:

### 1. `.env` faylida `SUPABASE_KEY` ni o'zgartiring:

Hozirgi (service_role):
```
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImdjdmR2c3hyYXF0Ynh2eGlieXhzIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc5NjEyMjgwOSwiZXhwIjoyMTExNjk4ODA5fQ.HLUJ8P5kJmYd3_y-gLpbtcWOG3Fo9UQpcsekOv0_rtA
```

**Anon key bilan almashtiring:**
- Supabase Dashboard -> Project Settings -> API
- "Project API keys" bo'limida
- `anon` `public` keyni topib nusxalang

---

## 📋 Qaysi Yechimni Tanlash?

### Bot uchun (Tavsiya):
1. **RLS'ni o'chirish** (Yechim 1) - Eng oson, bot uchun yetarli
2. Yoki **Service role policy** (Yechim 2) - Xavfsizroq

### Sababi:
- Bot backend'da ishlaydi (server-side)
- Frontend'dan foydalanilmaydi
- Service role key sir saqlanadi (.env faylida)

---

## ✅ Hal Qilingandan Keyin:

```bash
# Connectionni qayta test qiling
python test_connection.py

# Agar hammasi to'g'ri bo'lsa:
# ✅ Users table accessible. Count: ...
# ✅ Registrations table accessible. Count: ...
```

## 🚀 Botni Ishga Tushiring:

```bash
python manage.py runbot
```

---

## ⚠️ MUHIM ESLATMA

Agar siz production'da ishlatayotgan bo'lsangiz:
- RLS'ni yoqing (Yechim 2)
- Service role key'ni himoya qiling
- .env faylini git'ga commit qilmang (.gitignore'da bo'lishi kerak)
