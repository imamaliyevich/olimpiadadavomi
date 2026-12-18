# 🧪 Botni Local Test Qilish

## ✅ Bot hozir ishlab turibdi!

Bot local'da ishga tushirildi. Endi test qiling:

### 1️⃣ Telegram'da botni oching:
   - Bot username: `@your_bot_name` (BotFather'dan olgan usernameingiz)
   
### 2️⃣ `/start` buyrug'ini yuboring

### 3️⃣ Nima ko'rishingiz kerak:

#### ✅ Agar rasm mavjud bo'lsa:
```
[101 TA GRANT TANLOVI RASMI]
🎓 Tilni tanlang / Выберите язык
[🇺🇿 O'zbekcha] [🇷🇺 Русский]
```

#### ✅ Agar rasm yo'q bo'lsa:
```
Assalomu alaykum! 🎓

Eljas School xususiy maktabining rasmiy olimpiada botiga xush kelibsiz!
...
[🇺🇿 O'zbekcha] [🇷🇺 Русский]
```

### 4️⃣ Tilni tanlang va ro'yxatdan o'tishni davom ettiring

---

## 🔧 Muammolar va yechimlar:

### Muammo: Bot javob bermayapti
**Yechim:**
1. Terminal'da bot ishlab turganini tekshiring
2. Console'da xatolik bormi tekshiring
3. Bot token to'g'ri ekanligini `.env` faylida tekshiring

### Muammo: "Bot was blocked by the user"
**Yechim:**
1. Telegram'da botni /start qiling
2. Agar bloklangan bo'lsa, botni unblock qiling

### Muammo: Rasm ko'rinmayapti
**Yechim:**
1. `bot/images/welcome.jpg` fayli mavjudmi tekshiring
2. Fayl o'lchamini tekshiring (10 MB dan kichik bo'lishi kerak)
3. Terminal'da log xabarini o'qing:
   ```
   Welcome image not found at ... using text message
   ```

---

## 📊 Bot output'ni tekshirish:

Terminal'da quyidagi xabarlar ko'rinishi kerak:

```
Starting Telegram bot...
Bot started...
Application started
```

Foydalanuvchi `/start` yuborsa:
```
INFO - User 123456 started the bot
INFO - Sending welcome message
```

---

## 🚀 Keyingi qadam - GitHub'ga push:

Agar bot local'da ishlasa:

```bash
git add .
git commit -m "Fix photo message editing error"
git push
```

Render.com avtomatik ravishda yangilanadi!

---

**Status:** Bot ishlab turibdi, test qiling! 🎉
