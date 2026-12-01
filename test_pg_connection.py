"""
Test PostgreSQL direct connection
"""
import os
from dotenv import load_dotenv
from bot.database import db

load_dotenv()

def test_connection():
    print("=" * 60)
    print("🔍 POSTGRESQL TO'G'RIDAN-TO'G'RI CONNECTION TEST")
    print("=" * 60)
    
    try:
        # Test 1: Get users
        print("\n1. Testing users table...")
        result = db._execute_query("SELECT COUNT(*) as count FROM users")
        if result:
            print(f"✅ Users table accessible. Count: {result[0]['count']}")
        else:
            print("❌ Failed to query users table")
            return False
        
        # Test 2: Get registrations
        print("\n2. Testing registrations table...")
        result = db._execute_query("SELECT COUNT(*) as count FROM registrations")
        if result:
            print(f"✅ Registrations table accessible. Count: {result[0]['count']}")
        else:
            print("❌ Failed to query registrations table")
            return False
        
        # Test 3: Get statistics
        print("\n3. Testing get_statistics()...")
        stats = db.get_statistics()
        print(f"✅ Statistics: Total = {stats['total']}")
        
        print("\n" + "=" * 60)
        print("✅ ALL TESTS PASSED! PostgreSQL connection working!")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_connection()
