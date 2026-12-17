# Welcome Rasmini Qo'shish

## Qisqacha

Botning `/start` buyrug'iga javob sifatida oddiy matn o'rniga rasm ko'rsatiladi.

## Qadamlar

### 1. Rasmni tayyorlash

Siz yuborgan rasmni (`101 TA GRANT TANLOVI` rasmi) kompyuterga saqlang.

### 2. Rasmni bot papkasiga joylashtirish

Rasmni quyidagi joyga ko'chiring:

```
c:\Users\ASUS\Desktop\olimpiada\bot\images\welcome.jpg
```

**Muhim:** Fayl nomi **aynan** `welcome.jpg` bo'lishi kerak!

### 3. Botni qayta ishga tushirish

Agar bot hozir ishlab turgan bo'lsa, uni to'xtating va qayta ishga tushiring:

```bash
# To'xtatish (Ctrl+C)
# Keyin qayta ishga tushirish:
python manage.py runbot
```

## Nima o'zgardi?

**Oldin:**
```
Foydalanuvchi: /start
Bot: "Assalomu alaykum! 🎓 ..."  (oddiy matn + tugmalar)
```

**Hozir:**
```
Foydalanuvchi: /start
Bot: [RASM] + "🎓 Tilni tanlang / Выберите язык" (tugmalar)
```

## Rasm formatlari

Bot quyidagi formatlarni qo'llab-quvvatlaydi:
- JPG/JPEG ✅
- PNG ✅
- WebP ✅
- GIF ✅

Maksimal o'lcham: 10 MB

## Muammo hal qilish

### Rasm ko'rinmayapti?

1. Fayl nomini tekshiring: `welcome.jpg` (kichik harflar)
2. Fayl joylashuvini tekshiring: `bot/images/welcome.jpg`
3. Fayl o'lchamini tekshiring: 10 MB dan kichik bo'lishi kerak
4. Botni qayta ishga tushiring

### Rasm o'rniga matn ko'rinmoqda?

Bu normal - agar rasm topilmasa, bot avtomatik ravishda oddiy matnli xabarni yuboradi.

## Kod o'zgarishlari

Quyidagi fayllar o'zgartirildi:

1. **bot/bot.py** - `start_command` funksiyasi yangilandi
2. **bot/images/** - yangi papka yaratildi
3. **bot/images/README.md** - rasmlar haqida ma'lumot

## Git

Rasmni GitHub'ga yuklash uchun:

```bash
git add bot/images/welcome.jpg
git commit -m "Add welcome image for bot start command"
git push
```

Render.com'da avtomatik yangilanadi.

---

✅ **Tayyor!** Endi botingiz yanada professional ko'rinishga ega!
