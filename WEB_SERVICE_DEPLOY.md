# 🌐 Web Service da Deploy Qilish

## Nima O'zgardi?

Bot endi **Flask web server** bilan ishlaydi:
- ✅ Port 10000 ochiq (Render uchun)
- ✅ Health check endpoint: `/health`
- ✅ Ping endpoint: `/ping`
- ✅ Bot background thread'da ishlaydi

---

## 📁 Yangi Fayllar

### 1. `web_server.py`
```python
# Flask web server + Telegram bot
# Bot background thread'da ishlaydi
# Web server port 10000'da tingalaydi
```

### 2. `requirements.txt`
```
flask==3.0.0  # Yangi qo'shildi
```

### 3. `render.yaml`
```yaml
startCommand: python web_server.py  # manage.py runbot emas!
PORT: "10000"  # Yangi environment variable
```

---

## 🚀 Deploy Qilish

```bash
git add .
git commit -m "Add Flask web server for Render Web Service"
git push
```

Yoki:
```bash
git_push.bat
```

---

## 📊 Kutilayotgan Natija

```
==> Using Python version 3.11.x
==> Build successful 🎉
==> Port 10000 detected ✅
Bot started...
Application started
 * Running on http://0.0.0.0:10000
```

---

## ✅ Tekshirish

Render service URL'ingizni oching (masalan):
```
https://olimpiada-bot.onrender.com/
```

Javob:
```json
{
  "status": "ok",
  "service": "Olimpiada Telegram Bot",
  "message": "Bot is running"
}
```

---

## 🎯 Endpoints

- `/` - Service info
- `/health` - Health check
- `/ping` - Simple ping

---

**Bot va Web Server birga ishlaydi!** 🎉
