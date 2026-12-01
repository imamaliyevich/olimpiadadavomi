"""
Script to check if all setup is correct
"""
import os
import sys

def check_file_exists(filepath, description):
    """Check if file exists"""
    if os.path.exists(filepath):
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description} topilmadi: {filepath}")
        return False

def check_env_variables():
    """Check if .env file has all required variables"""
    if not os.path.exists('.env'):
        print("❌ .env fayli topilmadi!")
        print("   'python create_env.py' buyrug'ini ishga tushiring")
        return False
    
    required_vars = [
        'TELEGRAM_BOT_TOKEN',
        'ADMIN_USER_ID',
        'CHANNEL_USERNAME',
        'SUPABASE_URL',
        'SUPABASE_KEY',
        'SECRET_KEY'
    ]
    
    with open('.env', 'r', encoding='utf-8') as f:
        content = f.read()
    
    missing = []
    for var in required_vars:
        if var not in content or f"{var}=" not in content:
            missing.append(var)
    
    if missing:
        print(f"❌ .env faylida quyidagi o'zgaruvchilar topilmadi: {', '.join(missing)}")
        return False
    
    print("✅ .env fayli to'liq")
    return True

def main():
    print("=" * 60)
    print("Eljas School Olimpiada Bot - Setup Checker")
    print("=" * 60)
    print()
    
    all_ok = True
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major >= 3 and python_version.minor >= 8:
        print(f"✅ Python versiyasi: {python_version.major}.{python_version.minor}.{python_version.micro}")
    else:
        print(f"❌ Python versiyasi juda eski: {python_version.major}.{python_version.minor}")
        print("   Python 3.8+ kerak")
        all_ok = False
    
    print()
    
    # Check required files
    print("Fayllar tekshirilmoqda...")
    files_to_check = [
        ('requirements.txt', 'Requirements fayli'),
        ('manage.py', 'Django manage fayli'),
        ('supabase_schema.sql', 'Supabase SQL sxema'),
        ('bot/bot.py', 'Bot asosiy fayli'),
        ('bot/database.py', 'Database moduli'),
        ('bot/keyboards.py', 'Keyboard moduli'),
        ('bot/messages.py', 'Messages moduli'),
        ('bot/utils.py', 'Utils moduli'),
    ]
    
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_ok = False
    
    print()
    
    # Check .env file
    print("Environment o'zgaruvchilari tekshirilmoqda...")
    if not check_env_variables():
        all_ok = False
    
    print()
    
    # Check if packages are installed
    print("Python paketlari tekshirilmoqda...")
    try:
        import django
        print(f"✅ Django o'rnatilgan (version {django.__version__})")
    except ImportError:
        print("❌ Django o'rnatilmagan")
        print("   'pip install -r requirements.txt' buyrug'ini ishga tushiring")
        all_ok = False
    
    try:
        import telegram
        print(f"✅ python-telegram-bot o'rnatilgan (version {telegram.__version__})")
    except ImportError:
        print("❌ python-telegram-bot o'rnatilmagan")
        all_ok = False
    
    try:
        import supabase
        print("✅ supabase o'rnatilgan")
    except ImportError:
        print("❌ supabase o'rnatilmagan")
        all_ok = False
    
    try:
        import openpyxl
        print("✅ openpyxl o'rnatilgan")
    except ImportError:
        print("❌ openpyxl o'rnatilmagan")
        all_ok = False
    
    print()
    print("=" * 60)
    
    if all_ok:
        print("✅ Hammasi tayyor! Bot ishga tushirishingiz mumkin.")
        print()
        print("Keyingi qadamlar:")
        print("1. Supabase da SQL sxemani ishga tushiring:")
        print("   - Supabase > SQL Editor > supabase_schema.sql")
        print("2. Botni ishga tushiring:")
        print("   - python manage.py runbot")
        print()
        print("Muammolar bo'lsa, SETUP_GUIDE.md ni o'qing")
    else:
        print("❌ Ba'zi muammolar topildi. Ularni hal qiling va qayta tekshiring.")
        print()
        print("Yordam uchun:")
        print("- SETUP_GUIDE.md faylini o'qing")
        print("- README.md da to'liq qo'llanma")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
