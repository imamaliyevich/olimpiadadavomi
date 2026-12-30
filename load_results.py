#!/usr/bin/env python3
"""
Load results from Excel file and update bot
"""
import os
import sys

# Add bot directory to path
sys.path.insert(0, os.path.dirname(__file__))

from bot.results_handler import load_results_from_excel, format_result_message

def main():
    print("=" * 70)
    print("📊 EXCEL FAYLDAN NATIJALARNI YUKLASH")
    print("=" * 70)
    print()
    
    # Find Excel file
    excel_files = [f for f in os.listdir('.') if f.endswith('.xlsx') and 'SINF' in f.upper()]
    
    if not excel_files:
        print("❌ Excel fayl topilmadi!")
        print("   Fayl nomi 'SINF' so'zini o'z ichiga olishi kerak.")
        print("   Masalan: '1 - SINF 101 - GRANT BOT UN.xlsx'")
        return
    
    if len(excel_files) > 1:
        print(f"📂 {len(excel_files)} ta fayl topildi:")
        for i, f in enumerate(excel_files, 1):
            print(f"   {i}. {f}")
        
        choice = input("\n👉 Faylni tanlang (1-{0}): ".format(len(excel_files)))
        try:
            excel_file = excel_files[int(choice) - 1]
        except:
            print("❌ Noto'g'ri tanlov!")
            return
    else:
        excel_file = excel_files[0]
    
    print(f"📂 Fayl: {excel_file}")
    print()
    
    # Load results
    print("🔄 Yuklanmoqda...")
    results = load_results_from_excel(excel_file)
    
    if not results:
        print("❌ Natijalar yuklanmadi!")
        print("   Excel fayl formatini tekshiring.")
        return
    
    print(f"✅ {len(results)} ta natija yuklandi!")
    print()
    
    print("📊 Yuklangan natijalar:")
    print("-" * 70)
    
    # Show first 5 results
    for i, (kod, data) in enumerate(list(results.items())[:5], 1):
        grant_text = f"- Grant: {data['grant_foiz']}" if data['grant_foiz'] else "- Grant yo'q"
        print(f"{i}. {data['fio']} - Kod: {kod} - Ball: {data['umumiy_ball']} {grant_text}")
    
    if len(results) > 5:
        print(f"... va yana {len(results) - 5} ta")
    
    # Test a few codes
    print()
    print("-" * 70)
    print("🧪 Test natijalar:")
    print("-" * 70)
    
    test_codes = list(results.keys())[:3]
    for kod in test_codes:
        message = format_result_message(results[kod], kod)
        print(f"\n🔐 Kod: {kod}")
        print(message[:200] + "..." if len(message) > 200 else message)
        print()
    
    print()
    print("=" * 70)
    print("✅ Natijalar muvaffaqiyatli yuklandi!")
    print("=" * 70)
    print()
    print("🧪 Keyingi qadam:")
    print("   1. Botni ishga tushiring: python manage.py runbot")
    print("   2. Telegram'da: /natija")
    print(f"   3. Maxsus kodni kiriting (test: {test_codes[0]})")
    print()

if __name__ == "__main__":
    main()
