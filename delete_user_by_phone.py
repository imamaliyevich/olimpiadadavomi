#!/usr/bin/env python3
"""
Delete user by phone number from database
"""
import os
import sys
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')
PHONE_TO_DELETE = "+998500171649"

def delete_user_by_phone(phone):
    """Delete user and registration by phone number"""
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        print(f"🔍 Qidirilmoqda: {phone}")
        
        # Find user by phone
        cursor.execute("""
            SELECT u.telegram_id, u.username, u.created_at,
                   r.fullname, r.grade, r.school
            FROM users u
            LEFT JOIN registrations r ON u.telegram_id = r.telegram_id
            WHERE r.phone = %s OR r.extra_phone = %s
        """, (phone, phone))
        
        users = cursor.fetchall()
        
        if not users:
            print(f"❌ {phone} raqamli foydalanuvchi topilmadi!")
            return False
        
        print(f"\n📋 Topilgan foydalanuvchi(lar): {len(users)}\n")
        
        for user in users:
            print(f"👤 Telegram ID: {user['telegram_id']}")
            print(f"   Username: @{user['username'] or 'N/A'}")
            print(f"   F.I.SH: {user['fullname'] or 'N/A'}")
            print(f"   Sinf: {user['grade'] or 'N/A'}")
            print(f"   Maktab: {user['school'] or 'N/A'}")
            print(f"   Ro'yxatdan o'tgan: {user['created_at']}")
            print()
        
        # Confirm deletion
        confirm = input("❓ Haqiqatan ham o'chirmoqchimisiz? (yes/no): ").lower()
        
        if confirm != 'yes':
            print("❌ O'chirish bekor qilindi!")
            return False
        
        print("\n🗑️ O'chirilmoqda...")
        
        # Delete from registrations and users
        for user in users:
            telegram_id = user['telegram_id']
            
            # Delete registration
            cursor.execute("DELETE FROM registrations WHERE telegram_id = %s", (telegram_id,))
            reg_deleted = cursor.rowcount
            
            # Delete user
            cursor.execute("DELETE FROM users WHERE telegram_id = %s", (telegram_id,))
            user_deleted = cursor.rowcount
            
            print(f"✅ Telegram ID {telegram_id}:")
            print(f"   - Registrations: {reg_deleted} o'chirildi")
            print(f"   - Users: {user_deleted} o'chirildi")
        
        conn.commit()
        print(f"\n✅ Jami {len(users)} foydalanuvchi o'chirildi!")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("🗑️  Foydalanuvchini o'chirish")
    print("=" * 50)
    print(f"📞 Telefon: {PHONE_TO_DELETE}")
    print("=" * 50)
    print()
    
    success = delete_user_by_phone(PHONE_TO_DELETE)
    
    if success:
        print("\n" + "=" * 50)
        print("✅ Muvaffaqiyatli o'chirildi!")
        print("=" * 50)
    else:
        print("\n" + "=" * 50)
        print("❌ O'chirish amalga oshmadi!")
        print("=" * 50)
