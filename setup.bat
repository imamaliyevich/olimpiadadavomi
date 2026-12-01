@echo off
echo ====================================
echo Eljas School Olimpiada Bot - Setup
echo ====================================
echo.

REM Create virtual environment
echo [1/4] Virtual environment yaratilmoqda...
python -m venv venv
if %ERRORLEVEL% NEQ 0 (
    echo Xato: Virtual environment yaratilmadi!
    pause
    exit /b 1
)

REM Activate virtual environment
echo [2/4] Virtual environment faollashtirilmoqda...
call venv\Scripts\activate

REM Install requirements
echo [3/4] Paketlar o'rnatilmoqda (bu biroz vaqt olishi mumkin)...
pip install --upgrade pip
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Xato: Paketlar o'rnatilmadi!
    pause
    exit /b 1
)

REM Create .env file
echo [4/4] .env fayli yaratilmoqda...
python create_env.py

echo.
echo ====================================
echo Setup yakunlandi!
echo ====================================
echo.
echo Keyingi qadamlar:
echo 1. Supabase da SQL sxemani ishga tushiring
echo 2. start.bat ni ishga tushirib botni boshlang
echo.
pause
