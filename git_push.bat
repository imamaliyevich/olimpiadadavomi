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
git commit -m "Fix: Flask server and bot conflict issue"

echo.
echo [3/3] Git push...
git push

echo.
echo ===================================
echo Push muvaffaqiyatli!
echo ===================================
echo.
echo RENDER DASHBOARD'DA:
echo 1. Manual Deploy -^> Clear build cache ^& deploy
echo 2. Yoki Suspend -^> Resume qiling
echo.
pause
