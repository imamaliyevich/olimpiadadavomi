"""
Flask Web Service + Telegram Bot with Webhook
"""
import os
import logging
from flask import Flask, request, jsonify
from telegram import Update
from telegram.ext import Application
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
WEBHOOK_URL = os.getenv('WEBHOOK_URL')  # https://your-service.onrender.com
PORT = int(os.getenv('PORT', 10000))

# Flask app
app = Flask(__name__)

# Telegram bot
telegram_app = None

def setup_bot():
    """Setup telegram bot with handlers"""
    global telegram_app
    
    from bot.bot import OlimpiadaBot
    
    bot_instance = OlimpiadaBot()
    telegram_app = bot_instance.application
    
    logger.info("Bot setup completed")
    return telegram_app

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({
        'status': 'ok',
        'service': 'Olimpiada Telegram Bot',
        'message': 'Web service is running',
        'webhook': WEBHOOK_URL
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
async def webhook():
    """Webhook endpoint for Telegram"""
    try:
        if telegram_app is None:
            return jsonify({'error': 'Bot not initialized'}), 500
        
        # Get update from Telegram
        update = Update.de_json(request.get_json(force=True), telegram_app.bot)
        
        # Process update
        await telegram_app.process_update(update)
        
        return jsonify({'status': 'ok'}), 200
    except Exception as e:
        logger.error(f"Error processing webhook: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/set-webhook', methods=['GET', 'POST'])
async def set_webhook():
    """Set webhook URL"""
    try:
        if telegram_app is None:
            return jsonify({'error': 'Bot not initialized'}), 500
        
        webhook_url = f"{WEBHOOK_URL}/webhook"
        result = await telegram_app.bot.set_webhook(webhook_url)
        
        if result:
            return jsonify({
                'status': 'success',
                'webhook_url': webhook_url,
                'message': 'Webhook set successfully'
            }), 200
        else:
            return jsonify({'error': 'Failed to set webhook'}), 500
    except Exception as e:
        logger.error(f"Error setting webhook: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Setup bot
    logger.info("Setting up Telegram bot...")
    setup_bot()
    
    # Run Flask
    logger.info(f"Starting Flask web server on port {PORT}...")
    
    app.run(
        host='0.0.0.0',
        port=PORT,
        debug=False
    )
