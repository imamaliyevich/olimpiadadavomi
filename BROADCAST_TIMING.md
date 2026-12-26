# ⏱️ Broadcast va Poll - Vaqt Hisob-kitobi

## 📊 Telegram API Limitlari:

Telegram Bot API'da quyidagi cheklovlar mavjud:

| Limit | Qiymat |
|-------|--------|
| **Xabarlar/soniya** | 30 |
| **Xabarlar/daqiqa** | 1500 (taxminan) |
| **FloodWait timeout** | 5-30 soniya (agar limitdan oshsa) |

---

## ⏱️ 740 foydalanuvchi uchun hisob:

### ✅ Optimallashtirilgan versiya (hozirgi):

**Strategiya:** Har 25 xabardan keyin 1 soniya kutish

```python
# Har 25 xabardan keyin 1 soniya pause
if (i + 1) % 25 == 0:
    await asyncio.sleep(1)
```

**Hisob-kitob:**
- **740 foydalanuvchi**
- **25 xabar/soniya** (xavfsiz)
- **740 ÷ 25 = 29.6** ≈ **30 to'plam**
- **30 to'plam × 1 soniya = 30 soniya** (pause vaqti)
- **Jami vaqt:** **~55-60 soniya** ≈ **1 daqiqa** ⏱️

### ❌ Cheklovsiz versiya (eski):

**Muammo:** FloodWait xatosi

```
FloodWaitError: A wait of X seconds is required
```

Bot to'xtaydi va kutishi kerak bo'ladi.

---

## 📈 Turli foydalanuvchilar soni uchun:

| Foydalanuvchilar | Vaqt (optimallashtirilgan) | Vaqt (ideal) |
|------------------|---------------------------|--------------|
| **100** | ~5 soniya | 3.3 soniya |
| **200** | ~10 soniya | 6.7 soniya |
| **500** | ~25 soniya | 16.7 soniya |
| **740** | **~60 soniya** | **24.7 soniya** |
| **1000** | ~80 soniya (1.3 daqiqa) | 33.3 soniya |
| **2000** | ~160 soniya (2.7 daqiqa) | 66.7 soniya |
| **5000** | ~400 soniya (6.7 daqiqa) | 166.7 soniya |

---

## 🚀 Qanday ishlaydi:

### Kod (Broadcast):

```python
for i, user_id in enumerate(users):
    try:
        # Xabar yuborish
        await context.bot.send_message(chat_id=user_id, text=message)
        success_count += 1
        
        # Har 25 xabardan keyin 1 soniya kutish
        if (i + 1) % 25 == 0:
            await asyncio.sleep(1)
            
    except Exception as e:
        # Xatolikni log qilish
        logger.error(f"Error: {e}")
```

### Progress (misol):

```
Xabar yuborilmoqda...
✅ 25/740 (1 soniya pause)
✅ 50/740 (1 soniya pause)
✅ 75/740 (1 soniya pause)
...
✅ 725/740 (1 soniya pause)
✅ 740/740
Yakunlandi!
```

---

## 📊 Real-time Progress (kelajakda):

Agar progress ko'rsatish kerak bo'lsa, quyidagi kodni qo'shish mumkin:

```python
# Progress message
progress_msg = await update.message.reply_text("📤 Yuborilmoqda: 0/740")

for i, user_id in enumerate(users):
    # Send message
    await context.bot.send_message(chat_id=user_id, text=message)
    
    # Update progress every 50 messages
    if (i + 1) % 50 == 0:
        await progress_msg.edit_text(f"📤 Yuborilmoqda: {i+1}/740")
    
    # Rate limiting
    if (i + 1) % 25 == 0:
        await asyncio.sleep(1)

# Final update
await progress_msg.edit_text(f"✅ Yuborildi: 740/740")
```

---

## ⚙️ Rate Limiting sozlamalari:

### Hozirgi (xavfsiz):
```python
if (i + 1) % 25 == 0:
    await asyncio.sleep(1)
```
**25 xabar/soniya** → 1500 xabar/daqiqa

### Tezroq (xavfli):
```python
if (i + 1) % 30 == 0:
    await asyncio.sleep(1)
```
**30 xabar/soniya** → 1800 xabar/daqiqa
⚠️ **FloodWait** xatosi mumkin!

### Sekinroq (juda xavfsiz):
```python
if (i + 1) % 20 == 0:
    await asyncio.sleep(1)
```
**20 xabar/soniya** → 1200 xabar/daqiqa
✅ Juda xavfsiz, lekin sekinroq

---

## 🎯 Tavsiyalar:

### ✅ Optimal sozlamalar (740 foydalanuvchi):

```python
MESSAGES_PER_BATCH = 25
PAUSE_DURATION = 1  # soniya
```

**Vaqt:** ~60 soniya (1 daqiqa)

### 🚀 Juda ko'p foydalanuvchilar uchun (5000+):

**Muammo:** 6-7 daqiqa juda uzoq

**Yechim:** Background task ishlatish

```python
# Background task yaratish
asyncio.create_task(send_to_all_users(users, message))

# Admin'ga darhol javob berish
await update.message.reply_text(
    "✅ Xabar yuborish boshlandi!\n"
    "📊 Jami: 5000 foydalanuvchi\n"
    "⏱️ Taxminiy vaqt: 6-7 daqiqa\n\n"
    "Jarayon tugagach, sizga xabar beramiz!"
)
```

---

## 📝 Xulosa:

| Foydalanuvchilar | Vaqt | Qulaylik |
|------------------|------|----------|
| **0-500** | <30 soniya | ✅ Juda tez |
| **500-1000** | 30-80 soniya | ✅ Qabul qilinadigan |
| **1000-2000** | 1-3 daqiqa | ⚠️ Biroz sekin |
| **2000+** | 3+ daqiqa | ❌ Background task kerak |

**740 foydalanuvchi uchun:** **~60 soniya (1 daqiqa)** ✅

---

## ✅ Hozirgi holat:

- ✅ **Rate limiting qo'shildi** (25 xabar/soniya)
- ✅ **FloodWait xatosi oldini olish**
- ✅ **740 foydalanuvchi ≈ 1 daqiqa**
- ✅ **Xavfsiz va ishonchli**

---

**Bot tayyor! 740 foydalanuvchiga xabar yuborish ~1 daqiqa vaqt oladi!** ⚡
