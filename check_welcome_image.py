#!/usr/bin/env python3
"""
Check if welcome image is properly configured
"""
import os
from pathlib import Path

def check_welcome_image():
    """Check if welcome image exists and is valid"""
    
    print("🔍 Welcome rasmini tekshirish...\n")
    
    # Bot images directory
    bot_dir = Path(__file__).parent / 'bot'
    images_dir = bot_dir / 'images'
    welcome_image = images_dir / 'welcome.jpg'
    
    # Check if images directory exists
    if not images_dir.exists():
        print("❌ bot/images/ papka topilmadi!")
        print(f"   Kutilgan joylashuv: {images_dir}")
        return False
    else:
        print(f"✅ bot/images/ papka mavjud")
    
    # Check if welcome.jpg exists
    if not welcome_image.exists():
        print(f"\n⚠️  welcome.jpg fayli topilmadi!")
        print(f"   Kutilgan joylashuv: {welcome_image}")
        print("\n📝 Qanday qilish kerak:")
        print("   1. Sizning rasmingizni tayyorlang")
        print("   2. Uni 'welcome.jpg' nomida saqlang")
        print(f"   3. Uni shu joyga ko'chiring: {welcome_image}")
        return False
    else:
        print(f"✅ welcome.jpg fayli mavjud")
        
        # Check file size
        file_size = welcome_image.stat().st_size
        file_size_mb = file_size / (1024 * 1024)
        
        print(f"   Fayl o'lchami: {file_size_mb:.2f} MB")
        
        if file_size_mb > 10:
            print("   ⚠️  Ogohlantirish: Fayl 10 MB dan katta! Telegram rad etishi mumkin.")
        else:
            print("   ✅ Fayl o'lchami normal (10 MB dan kichik)")
        
        # Check file extension
        if welcome_image.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
            print(f"   ✅ Fayl formati qo'llab-quvvatlanadi: {welcome_image.suffix}")
        else:
            print(f"   ⚠️  Noma'lum fayl formati: {welcome_image.suffix}")
        
        return True
    
    print("\n" + "="*50)

if __name__ == "__main__":
    success = check_welcome_image()
    
    print("\n" + "="*50)
    if success:
        print("✅ HAMMASI TAYYOR! Bot rasmni yuboradi.")
        print("\n📱 Botni test qilish:")
        print("   1. Botni ishga tushiring: python manage.py runbot")
        print("   2. Telegram'da /start buyrug'ini yuboring")
        print("   3. Rasm ko'rinishini tekshiring")
    else:
        print("❌ RASM TOPILMADI! Yuqoridagi qadamlarni bajaring.")
        print("\n📖 Batafsil yo'riqnoma: ADD_WELCOME_IMAGE.md")
    print("="*50 + "\n")
