"""
Test results view export
"""
from bot.database import db
from bot.results_view_export import export_results_view_to_excel

print("=" * 50)
print("Testing Results View Export")
print("=" * 50)

# Get users who viewed results
users_data = db.get_users_who_viewed_results()

print(f"\nFound {len(users_data)} users who viewed results")

if len(users_data) > 0:
    print("\nFirst 3 users:")
    for i, user in enumerate(users_data[:3], 1):
        print(f"{i}. User {user['telegram_id']}: {user['result_check_count']} checks")
        print(f"   Name: {user.get('fullname', 'N/A')}")
        print(f"   Phone: {user.get('phone', 'N/A')}")
    
    print("\nCreating Excel file...")
    file_path = export_results_view_to_excel(users_data)
    
    if file_path:
        print(f"✅ Excel file created: {file_path}")
    else:
        print("❌ Failed to create Excel file")
else:
    print("No users found!")

print("\n" + "=" * 50)
