#!/usr/bin/env python3
"""
Add result_check_count column to users table
"""
import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

def update_database():
    """Add check count column"""
    try:
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()
        
        print("🔄 Database yangilanmoqda...\n")
        
        # Add column
        cursor.execute("""
            ALTER TABLE users 
            ADD COLUMN IF NOT EXISTS result_check_count INTEGER DEFAULT 0
        """)
        
        # Update existing users
        cursor.execute("""
            UPDATE users 
            SET result_check_count = 0 
            WHERE result_check_count IS NULL
        """)
        
        conn.commit()
        
        # Verify
        cursor.execute("""
            SELECT COUNT(*) FROM users WHERE result_check_count = 0
        """)
        
        count = cursor.fetchone()[0]
        
        print(f"✅ Database yangilandi!")
        print(f"   - result_check_count ustuni qo'shildi")
        print(f"   - {count} ta foydalanuvchi yangilandi (0 ga o'rnatildi)")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("📊 DATABASE YANGILANISHI")
    print("=" * 60)
    print()
    
    success = update_database()
    
    print()
    print("=" * 60)
    if success:
        print("✅ Tayyor!")
    else:
        print("❌ Xatolik yuz berdi!")
    print("=" * 60)
