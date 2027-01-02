"""
Test results statistics functions
"""
from bot.database import db

# Test 1: Get results view statistics
print("=" * 50)
print("TEST 1: Results View Statistics")
print("=" * 50)

view_stats = db.get_results_view_statistics()
print(f"Total users checked: {view_stats.get('total_users_checked', 0)}")
print(f"Total checks: {view_stats.get('total_checks', 0)}")
print(f"Users reached limit: {view_stats.get('users_reached_limit', 0)}")

# Test 2: Get grant feedback summary
print("\n" + "=" * 50)
print("TEST 2: Grant Feedback Summary")
print("=" * 50)

feedback_stats = db.get_grant_feedback_summary()
print(f"Total feedback: {feedback_stats.get('total_feedback', 0)}")
print(f"Will use: {feedback_stats.get('will_use', 0)}")
print(f"Won't use: {feedback_stats.get('wont_use', 0)}")

# Test 3: Check users table
print("\n" + "=" * 50)
print("TEST 3: Sample Users with Check Count")
print("=" * 50)

query = "SELECT telegram_id, result_check_count FROM users WHERE result_check_count > 0 LIMIT 5"
result = db._execute_query(query)
if result:
    for row in result:
        print(f"User {row['telegram_id']}: {row['result_check_count']} checks")
else:
    print("No users with check count > 0")

print("\n" + "=" * 50)
print("Tests completed!")
print("=" * 50)
