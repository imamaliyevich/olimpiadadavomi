@echo off
echo ===================================
echo GitHub'ga Push Qilish
echo ===================================
echo.

cd /d %~dp0

echo [1/3] Git add...
git add .

echo.
echo [2/3] Git commit...
git commit -m "Add webhook mode for web service"

echo.
echo [3/3] Git push...
git push

echo.
echo ===================================
echo Push muvaffaqiyatli!
echo ===================================
echo.
echo KEYINGI QADAMLAR:
echo.
echo 1. Render Dashboard -^> Settings -^> Environment
echo    WEBHOOK_URL = https://your-service.onrender.com
echo.
echo 2. Deploy tugagandan keyin:
echo    https://your-service.onrender.com/set-webhook
echo.
echo 3. Telegram'da test qiling!
echo.
pause
