# 🌐 Web Service - Webhook Mode

## O'zgarishlar

### ❌ Eski (Polling - ishlamaydi)
- Bot polling ishlatadi
- Port ochilmaydi
- Web service live bo'lmaydi

### ✅ Yangi (Webhook - ishlaydi!)
- Bot webhook ishlatadi
- Gunicorn web server
- Port 10000 ochiq
- Web service LIVE! ✅

---

## 📁 Yangi Fayllar

### 1. `app.py`
```python
# Flask + Telegram Webhook
# /webhook - Telegram updates
# / - Health check
# /set-webhook - Webhook sozlash
```

### 2. `render.yaml`
```yaml
startCommand: gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --timeout 60
```

### 3. Environment Variable
```
WEBHOOK_URL=https://your-service-name.onrender.com
```

---

## 🚀 Deploy Qilish

### 1. GitHub'ga Push
```bash
git add .
git commit -m "Add webhook mode for web service"
git push
```

### 2. Render Dashboard - Environment Variable Qo'shish

**Settings → Environment:**

```
WEBHOOK_URL = https://olimpiada-bot.onrender.com
```

(O'zingizning service URL'ingizni kiriting)

### 3. Webhook Sozlash

Deploy bo'lgandan keyin, browserda oching:
```
https://your-service.onrender.com/set-webhook
```

Javob:
```json
{
  "status": "success",
  "webhook_url": "https://your-service.onrender.com/webhook",
  "message": "Webhook set successfully"
}
```

---

## ✅ Test Qilish

### 1. Service URL
```
https://your-service.onrender.com/
```

Javob:
```json
{
  "status": "ok",
  "service": "Olimpiada Telegram Bot",
  "message": "Web service is running"
}
```

### 2. Health Check
```
https://your-service.onrender.com/health
```

Javob:
```json
{
  "status": "healthy"
}
```

### 3. Telegram'da Test
```
/start
```

Bot javob berishi kerak! ✅

---

## 📊 Logs'da Ko'rinishi Kerak

```
✅ Setting up Telegram bot...
✅ Bot setup completed
✅ Starting Flask web server on port 10000...
✅ Listening at: http://0.0.0.0:10000
✅ Service is LIVE
```

---

**Web Service LIVE bo'ladi!** 🎉
