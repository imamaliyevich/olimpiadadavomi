"""
Flask Web Service + Telegram Bot with Webhook
Production-ready with async support
"""
import os
import logging
import asyncio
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
WEBHOOK_URL = os.getenv('WEBHOOK_URL', '')  # https://your-service.onrender.com
PORT = int(os.getenv('PORT', 10000))

# Flask app
app = Flask(__name__)

# Telegram bot (lazy initialization)
telegram_app = None
_initialized = False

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
        asyncio.run(initialize_telegram_app())
    
    return telegram_app

@app.route('/')
def home():
    """Home endpoint"""
    webhook_status = "configured" if WEBHOOK_URL else "not configured"
    
    return jsonify({
        'status': 'ok',
        'service': 'Olimpiada Telegram Bot',
        'message': 'Web service is running',
        'webhook_url': WEBHOOK_URL or 'Not set',
        'webhook_status': webhook_status,
        'instructions': 'Visit /set-webhook to configure webhook'
    })

@app.route('/health')
def health():
    """Health check"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/ping')
def ping():
    """Ping endpoint"""
    return 'pong', 200

@app.route('/webhook', methods=['POST'])
def webhook():
    """Webhook endpoint for Telegram"""
    try:
        bot_app = get_telegram_app()
        
        # Get update from Telegram
        update_data = request.get_json(force=True)
        update = Update.de_json(update_data, bot_app.bot)
        
        # Process update in async context
        async def process():
            await bot_app.process_update(update)
        
        asyncio.run(process())
        
        return jsonify({'status': 'ok'}), 200
        
    except Exception as e:
        logger.error(f"Error processing webhook: {e}", exc_info=True)
        return jsonify({'error': str(e)}), 500

@app.route('/set-webhook', methods=['GET', 'POST'])
def set_webhook_route():
    """Set webhook URL"""
    try:
        if not WEBHOOK_URL:
            return jsonify({
                'error': 'WEBHOOK_URL not configured',
                'message': 'Set WEBHOOK_URL environment variable in Render dashboard'
            }), 400
        
        bot_app = get_telegram_app()
        webhook_url = f"{WEBHOOK_URL}/webhook"
        
        # Set webhook synchronously
        import requests
        response = requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook",
            json={'url': webhook_url}
        )
        
        result = response.json()
        
        if result.get('ok'):
            return jsonify({
                'status': 'success',
                'webhook_url': webhook_url,
                'message': 'Webhook set successfully',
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

if __name__ == '__main__':
    logger.info(f"Starting Flask web server on port {PORT}...")
    
    app.run(
        host='0.0.0.0',
        port=PORT,
        debug=False
    )
