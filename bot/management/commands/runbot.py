"""
Django management command to run the Telegram bot
"""
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = 'Run the Telegram bot'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting Telegram bot...'))
        from bot.bot import get_bot
        bot = get_bot()
        bot.run()
