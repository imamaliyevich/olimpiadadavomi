"""
Web server for Render.com health checks
Bot runs in background thread
"""
import os
import threading
from flask import Flask, jsonify
from bot.bot import get_bot

app = Flask(__name__)

@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'service': 'Olimpiada Telegram Bot',
        'message': 'Bot is running'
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
    bot = get_bot()
    bot.run()

if __name__ == '__main__':
    # Start bot in background thread
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()
    
    # Start Flask web server
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port, debug=False)
