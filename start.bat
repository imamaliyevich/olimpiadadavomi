@echo off
echo ====================================
echo Eljas School Olimpiada Bot
echo ====================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Virtual environment topilmadi!
    echo "python -m venv venv" buyrug'ini ishga tushiring
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate

REM Check if .env exists
if not exist ".env" (
    echo .env fayli topilmadi!
    echo "python create_env.py" buyrug'ini ishga tushiring
    pause
    exit /b 1
)

echo Bot ishga tushirilmoqda...
echo.
python manage.py runbot

pause
