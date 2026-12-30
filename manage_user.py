#!/usr/bin/env python3
"""
User management script - search, view, delete users
"""
import os
import sys
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import RealDictCursor

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def search_user(search_term):
    """Search user by phone, name, telegram_id, or username"""
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        print(f"🔍 Qidirilmoqda: {search_term}\n")
        
        # Try different search methods
        query = """
            SELECT u.telegram_id, u.username, u.created_at, u.is_registered,
                   r.fullname, r.grade, r.school, r.phone, r.extra_phone
            FROM users u
            LEFT JOIN registrations r ON u.telegram_id = r.telegram_id
            WHERE r.phone LIKE %s 
               OR r.extra_phone LIKE %s
               OR r.fullname ILIKE %s
               OR u.username ILIKE %s
               OR CAST(u.telegram_id AS TEXT) = %s
        """
        
        search_pattern = f"%{search_term}%"
        cursor.execute(query, (search_pattern, search_pattern, search_pattern, 
                               search_pattern, search_term))
        
        users = cursor.fetchall()
        
        if not users:
            print(f"❌ '{search_term}' bo'yicha hech narsa topilmadi!\n")
            return []
        
        print(f"📋 Topilgan foydalanuvchi(lar): {len(users)}\n")
        print("=" * 70)
        
        for i, user in enumerate(users, 1):
            print(f"\n{i}. Telegram ID: {user['telegram_id']}")
            print(f"   Username: @{user['username'] or 'N/A'}")
            print(f"   F.I.SH: {user['fullname'] or 'N/A'}")
            print(f"   Sinf: {user['grade'] or 'N/A'}")
            print(f"   Maktab: {user['school'] or 'N/A'}")
            print(f"   Telefon: {user['phone'] or 'N/A'}")
            print(f"   Qo'shimcha telefon: {user['extra_phone'] or 'N/A'}")
            print(f"   Ro'yxatdan o'tgan: {user['is_registered']}")
            print(f"   Sana: {user['created_at']}")
            print("-" * 70)
        
        cursor.close()
        conn.close()
        
        return users
        
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        return []

def delete_user(telegram_id):
    """Delete user by telegram_id"""
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Get user info first
        cursor.execute("""
            SELECT u.telegram_id, u.username, r.fullname, r.phone
            FROM users u
            LEFT JOIN registrations r ON u.telegram_id = r.telegram_id
            WHERE u.telegram_id = %s
        """, (telegram_id,))
        
        user = cursor.fetchone()
        
        if not user:
            print(f"❌ Telegram ID {telegram_id} topilmadi!")
            return False
        
        print(f"\n👤 O'chiriladigan foydalanuvchi:")
        print(f"   Telegram ID: {user['telegram_id']}")
        print(f"   Username: @{user['username'] or 'N/A'}")
        print(f"   F.I.SH: {user['fullname'] or 'N/A'}")
        print(f"   Telefon: {user['phone'] or 'N/A'}")
        
        confirm = input("\n❓ Haqiqatan ham o'chirmoqchimisiz? (yes/no): ").lower()
        
        if confirm != 'yes':
            print("❌ O'chirish bekor qilindi!")
            return False
        
        # Delete registration
        cursor.execute("DELETE FROM registrations WHERE telegram_id = %s", (telegram_id,))
        reg_deleted = cursor.rowcount
        
        # Delete user
        cursor.execute("DELETE FROM users WHERE telegram_id = %s", (telegram_id,))
        user_deleted = cursor.rowcount
        
        conn.commit()
        
        print(f"\n✅ O'chirildi:")
        print(f"   - Registrations: {reg_deleted}")
        print(f"   - Users: {user_deleted}")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        return False

def main():
    print("=" * 70)
    print("👥 Foydalanuvchilarni boshqarish")
    print("=" * 70)
    
    while True:
        print("\n📋 Menyu:")
        print("1. Qidirish (telefon, ism, telegram_id, username)")
        print("2. O'chirish (telegram_id bo'yicha)")
        print("3. Chiqish")
        
        choice = input("\n👉 Tanlang (1-3): ").strip()
        
        if choice == '1':
            search_term = input("\n🔍 Qidiruv so'rovi: ").strip()
            if search_term:
                users = search_user(search_term)
                
                if users:
                    delete_choice = input("\n❓ Biror foydalanuvchini o'chirmoqchimisiz? (yes/no): ").lower()
                    if delete_choice == 'yes':
                        try:
                            user_num = int(input("👉 Foydalanuvchi raqami (1-{0}): ".format(len(users))).strip())
                            if 1 <= user_num <= len(users):
                                telegram_id = users[user_num - 1]['telegram_id']
                                delete_user(telegram_id)
                        except ValueError:
                            print("❌ Noto'g'ri raqam!")
        
        elif choice == '2':
            telegram_id = input("\n👉 Telegram ID: ").strip()
            if telegram_id.isdigit():
                delete_user(int(telegram_id))
            else:
                print("❌ Noto'g'ri Telegram ID!")
        
        elif choice == '3':
            print("\n👋 Dastur tugadi!")
            break
        
        else:
            print("❌ Noto'g'ri tanlov!")

if __name__ == "__main__":
    main()
