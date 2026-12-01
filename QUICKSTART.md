# Tez Boshlash Qo'llanmasi ⚡

5 daqiqada botni ishga tushirish!

## Windows Foydalanuvchilari uchun

### 1. Setup.bat ni ishga tushiring

```
setup.bat
```

Bu skript:
- Virtual environment yaratadi
- Kerakli paketlarni o'rnatadi
- .env faylini yaratishga yordam beradi

### 2. Supabase sozlang

1. [https://supabase.com](https://supabase.com) da akkaunt yarating
2. Yangi loyiha yarating
3. SQL Editor da `supabase_schema.sql` ni ishga tushiring
4. Project Settings > API dan URL va service_role key ni oling

### 3. Telegram Bot yarating

1. [@BotFather](https://t.me/BotFather) ga `/newbot` yuboring
2. Token ni oling
3. [@userinfobot](https://t.me/userinfobot) dan ID ni oling
4. Botni kanalingizga admin qiling

### 4. Botni ishga tushiring

```
start.bat
```

## Mac/Linux Foydalanuvchilari uchun

### 1. Virtual environment yaratish

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. .env yaratish

```bash
python create_env.py
```

Yoki manual:
```bash
cp .env.example .env
# .env ni tahrirlang
```

### 3. Supabase sozlash

README.md dagi 2-Qadamga qarang

### 4. Botni ishga tushirish

```bash
python manage.py runbot
```

## Setup Tekshirish

Hamma narsa to'g'ri sozlanganligini tekshirish uchun:

```bash
python check_setup.py
```

## Muammolar?

Agar biror narsa ishlamasa:

1. `SETUP_GUIDE.md` ni o'qing - batafsil qo'llanma
2. `README.md` ni o'qing - texnik dokumentatsiya
3. `check_setup.py` ni ishga tushiring - muammolarni aniqlash

## Bot Buyruqlari

### Foydalanuvchilar:
- `/start` - Botni boshlash

### Admin:
- `/admin` - Admin panel

## Render.com ga Deploy

1. GitHub ga yuklash:
```bash
git init
git add .
git commit -m "Initial commit"
git push
```

2. [Render.com](https://render.com) da:
   - New Web Service
   - Connect GitHub
   - Environment variables qo'shish
   - Deploy!

Batafsil: `SETUP_GUIDE.md` da 5-Qadam

---

**Muhim Fayllar:**
- `README.md` - To'liq dokumentatsiya
- `SETUP_GUIDE.md` - Qadamma-qadam qo'llanma
- `supabase_schema.sql` - Database sxemasi
- `.env.example` - Environment namunasi

**Yordam kerakmi?** Barcha fayllar o'zbek tilida yozilgan va batafsil!
