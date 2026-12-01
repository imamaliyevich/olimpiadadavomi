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
git commit -m "Fix: Use Python 3.11.0 and psycopg2-binary 2.9.10 for Render"

echo.
echo [3/3] Git push...
git push

echo.
echo ===================================
echo Push muvaffaqiyatli!
echo Render avtomatik deploy qiladi.
echo ===================================
pause
