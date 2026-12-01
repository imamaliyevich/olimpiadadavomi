"""
Check which Supabase keys are available and work
"""
import os
from dotenv import load_dotenv

load_dotenv()

url = os.getenv('SUPABASE_URL')
key = os.getenv('SUPABASE_KEY')

print("=" * 60)
print("🔍 SUPABASE CONNECTION MA'LUMOTLARI")
print("=" * 60)
print(f"\n📍 URL: {url}")
print(f"\n🔑 Current Key Type: ", end="")

# Determine key type
if key:
    # Decode JWT to check role
    import base64
    import json
    
    try:
        # JWT format: header.payload.signature
        parts = key.split('.')
        if len(parts) == 3:
            # Decode payload (add padding if needed)
            payload = parts[1]
            # Add padding
            payload += '=' * (4 - len(payload) % 4)
            decoded = base64.b64decode(payload)
            data = json.loads(decoded)
            role = data.get('role', 'unknown')
            print(f"{role.upper()}")
            print(f"   Key starts: {key[:30]}...")
        else:
            print("UNKNOWN FORMAT")
    except Exception as e:
        print(f"ERROR decoding: {e}")
else:
    print("❌ KEY NOT FOUND!")

print("\n" + "=" * 60)
print("💡 TAVSIYALAR")
print("=" * 60)

print("\n1️⃣ Agar 'service_role' ko'rsatilsa:")
print("   - SQL Editor'da GRANT permissions ishlatish kerak")
print("   - grant_permissions.sql faylini ishga tushiring")

print("\n2️⃣ Agar 'anon' ko'rsatilsa:")
print("   - Anon key ishlamoqda")
print("   - Lekin RLS yoqilgan bo'lsa, policy kerak")

print("\n3️⃣ TAVSIYA: SQL Editor'da quyidagini bajaring:")
print("   ```sql")
print("   GRANT ALL ON public.users TO service_role;")
print("   GRANT ALL ON public.registrations TO service_role;")
print("   GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO service_role;")
print("   ALTER TABLE public.users DISABLE ROW LEVEL SECURITY;")
print("   ALTER TABLE public.registrations DISABLE ROW LEVEL SECURITY;")
print("   ```")

print("\n" + "=" * 60)
