"""
Flask Web Service + Telegram Bot with Webhook
Fast and production-ready
"""
import os
import logging
import asyncio
import requests
from flask import Flask, request, jsonify
from telegram import Update
from dotenv import load_dotenv

load_dotenv()

# Logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Configuration
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
PORT = int(os.getenv('PORT', 10000))

# Auto-detect webhook URL from request
def get_webhook_url():
    """Auto-detect webhook URL"""
    webhook_from_env = os.getenv('WEBHOOK_URL', '')
    if webhook_from_env:
        return webhook_from_env.rstrip('/')
    return None

# Flask app
app = Flask(__name__)

# Global event loop for async operations
_event_loop = None

def get_or_create_event_loop():
    """Get or create event loop for async operations"""
    global _event_loop
    
    if _event_loop is None or _event_loop.is_closed():
        _event_loop = asyncio.new_event_loop()
        asyncio.set_event_loop(_event_loop)
    
    return _event_loop

# Telegram bot (pre-initialized on startup)
telegram_app = None
_initialized = False

def setup_webhook_on_startup():
    """Setup webhook automatically on startup"""
    try:
        # Try to get webhook URL
        webhook_url = get_webhook_url()
        
        # If not set, try to auto-detect from Render
        if not webhook_url:
            render_service = os.getenv('RENDER_SERVICE_NAME')
            if render_service:
                webhook_url = f"https://{render_service}.onrender.com"
                logger.info(f"Auto-detected webhook URL: {webhook_url}")
        
        if webhook_url:
            full_webhook_url = f"{webhook_url}/webhook"
            response = requests.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook",
                json={
                    'url': full_webhook_url,
                    'drop_pending_updates': True,
                    'max_connections': 40
                },
                timeout=10
            )
            
            result = response.json()
            if result.get('ok'):
                logger.info(f"✅ Webhook set successfully to: {full_webhook_url}")
            else:
                logger.error(f"❌ Failed to set webhook: {result}")
        else:
            logger.warning("⚠️ WEBHOOK_URL not configured")
            
    except Exception as e:
        logger.error(f"Error setting webhook on startup: {e}")

async def initialize_telegram_app():
    """Initialize telegram application (async)"""
    global telegram_app, _initialized
    
    if telegram_app is None:
        logger.info("Initializing Telegram bot...")
        from bot.bot import OlimpiadaBot
        
        bot_instance = OlimpiadaBot()
        telegram_app = bot_instance.application
        
        # Initialize the application
        if not _initialized:
            await telegram_app.initialize()
            _initialized = True
            logger.info("Bot initialized successfully")
    
    return telegram_app

def get_telegram_app():
    """Get or create telegram application (sync wrapper)"""
    global telegram_app
    
    if telegram_app is None:
        loop = get_or_create_event_loop()
        loop.run_until_complete(initialize_telegram_app())
    
    return telegram_app

@app.route('/')
def home():
    """Home endpoint"""
    webhook_url = get_webhook_url()
    webhook_status = "✅ Configured" if webhook_url else "⚠️ Not configured"
    
    return jsonify({
        'status': 'ok',
        'service': 'Olimpiada Telegram Bot',
        'message': 'Bot is running',
        'webhook_url': webhook_url or 'Not set - Add WEBHOOK_URL env variable',
        'webhook_status': webhook_status,
        'bot_username': '@your_bot',
        'instructions': 'Send /start to the bot in Telegram'
    })

@app.route('/health')
def health():
    """Health check for uptime monitoring"""
    return jsonify({'status': 'healthy', 'uptime': 'ok'}), 200

@app.route('/ping')
def ping():
    """Fast ping endpoint"""
    return 'pong', 200

@app.route('/webhook', methods=['POST'])
def webhook():
    """Webhook endpoint for Telegram - FAST processing"""
    try:
        bot_app = get_telegram_app()
        
        # Get update from Telegram
        update_data = request.get_json(force=True)
        update = Update.de_json(update_data, bot_app.bot)
        
        # Process update using shared event loop
        loop = get_or_create_event_loop()
        
        async def process():
            await bot_app.process_update(update)
        
        loop.run_until_complete(process())
        
        return '', 200  # Empty response for speed
        
    except Exception as e:
        logger.error(f"Webhook error: {e}", exc_info=True)
        return '', 500

@app.route('/set-webhook', methods=['GET', 'POST'])
def set_webhook_route():
    """Manually set webhook URL"""
    try:
        webhook_url = get_webhook_url()
        
        if not webhook_url:
            return jsonify({
                'error': 'WEBHOOK_URL not configured',
                'message': 'Add WEBHOOK_URL=https://olimpiada-juzd.onrender.com to Render environment variables',
                'instructions': 'Go to Render Dashboard > Environment > Add WEBHOOK_URL'
            }), 400
        
        full_webhook_url = f"{webhook_url}/webhook"
        
        response = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook",
            json={
                'url': full_webhook_url,
                'drop_pending_updates': True,
                'max_connections': 40
            },
            timeout=10
        )
        
        result = response.json()
        
        if result.get('ok'):
            return jsonify({
                'status': 'success',
                'webhook_url': full_webhook_url,
                'message': '✅ Webhook configured! Bot is ready.',
                'next_step': 'Send /start to your bot in Telegram',
                'telegram_response': result
            }), 200
        else:
            return jsonify({
                'error': 'Failed to set webhook',
                'telegram_response': result
            }), 500
            
    except Exception as e:
        logger.error(f"Error setting webhook: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/webhook-info')
def webhook_info():
    """Get webhook info"""
    try:
        import requests
        response = requests.get(
            f"https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo"
        )
        
        return jsonify(response.json()), 200
        
    except Exception as e:
        logger.error(f"Error getting webhook info: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/delete-webhook')
def delete_webhook():
    """Delete webhook (switch to polling)"""
    try:
        import requests
        response = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
        )
        
        return jsonify({
            'status': 'success',
            'message': 'Webhook deleted',
            'telegram_response': response.json()
        }), 200
        
    except Exception as e:
        logger.error(f"Error deleting webhook: {e}")
        return jsonify({'error': str(e)}), 500

# Initialize bot when gunicorn starts (not just in __main__)
logger.info("🚀 Initializing Telegram bot on startup...")
try:
    get_telegram_app()
    logger.info("✅ Bot initialized successfully")
except Exception as e:
    logger.error(f"❌ Failed to initialize bot: {e}")

# Setup webhook automatically on startup
logger.info("🔗 Setting up webhook...")
setup_webhook_on_startup()

if __name__ == '__main__':
    logger.info(f"Starting Flask web server on port {PORT}...")
    
    app.run(
        host='0.0.0.0',
        port=PORT,
        debug=False
    )
