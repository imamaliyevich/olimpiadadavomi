# ⏰ UptimeRobot Sozlash (Render.com uchun)

## 📋 Maqsad:
Render.com **Free Plan** 15 daqiqa faollik bo'lmasa uxlab qoladi. UptimeRobot har 5 daqiqada ping yuborib, botni doim aktiv tutadi.

---

## 🚀 Qadamlar:

### 1️⃣ UptimeRobot'ga ro'yxatdan o'ting:
   - 🔗 https://uptimerobot.com/
   - **Sign Up** (bepul)

### 2️⃣ Yangi Monitor qo'shing:

1. **Dashboard → Add New Monitor**

2. **Monitor Type:** `HTTP(s)`

3. **Friendly Name:** `Olimpiada Bot`

4. **URL (or IP):** 
   ```
   https://your-service-name.onrender.com/ping
   ```
   
   **Masalan:**
   ```
   https://olimpiada-juzd.onrender.com/ping
   ```

5. **Monitoring Interval:** `5 minutes` (bepul rejada)

6. **Monitor Timeout:** `30 seconds`

7. **Create Monitor**

---

## ✅ Render.com Sozlamalari:

### Environment Variables'ga qo'shing:

1. **Render Dashboard → Your Service → Environment**

2. **WEBHOOK_URL** qo'shing:
   ```
   Key: WEBHOOK_URL
   Value: https://your-service-name.onrender.com
   ```
   
   **Masalan:**
   ```
   https://olimpiada-juzd.onrender.com
   ```

3. **Save** va **Deploy** qiling

---

## 🔗 Render Service URL'ni olish:

1. **Render Dashboard → Your Service**
2. URL'ni ko'ring (yuqorida):
   ```
   https://olimpiada-juzd.onrender.com
   ```
3. Bu URL'ni nusxalang

---

## 📊 Tekshirish:

### 1. Render Deploy tugallanganidan keyin:

**Brauzerda oching:**
```
https://your-service-name.onrender.com/
```

**Ko'rishingiz kerak:**
```json
{
  "status": "ok",
  "service": "Olimpiada Telegram Bot",
  "message": "Bot is running",
  "webhook_url": "https://olimpiada-juzd.onrender.com",
  "webhook_status": "✅ Configured"
}
```

### 2. Webhook info tekshirish:

**Brauzerda oching:**
```
https://your-service-name.onrender.com/webhook-info
```

**Ko'rishingiz kerak:**
```json
{
  "ok": true,
  "result": {
    "url": "https://olimpiada-juzd.onrender.com/webhook",
    "has_custom_certificate": false,
    "pending_update_count": 0
  }
}
```

### 3. Health check (UptimeRobot uchun):

```
https://your-service-name.onrender.com/ping
```

**Javob:** `pong`

---

## 🎯 UptimeRobot Monitor Settings:

```
Monitor Type: HTTP(s)
Friendly Name: Olimpiada Bot
URL: https://olimpiada-juzd.onrender.com/ping
Interval: 5 minutes
Timeout: 30 seconds
Alert Contacts: your-email@gmail.com
```

---

## 📱 UptimeRobot Alert Settings (optional):

**Email Alert:**
- ✅ Down alert
- ✅ Up alert
- ⬜ SSL certificate expiry (not needed)

**Alert Contacts:**
- Email: sizning emailingiz

---

## ⚙️ Render.com Start Command:

**To'g'ri:**
```bash
gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 2 --timeout 120 --preload
```

Bu command:
1. ✅ Flask web server'ni ishga tushiradi
2. ✅ Botni avtomatik initialize qiladi
3. ✅ Webhook'ni avtomatik sozlaydi
4. ✅ HTTP so'rovlarga javob beradi
5. ✅ UptimeRobot ping'lariga javob beradi

---

## 🔄 Qanday ishlaydi:

```
UptimeRobot (har 5 daqiqada)
   ↓
   ping → https://olimpiada-juzd.onrender.com/ping
   ↓
Render.com (Flask Server)
   ↓
   response → "pong"
   ↓
Server aktiv qoladi (uxlamaydi) ✅
```

---

## 🐛 Muammolar va yechimlar:

### Muammo: Monitor "Down" ko'rsatyapti

**Yechim:**
1. Render logs'ni tekshiring
2. Service live ekanligini tasdiqlang
3. URL to'g'ri ekanligini tekshiring
4. `/ping` endpoint ishlayotganini brauzerda tekshiring

### Muammo: Bot javob bermayapti

**Yechim:**
1. Webhook info tekshiring: `/webhook-info`
2. WEBHOOK_URL environment variable to'g'ri ekanligini tekshiring
3. Render logs'da xatolik bormi tekshiring

### Muammo: Webhook not set

**Yechim:**
Qo'lda webhook sozlang:
```
https://your-service-name.onrender.com/set-webhook
```

---

## ✅ To'g'ri sozlangan bo'lsa:

### Render Logs'da ko'rinadi:
```
🚀 Initializing Telegram bot on startup...
✅ Bot initialized successfully
🔗 Setting up webhook...
✅ Webhook set successfully to: https://olimpiada-juzd.onrender.com/webhook
Starting gunicorn 21.2.0
Listening at: http://0.0.0.0:10000
```

### UptimeRobot'da:
```
Status: Up ✅
Response Time: ~200ms
Uptime: 100%
```

### Telegram'da:
```
/start → Bot javob beradi ✅
```

---

## 💡 Qo'shimcha Tips:

### 1. Render Free Plan cheklovi:
- **750 soat/oy** - bu yetarli!
- UptimeRobot bilan 24/7 ishlaydi

### 2. Monitoring interval:
- **5 daqiqa** - optimal (bepul)
- **1 daqiqa** - premium (kerak emas)

### 3. Alert sozlamalari:
- Email alert yoqing
- Down alert - muhim!
- Up alert - optional

---

## 🎉 Tayyor!

✅ Web Service ishga tushadi  
✅ Bot avtomatik initialize bo'ladi  
✅ Webhook avtomatik sozlanadi  
✅ UptimeRobot har 5 daqiqada ping yuboradi  
✅ Render uxlamaydi  
✅ Bot 24/7 ishlaydi  

---

**Muvaffaqiyatli deploy!** 🚀
