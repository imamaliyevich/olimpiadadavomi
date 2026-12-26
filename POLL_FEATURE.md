# 📊 So'rovnoma (Poll) - Yangi Funksiya!

## ✅ Nima qo'shildi:

1. **📊 So'rovnoma yuborish** - Admin panel'da yangi tugma
2. **Batafsil statistika** - nechta foydalanuvchiga yuborildi
3. **Ovozlar soni** - Telegram avtomatik ko'rsatadi
4. **Non-anonymous poll** - Kim ovoz berganini ko'rish mumkin

---

## 🚀 Qanday ishlatish:

### 1️⃣ Admin panel'ga kirish:

Telegram'da `/admin` yuboring

**Admin ID:** 5561294515 yoki 874138338

### 2️⃣ So'rovnoma tugmasini bosish:

Admin panel'da:
```
📊 So'rovnoma
```
tugmasini bosing

### 3️⃣ Savol kiriting:

Misol:
```
Ertaga 27-dekabr Eljas school da 101 ta grant tanlovi soat 8:30 da! Tayyormisiz?
```

### 4️⃣ Javob variantlarini kiriting:

**Har bir qatorda bitta variant!**

Misol:
```
Ha tayyorman, albatta boraman. Grantlardan biri meniki
Ha sabrsizlik bilan kutmoqdaman, o'zim bilan rucha olib borishni ham eshitdim.
Ro'yhatdan o'tdim, lekin borolmasam kerak
```

**Qoidalar:**
- ✅ Kamida 2 ta variant
- ✅ Maksimal 10 ta variant
- ✅ Har bir qatorda bitta variant

---

## 📊 Bot javoblari:

### 1-xabar: Tasdiqlash
```
📊 Jami ro'yxatdan o'tgan foydalanuvchilar: 25

📤 So'rovnoma yuborilmoqda...

❓ Savol: Ertaga 27-dekabr Eljas school da 101 ta grant tanlovi soat 8:30 da! Tayyormisiz?

📝 Variantlar:
1. Ha tayyorman, albatta boraman. Grantlardan biri meniki
2. Ha sabrsizlik bilan kutmoqdaman, o'zim bilan rucha olib borishni ham eshitdim.
3. Ro'yhatdan o'tdim, lekin borolmasam kerak
```

### 2-xabar: Statistika
```
✅ So'rovnoma yuborish yakunlandi!

📊 Natijalar:
✅ Muvaffaqiyatli: 23
🚫 Bot bloklangan: 1
❌ Xatolik: 1
📝 Jami: 25

💡 23/25 foydalanuvchiga yetkazildi!

ℹ️ Natijalarni Telegram'da so'rovnomani bosib ko'rishingiz mumkin.
```

---

## 🔍 Ovozlarni ko'rish:

### Telegram'da:

1. Foydalanuvchiga yuborilgan so'rovnomani toping
2. So'rovnomani bosing
3. **"View Results"** yoki **"Natijalarni ko'rish"** tugmasini bosing

### Ko'rinadigan ma'lumotlar:

```
📊 So'rovnoma natijalari:

Ha tayyorman, albatta boraman: 15 (65%)
Ha sabrsizlik bilan kutmoqdaman: 6 (26%)
Ro'yhatdan o'tdim, lekin borolmasam: 2 (9%)

Jami ovoz: 23
```

### Kim ovoz berganini ko'rish:

**Non-anonymous poll** bo'lgani uchun:
- Har bir variantni bosing
- Kim ovoz berganini ko'rishingiz mumkin (agar Telegram ko'rsatsa)

---

## 📝 Misollar:

### Misol 1: Olimpiada taklifi
```
Savol:
Ertaga 27-dekabr Eljas school da 101 ta grant tanlovi soat 8:30 da! Tayyormisiz?

Variantlar:
Ha tayyorman, albatta boraman. Grantlardan biri meniki
Ha sabrsizlik bilan kutmoqdaman, o'zim bilan rucha olib borishni ham eshitdim.
Ro'yhatdan o'tdim, lekin borolmasam kerak
```

### Misol 2: Umumiy savol
```
Savol:
Qaysi kunlarda mashg'ulotlar bo'lishini istaysiz?

Variantlar:
Dushanba va Chorshanba
Seshanba va Payshanba
Dam olish kunlari (Shanba va Yakshanba)
```

### Misol 3: Tanlov
```
Savol:
Keyingi olimpiadada qaysi fandan ishtirok etmoqchisiz?

Variantlar:
Matematika
Fizika
Ingliz tili
Informatika
Biologiya
Kimyo
```

---

## ⚙️ Texnik ma'lumotlar:

### Poll parametrlari:

```python
await context.bot.send_poll(
    chat_id=user_id,
    question=question,  # Savol
    options=options,    # Javob variantlari (list)
    is_anonymous=False, # Non-anonymous (kim ovoz berganini ko'rish)
    allows_multiple_answers=False  # Faqat bitta variant tanlash mumkin
)
```

### Cheklovlar:

| Parameter | Limit |
|-----------|-------|
| Savol uzunligi | 300 belgi |
| Variant uzunligi | 100 belgi |
| Minimal variantlar | 2 ta |
| Maksimal variantlar | 10 ta |

---

## 🎯 Farqi (Broadcast vs Poll):

| Feature | Broadcast | Poll |
|---------|-----------|------|
| **Maqsad** | Xabar yuborish | So'rovnoma o'tkazish |
| **Javob** | Yo'q | Ovoz berish mumkin |
| **Statistika** | Yuborilgan xabarlar | Ovozlar soni va foizlar |
| **Interaktiv** | ❌ | ✅ |
| **Kim javob berdi** | Ko'rinmaydi | Ko'rinadi (non-anonymous) |

---

## 🚀 Qo'shimcha funksiyalar (kelajakda):

### 1. Quiz Poll (Test):
```python
is_quiz=True,
correct_option_id=0,  # To'g'ri javob indexi
explanation="Bu to'g'ri javob!"
```

### 2. Anonymous Poll:
```python
is_anonymous=True  # Kim ovoz berganini yashirish
```

### 3. Multiple Answers:
```python
allows_multiple_answers=True  # Bir nechta variant tanlash
```

---

## ✅ Test qilish:

### Local'da:

```bash
python manage.py runbot
```

**Telegram'da:**
1. Admin sifatida `/admin`
2. "📊 So'rovnoma"
3. Savol kiriting
4. Variantlarni kiriting
5. Statistikani kuzating

### Render.com'da:

GitHub'ga push qilindi, 5-10 daqiqada deploy bo'ladi!

---

## 🎉 Tayyor!

✅ So'rovnoma yuborish funksiyasi qo'shildi  
✅ Statistika ko'rsatiladi  
✅ Non-anonymous (kim ovoz berganini ko'rish)  
✅ Local'da test qilish mumkin  
✅ GitHub'ga push qilindi  

---

**Bot hozir ishlayapti! Admin panel orqali so'rovnoma yuborishingiz mumkin!** 🎉
