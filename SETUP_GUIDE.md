# Bo'lib-bo'lib O'rnatish Qo'llanmasi 📚

Bu qo'llanma sizga botni qadamma-qadam o'rnatishda yordam beradi.

## 1-Qadam: Telegram Bot Yaratish 🤖

### BotFather orqali bot yaratish:

1. Telegram ochib [@BotFather](https://t.me/BotFather) ga kiring
2. Quyidagi buyruqlarni yuboring:

```
/newbot
```

3. Bot nomini kiriting (masalan: `Eljas Olimpiada Bot`)
4. Bot username ni kiriting (masalan: `eljas_olimpiada_bot`)
5. BotFather sizga token yuboradi. Uni saqlang!

**Token misoli:**
```
1234567890:ABCdefGHIjklMNOpqrsTUVwxyz1234567890
```

### Admin ID ni topish:

1. [@userinfobot](https://t.me/userinfobot) ga `/start` yuboring
2. Bot sizga ID ni yuboradi (masalan: `123456789`)
3. Bu ID ni ham saqlang!

### Kanal sozlash:

1. Sizning kanalingiz: https://t.me/Eljas_school
2. Botni kanalga admin qiling:
   - Kanal sozlamalariga kiring
   - "Administratorlar" > "Administrator qo'shish"
   - Botni qidiring va admin qiling
   - Faqat "Xabarlarni o'chirish" huquqini bering

## 2-Qadam: Supabase Sozlash 🗄️

### Supabase loyihasi yaratish:

1. [https://supabase.com](https://supabase.com) saytiga kiring
2. "Start your project" tugmasini bosing
3. GitHub bilan kiring
4. "New project" bosing
5. Loyiha nomini kiriting (masalan: `olimpiada-bot`)
6. Parol yarating va saqlang
7. Region: Frankfurt (yoki sizga yaqinroq)
8. Free plan ni tanlang
9. "Create new project" bosing (2-3 daqiqa kutish kerak)

### Database yaratish:

1. Loyiha tayyor bo'lgandan keyin, chap menuda "SQL Editor" ni tanlang
2. "New query" bosing
3. `supabase_schema.sql` faylini oching va barcha SQL kodini ko'chiring
4. SQL Editor ga joylashtiring
5. "RUN" tugmasini bosing (yoki Ctrl+Enter)
6. Muvaffaqiyatli xabar ko'rinishi kerak

### API Keys ni olish:

1. Chap menuda "Project Settings" (tisli icon) ni tanlang
2. "API" bo'limiga kiring
3. Quyidagilarni ko'chirib oling:
   - **Project URL** (masalan: `https://xxxxx.supabase.co`)
   - **service_role key** (anon key emas!)

**Muhim:** `service_role` key ni oling, `anon` key ni emas!

## 3-Qadam: Loyihani O'rnatish 💻

### Virtual environment yaratish:

Windows uchun:
```bash
cd c:\Users\ASUS\Desktop\olimpiada
python -m venv venv
venv\Scripts\activate
```

### Paketlarni o'rnatish:

```bash
pip install -r requirements.txt
```

Agar xato bo'lsa, quyidagini sinab ko'ring:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### .env faylini yaratish:

1. `.env.example` faylini `.env` ga nusxalang:

Windows:
```bash
copy .env.example .env
```

2. `.env` faylini matn redaktorida oching
3. Quyidagi qiymatlarni to'ldiring:

```env
# 1-Qadamdan olgan tokenni qo'ying
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz1234567890

# 1-Qadamdan olgan ID ni qo'ying
ADMIN_USER_ID=123456789

# Kanal username
CHANNEL_USERNAME=@Eljas_school

# 2-Qadamdan olgan Supabase URL
SUPABASE_URL=https://xxxxx.supabase.co

# 2-Qadamdan olgan service_role key
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...

# Django secret key (tasodifiy string)
SECRET_KEY=your-very-secret-and-long-random-string-here

# Debug mode
DEBUG=True
```

## 4-Qadam: Botni Ishga Tushirish 🚀

### Local da test qilish:

```bash
python manage.py runbot
```

Agar hammasi to'g'ri bo'lsa, quyidagi xabar ko'rinadi:
```
Starting Telegram bot...
Bot started...
```

### Botni test qilish:

1. Telegram da botingizni oching
2. `/start` buyrug'ini yuboring
3. Til tanlang
4. Kanalga obuna bo'ling
5. Ro'yxatdan o'tishni to'ldiring

## 5-Qadam: Render.com ga Deploy Qilish ☁️

### GitHub repositoriyasi yaratish:

1. [GitHub.com](https://github.com) da yangi repository yarating
2. Repository nomini kiriting (masalan: `olimpiada-bot`)
3. Private qiling (agar shaxsiy bo'lsa)
4. README qo'shmasdan yarating

### Kodni GitHub ga yuklash:

```bash
git init
git add .
git commit -m "Initial commit: Olimpiada bot"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/olimpiada-bot.git
git push -u origin main
```

**Muhim:** `.env` fayli `.gitignore` da bo'lgani uchun GitHub ga yuklanmaydi!

### Render.com sozlash:

1. [Render.com](https://render.com) ga kiring
2. GitHub bilan sign up qiling
3. "New +" > "Web Service" ni tanlang
4. GitHub repository ni ulang:
   - "Connect account" bosing
   - Repository ni tanlang
5. Quyidagi sozlamalarni kiriting:

**Basic:**
- **Name:** `olimpiada-bot` (yoki istagan nomni)
- **Region:** Frankfurt (yoki yaqinroq)
- **Branch:** `main`
- **Runtime:** Python 3

**Build & Deploy:**
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `python manage.py runbot`

**Environment Variables:**

"Add Environment Variable" bosib quyidagilarni qo'shing:

| Key | Value |
|-----|-------|
| TELEGRAM_BOT_TOKEN | (1-qadamdan token) |
| ADMIN_USER_ID | (1-qadamdan ID) |
| CHANNEL_USERNAME | @Eljas_school |
| SUPABASE_URL | (2-qadamdan URL) |
| SUPABASE_KEY | (2-qadamdan key) |
| SECRET_KEY | (tasodifiy string) |
| DEBUG | False |
| ALLOWED_HOSTS | * |

6. **Plan:** Free ni tanlang
7. "Create Web Service" bosing

### Deploy natijasini kuzatish:

1. Render deploy jarayonini ko'rsatadi (5-10 daqiqa)
2. "Logs" da jarayonni kuzatishingiz mumkin
3. "Live" yozuvi ko'ringanda bot ishga tushgan
4. Telegram da botni test qiling!

## Muammolarni Hal Qilish 🔧

### "Module not found" xatosi:
```bash
pip install -r requirements.txt
```

### "Invalid token" xatosi:
- `.env` faylida `TELEGRAM_BOT_TOKEN` to'g'riligini tekshiring
- Token probel yoki yangi satr bo'lmasligiga ishonch hosil qiling

### "Supabase connection error":
- `SUPABASE_URL` va `SUPABASE_KEY` ni tekshiring
- Supabase loyihasi active ekanligini tekshiring
- SQL sxema to'g'ri ishga tushganini tekshiring

### Bot kanal obunani tekshira olmayapti:
- Botni kanalga admin qilganingizni tekshiring
- Kanal username to'g'ri (@ belgisi bilan)
- Kanal public ekanligini tekshiring

### Render deploy xatosi:
- Environment variables to'g'ri kiritilganini tekshiring
- Build logs ni o'qib xatolikni toping
- requirements.txt da barcha paketlar borligini tekshiring

## Qo'shimcha Yordam 💬

Agar muammo hal bo'lmasa:

1. Terminal/CMD da xatolar logini ko'ring
2. Supabase da "Logs" ni tekshiring
3. Render da "Logs" ni tekshiring

## Tugadi! 🎉

Agar hamma narsa muvaffaqiyatli bo'lsa, botingiz ishga tushgan va foydalanishga tayyor!

Omad tilaymiz! 🍀
