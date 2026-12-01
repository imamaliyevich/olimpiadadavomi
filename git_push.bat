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
git commit -m "Add Flask web server for Render Web Service"

echo.
echo [3/3] Git push...
git push

echo.
echo ===================================
echo Push muvaffaqiyatli!
echo Render avtomatik deploy qiladi.
echo ===================================
pause
