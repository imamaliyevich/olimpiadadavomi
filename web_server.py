"""
Web server for Render.com health checks
Bot runs in background thread
"""
import os
import sys
import logging
from threading import Thread
from flask import Flask, jsonify

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Global variable to track bot status
bot_status = {'running': False, 'error': None}

@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'service': 'Olimpiada Telegram Bot',
        'message': 'Bot is running',
        'bot_status': bot_status
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/ping')
def ping():
    """Ping endpoint"""
    return 'pong', 200

def run_bot():
    """Run telegram bot in background"""
    try:
        logger.info("Starting Telegram bot in background thread...")
        from bot.bot import get_bot
        
        bot = get_bot()
        bot_status['running'] = True
        bot.run()
    except Exception as e:
        logger.error(f"Error running bot: {e}")
        bot_status['error'] = str(e)
        bot_status['running'] = False

if __name__ == '__main__':
    # Start bot in background thread
    logger.info("Starting bot thread...")
    bot_thread = Thread(target=run_bot, daemon=True)
    bot_thread.start()
    
    # Give bot time to start
    import time
    time.sleep(3)
    
    # Start Flask web server on main thread
    port = int(os.environ.get('PORT', 10000))
    logger.info(f"Starting Flask web server on port {port}...")
    
    app.run(
        host='0.0.0.0', 
        port=port, 
        debug=False,
        use_reloader=False  # Important: prevent double bot instances
    )
