"""
Test Supabase connection
"""
import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

def test_connection():
    url = os.getenv('SUPABASE_URL')
    key = os.getenv('SUPABASE_KEY')
    
    print(f"Testing connection to: {url}")
    print(f"Key starts with: {key[:20]}..." if key else "No key found")
    
    try:
        supabase: Client = create_client(url, key)
        
        # Test: Get users table
        print("\n1. Testing users table...")
        result = supabase.table('users').select("count", count='exact').execute()
        print(f"✅ Users table accessible. Count: {result.count}")
        
        # Test: Get registrations table
        print("\n2. Testing registrations table...")
        result = supabase.table('registrations').select("count", count='exact').execute()
        print(f"✅ Registrations table accessible. Count: {result.count}")
        
        print("\n✅ All tests passed! Connection is working.")
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_connection()
