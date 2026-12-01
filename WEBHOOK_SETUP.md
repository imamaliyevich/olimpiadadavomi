# ✅ Webhook Sozlash - Bot Ishlatish

## 🎯 Hozirgi Holat

✅ Service LIVE  
❌ Bot ishlamayapti (webhook sozlanmagan)

---

## 🚀 Bot'ni Ishlatish - 3 Qadam

### 1️⃣ Render'da WEBHOOK_URL Environment Variable

**Render Dashboard → Settings → Environment:**

```
Key: WEBHOOK_URL
Value: https://your-service-name.onrender.com
```

**Qayerdan topish:**
- Render Dashboard → Service page tepasida ko'rinadi
- Masalan: `https://olimpiada-bot.onrender.com`

**Save qiling** → Service avtomatik restart bo'ladi (1-2 daqiqa)

---

### 2️⃣ Webhook Sozlash

Service restart bo'lgandan keyin, **browser'da oching:**

```
https://your-service-name.onrender.com/set-webhook
```

**Kutilayotgan javob:**
```json
{
  "status": "success",
  "webhook_url": "https://your-service-name.onrender.com/webhook",
  "message": "Webhook set successfully"
}
```

---

### 3️⃣ Telegram'da Test

Bot'ga boring va yuboring:
```
/start
```

**Bot javob berishi kerak!** ✅

---

## 🔧 Qo'shimcha Endpoints

### Webhook Status
```
https://your-service.onrender.com/webhook-info
```

Javob - webhook holati haqida ma'lumot

### Service Status
```
https://your-service.onrender.com/
```

Javob - service ishlayapti va webhook sozlanganmi

---

## ❌ Muammo Bo'lsa

### Webhook'ni O'chirish
```
https://your-service.onrender.com/delete-webhook
```

Keyin qaytadan `/set-webhook` qiling.

---

## 📊 To'g'ri Logs

```
✅ Starting Flask web server on port 10000...
✅ Listening at: http://0.0.0.0:10000
✅ POST /webhook - 200 OK
```

---

**Bot ishlaydi!** 🎉
