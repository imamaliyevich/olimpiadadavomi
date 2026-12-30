"""
Reset check count for specific user by phone number
"""
import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# Database connection
DATABASE_URL = os.environ.get("DATABASE_URL")

def reset_check_count_by_phone(phone):
    """Reset check count for user with specific phone"""
    
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    
    # Find user by phone in registrations table
    cur.execute("""
        SELECT telegram_id FROM registrations WHERE phone = %s
    """, (phone,))
    
    result = cur.fetchone()
    
    if not result:
        print(f"❌ Foydalanuvchi topilmadi: {phone}")
        cur.close()
        conn.close()
        return
    
    telegram_id = result[0]
    
    # Reset check count
    cur.execute("""
        UPDATE users 
        SET result_check_count = 0 
        WHERE telegram_id = %s
        RETURNING result_check_count
    """, (telegram_id,))
    
    conn.commit()
    
    print(f"✅ Foydalanuvchi {phone} (ID: {telegram_id}) urinish soni 0 ga qaytarildi!")
    
    cur.close()
    conn.close()

if __name__ == "__main__":
    reset_check_count_by_phone("+998500171649")
