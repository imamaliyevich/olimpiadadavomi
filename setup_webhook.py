"""
Script to manually set up Telegram webhook for the bot
Run this after deploying to Render
"""
import requests
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
WEBHOOK_URL = "https://olimpiada-juzd.onrender.com/webhook"

def set_webhook():
    """Set the webhook URL for the bot"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook"
    data = {
        'url': WEBHOOK_URL,
        'drop_pending_updates': True  # Clear any pending updates from polling mode
    }
    
    print(f"Setting webhook to: {WEBHOOK_URL}")
    response = requests.post(url, json=data)
    result = response.json()
    
    if result.get('ok'):
        print("✅ Webhook set successfully!")
        print(f"Response: {result}")
    else:
        print("❌ Failed to set webhook")
        print(f"Error: {result}")
    
    return result

def get_webhook_info():
    """Get current webhook information"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo"
    response = requests.get(url)
    result = response.json()
    
    if result.get('ok'):
        info = result['result']
        print("\n📋 Current Webhook Info:")
        print(f"  URL: {info.get('url', 'Not set')}")
        print(f"  Pending updates: {info.get('pending_update_count', 0)}")
        print(f"  Last error: {info.get('last_error_message', 'None')}")
        if info.get('last_error_date'):
            print(f"  Last error date: {info.get('last_error_date')}")
    
    return result

def delete_webhook():
    """Delete the webhook (useful for switching back to polling)"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
    response = requests.post(url)
    result = response.json()
    
    if result.get('ok'):
        print("🗑️ Webhook deleted successfully")
    else:
        print("❌ Failed to delete webhook")
    
    return result

if __name__ == "__main__":
    print("=" * 60)
    print("Telegram Bot Webhook Setup")
    print("=" * 60)
    
    if not BOT_TOKEN:
        print("❌ Error: TELEGRAM_BOT_TOKEN not found in .env file")
        exit(1)
    
    # Show current status
    get_webhook_info()
    
    print("\n" + "=" * 60)
    choice = input("\nWhat would you like to do?\n1. Set webhook\n2. Delete webhook\n3. Check webhook info only\n\nChoice (1-3): ")
    
    if choice == "1":
        set_webhook()
        print("\n✅ Webhook configured! Now test your bot in Telegram by sending /start")
    elif choice == "2":
        delete_webhook()
    elif choice == "3":
        pass
    else:
        print("Invalid choice")
    
    print("\n" + "=" * 60)
    print("Final webhook status:")
    get_webhook_info()
    print("=" * 60)
