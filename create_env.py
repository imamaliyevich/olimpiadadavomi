"""
Helper script to create .env file with user input
"""
import os
import secrets

def generate_secret_key():
    """Generate a random secret key"""
    return secrets.token_urlsafe(50)

def create_env_file():
    print("=" * 60)
    print("Eljas School Olimpiada Bot - .env File Creator")
    print("=" * 60)
    print()
    
    # Check if .env already exists
    if os.path.exists('.env'):
        response = input(".env fayli allaqachon mavjud. Qayta yaratilsinmi? (y/n): ")
        if response.lower() != 'y':
            print("Bekor qilindi.")
            return
    
    print("Iltimos, quyidagi ma'lumotlarni kiriting:")
    print("-" * 60)
    
    # Get Telegram Bot Token
    print("\n1. TELEGRAM BOT TOKEN")
    print("   BotFather (@BotFather) dan olingan token")
    bot_token = input("   Token: ").strip()
    
    # Get Admin User ID
    print("\n2. ADMIN USER ID")
    print("   Sizning Telegram ID raqamingiz (@userinfobot dan oling)")
    admin_id = input("   Admin ID: ").strip()
    
    # Get Channel Username
    print("\n3. CHANNEL USERNAME")
    print("   Kanal username (default: @Eljas_school)")
    channel = input("   Channel (@Eljas_school): ").strip()
    if not channel:
        channel = "@Eljas_school"
    if not channel.startswith('@'):
        channel = f"@{channel}"
    
    # Get Supabase URL
    print("\n4. SUPABASE URL")
    print("   Supabase Project Settings > API > Project URL")
    supabase_url = input("   URL: ").strip()
    
    # Get Supabase Key
    print("\n5. SUPABASE SERVICE ROLE KEY")
    print("   Supabase Project Settings > API > service_role key")
    print("   (anon key emas!)")
    supabase_key = input("   Key: ").strip()
    
    # Generate SECRET_KEY
    secret_key = generate_secret_key()
    
    # Create .env content
    env_content = f"""# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN={bot_token}
ADMIN_USER_ID={admin_id}
CHANNEL_USERNAME={channel}

# Supabase Configuration
SUPABASE_URL={supabase_url}
SUPABASE_KEY={supabase_key}

# Django Configuration
SECRET_KEY={secret_key}
DEBUG=True
"""
    
    # Write to .env file
    with open('.env', 'w', encoding='utf-8') as f:
        f.write(env_content)
    
    print("\n" + "=" * 60)
    print("✅ .env fayli muvaffaqiyatli yaratildi!")
    print("=" * 60)
    print("\nKeyingi qadamlar:")
    print("1. pip install -r requirements.txt")
    print("2. Supabase da SQL sxemani ishga tushiring (supabase_schema.sql)")
    print("3. python manage.py runbot")
    print("\nQo'llanma: SETUP_GUIDE.md faylini o'qing")
    print()

if __name__ == "__main__":
    try:
        create_env_file()
    except KeyboardInterrupt:
        print("\n\nBekor qilindi.")
    except Exception as e:
        print(f"\n❌ Xato: {e}")
