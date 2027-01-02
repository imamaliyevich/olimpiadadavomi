"""
Main Telegram Bot Implementation
"""
import os
import logging
import asyncio
from datetime import datetime
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ConversationHandler,
    filters,
    ContextTypes
)
from dotenv import load_dotenv

from .database import db
from .keyboards import *
from .messages import get_message, format_admin_notification, format_statistics
from .utils import validate_phone, export_to_excel
from .results_handler_new import load_results_from_excel, format_result_message


load_dotenv()

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get configuration
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
ADMIN_USER_ID = int(os.getenv('ADMIN_USER_ID', 0))
ADMIN_USER_ID_2 = int(os.getenv('ADMIN_USER_ID_2', 0))
CHANNEL_USERNAME = os.getenv('CHANNEL_USERNAME', '@Eljas_school')

# Admin IDs list
ADMIN_IDS = [ADMIN_USER_ID, ADMIN_USER_ID_2]

# Results storage
RESULTS_DATA = {}  # Will be loaded from Excel
RESULTS_FILE_PATH = None  # Path to Excel file

def load_results_on_startup():
    """Load results from Excel file on bot startup"""
    global RESULTS_DATA, RESULTS_FILE_PATH
    
    import os
    from bot.results_handler_new import load_results_from_excel
    
    # Find Excel file - prioritize "Tayyori - 101 ta grant" file
    excel_files = [f for f in os.listdir('.') if f.endswith('.xlsx') and 'Tayyori' in f and not f.startswith('~')]
    
    if not excel_files:
        # Fallback to old file if new one not found
        excel_files = [f for f in os.listdir('.') if f.endswith('.xlsx') and 'SINF' in f.upper() and not f.startswith('~')]
    
    if excel_files:
        excel_file = excel_files[0]  # Take first one
        logger.info(f"Loading results from: {excel_file}")
        
        RESULTS_DATA = load_results_from_excel(excel_file)
        RESULTS_FILE_PATH = os.path.abspath(excel_file)
        
        logger.info(f"✅ Loaded {len(RESULTS_DATA)} results")
    else:
        logger.warning("⚠️ No Excel file found with 'SINF' in name")

# Conversation states
(LANGUAGE, SUBSCRIPTION, FULLNAME, GRADE, SPECIALTY_FIRST, SPECIALTY_SECOND, EDU_LANGUAGE, 
 SCHOOL, PARENT, PHONE, EXTRA_PHONE, CONFIRM, 
 BROADCAST_TITLE, BROADCAST_CONTENT, 
 POLL_QUESTION, POLL_OPTIONS,
 CHECK_RESULT_CODE, GRANT_FEEDBACK, GRANT_REASON, GRANT_CUSTOM_REASON, ADMIN_CHECK_CODE) = range(21)

class OlimpiadaBot:
    def __init__(self):
        self.application = None
        self.setup_application()
        # Load results on startup
        load_results_on_startup()
    
    def setup_application(self):
        """Setup telegram application with optimizations"""
        # Tezlashtirish uchun pool size va timeout sozlamalari
        self.application = (
            Application.builder()
            .token(BOT_TOKEN)
            .connect_timeout(10.0)  # 10 soniya timeout
            .read_timeout(10.0)
            .write_timeout(10.0)
            .pool_timeout(10.0)
            .get_updates_connect_timeout(10.0)
            .get_updates_read_timeout(10.0)
            .get_updates_pool_timeout(10.0)
            .build()
        )
        self.setup_handlers()
    
    def setup_handlers(self):
        """Setup all bot handlers"""
        # Start command
        self.application.add_handler(CommandHandler("start", self.start_command))
        
        # Results command
        self.application.add_handler(CommandHandler("natija", self.check_result_command))
        
        # Admin command
        self.application.add_handler(CommandHandler("admin", self.admin_command))
        
        # Registration conversation
        registration_handler = ConversationHandler(
            entry_points=[CallbackQueryHandler(self.language_selected, pattern='^lang_')],
            states={
                SUBSCRIPTION: [
                    CallbackQueryHandler(self.check_subscription, pattern='^check_subscription$')
                ],
                FULLNAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_fullname)],
                GRADE: [CallbackQueryHandler(self.receive_grade, pattern='^grade_')],
                SPECIALTY_FIRST: [CallbackQueryHandler(self.receive_specialty_first, pattern='^specialty_')],
                SPECIALTY_SECOND: [CallbackQueryHandler(self.receive_specialty_second, pattern='^specialty_')],
                EDU_LANGUAGE: [CallbackQueryHandler(self.receive_edu_language, pattern='^edu_lang_')],
                SCHOOL: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_school)],
                PARENT: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_parent)],
                PHONE: [
                    MessageHandler(filters.CONTACT, self.receive_phone),
                    MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_phone)
                ],
                EXTRA_PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_extra_phone)],
                CONFIRM: [
                    CallbackQueryHandler(self.confirm_registration, pattern='^confirm_yes$'),
                    CallbackQueryHandler(self.edit_data, pattern='^confirm_edit$'),
                    CallbackQueryHandler(self.edit_field, pattern='^edit_'),
                    CallbackQueryHandler(self.show_confirmation, pattern='^back_to_confirm$'),
                    CallbackQueryHandler(self.handle_eljas_decision, pattern='^(continue|stop)_registration$')
                ],
            },
            fallbacks=[CommandHandler("start", self.start_command)],
            allow_reentry=True,
            per_message=False
        )
        self.application.add_handler(registration_handler)
        
        # Admin callback handlers (outside conversation) - MUST BE BEFORE admin_handler
        self.application.add_handler(CallbackQueryHandler(self.handle_admin_callbacks, pattern='^(admin_grant_stats|grant_export_.*|admin_menu|admin_results_stats|export_results_view)$'))
        
        # Admin handlers
        admin_handler = ConversationHandler(
            entry_points=[CallbackQueryHandler(self.admin_menu, pattern='^admin_')],
            states={
                BROADCAST_TITLE: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_broadcast_title)],
                BROADCAST_CONTENT: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_broadcast_content)],
                POLL_QUESTION: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_poll_question)],
                POLL_OPTIONS: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_poll_options)],
                ADMIN_CHECK_CODE: [MessageHandler(filters.TEXT & ~filters.COMMAND, self.admin_receive_code)],
            },
            fallbacks=[CommandHandler("admin", self.admin_command)],
            allow_reentry=True
        )
        self.application.add_handler(admin_handler)
        
        # Results check handler
        results_handler = ConversationHandler(
            entry_points=[
                CommandHandler("natija", self.check_result_command),
                CallbackQueryHandler(self.check_result_button, pattern='^check_results$')
            ],
            states={
                CHECK_RESULT_CODE: [
                    MessageHandler(filters.TEXT & ~filters.COMMAND, self.receive_result_code),
                    CallbackQueryHandler(self.grant_feedback_yes, pattern='^grant_yes$'),
                    CallbackQueryHandler(self.grant_feedback_no, pattern='^grant_no$'),
                ],
                GRANT_REASON: [
                    CallbackQueryHandler(self.grant_reason_selected, pattern='^reason_'),
                ],
                GRANT_CUSTOM_REASON: [
                    MessageHandler(filters.TEXT & ~filters.COMMAND, self.grant_custom_reason),
                ],
            },
            fallbacks=[CommandHandler("start", self.start_command), CommandHandler("cancel", self.start_command)],
            allow_reentry=True
        )
        self.application.add_handler(results_handler)
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        user = update.effective_user
        
        # Check if user exists in database
        db_user = db.get_user(user.id)
        if not db_user:
            # Create new user
            db.create_user(user.id, user.username)
        
        # Admin uchun faqat Admin Panel
        if user.id in ADMIN_IDS:
            await update.message.reply_text(
                "👨‍💼 Admin Panel",
                reply_markup=get_admin_keyboard()
            )
        else:
            # Oddiy foydalanuvchi - ro'yxatdan o'tganligini tekshirish
            registration = db.get_registration(user.id)
            if registration:
                # Allaqachon ro'yxatdan o'tgan - Natijani bilish tugmasi bilan
                from telegram import InlineKeyboardButton, InlineKeyboardMarkup
                
                keyboard = [[InlineKeyboardButton("🏆 Natijani bilish", callback_data='check_results')]]
                
                await update.message.reply_text(
                    "✅ Siz allaqachon ro'yxatdan o'tgansiz!\n\n"
                    "📋 Sizning ma'lumotlaringiz:\n\n"
                    f"👤 F.I.SH: {registration.get('fullname', '—')}\n"
                    f"📚 Sinf: {registration.get('grade', '—')}\n"
                    f"🏫 Maktab: {registration.get('school', '—')}\n\n"
                    "🏆 Olimpiada natijalaringizni bilish uchun tugmani bosing!",
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )
            else:
                # Ro'yxatdan o'tmagan - rasm va til tanlash
                try:
                    # Rasm joylashuvini tekshirish
                    image_path = os.path.join(os.path.dirname(__file__), 'images', 'welcome.jpg')
                    
                    # Agar rasm mavjud bo'lsa - rasmni yuborish
                    if os.path.exists(image_path):
                        with open(image_path, 'rb') as photo:
                            await update.message.reply_photo(
                                photo=photo,
                                caption="🎓 Tilni tanlang / Выберите язык",
                                reply_markup=get_language_keyboard()
                            )
                    else:
                        # Agar rasm topilmasa - oddiy xabar
                        logger.info(f"Welcome image not found at {image_path}, using text message")
                        await update.message.reply_text(
                            get_message('uz', 'welcome'),
                            reply_markup=get_language_keyboard()
                        )
                except Exception as e:
                    logger.error(f"Error sending welcome message: {e}", exc_info=True)
                    # Xatolik bo'lsa - oddiy xabar
                    await update.message.reply_text(
                        get_message('uz', 'welcome'),
                        reply_markup=get_language_keyboard()
                    )
    
    async def language_selected(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle language selection"""
        query = update.callback_query
        await query.answer()
        
        language = query.data.split('_')[1]
        context.user_data['language'] = language
        
        # Update user language in database
        db.update_user(query.from_user.id, {'language': language})
        
        # Initialize registration data
        context.user_data['registration'] = {
            'telegram_id': query.from_user.id,
            'language': language
        }
        
        # Check subscription - HAR DOIM tekshirish
        try:
            member = await context.bot.get_chat_member(CHANNEL_USERNAME, query.from_user.id)
            if member.status in ['member', 'administrator', 'creator']:
                # A'zo bo'lgan - to'g'ridan-to'g'ri F.I.SH so'rash
                # Delete previous message (might be photo or text)
                try:
                    await query.message.delete()
                except:
                    pass
                
                await context.bot.send_message(
                    chat_id=query.from_user.id,
                    text=get_message(language, 'subscription_confirmed')
                )
                await context.bot.send_message(
                    chat_id=query.from_user.id,
                    text=get_message(language, 'ask_fullname')
                )
                return FULLNAME
            else:
                # A'zo bo'lmagan - obuna so'rash
                channel_url = f"https://t.me/{CHANNEL_USERNAME.replace('@', '')}"
                # Try to edit if text message, otherwise delete and send new
                try:
                    await query.edit_message_text(
                        get_message(language, 'subscription_required'),
                        reply_markup=get_subscription_keyboard(channel_url, language)
                    )
                except:
                    try:
                        await query.message.delete()
                    except:
                        pass
                    await context.bot.send_message(
                        chat_id=query.from_user.id,
                        text=get_message(language, 'subscription_required'),
                        reply_markup=get_subscription_keyboard(channel_url, language)
                    )
                return SUBSCRIPTION
        except Exception as e:
            logger.error(f"Error checking subscription: {e}")
            # Xatolik bo'lsa, obuna so'rash
            channel_url = f"https://t.me/{CHANNEL_USERNAME.replace('@', '')}"
            # Try to edit if text message, otherwise delete and send new
            try:
                await query.edit_message_text(
                    get_message(language, 'subscription_required'),
                    reply_markup=get_subscription_keyboard(channel_url, language)
                )
            except:
                try:
                    await query.message.delete()
                except:
                    pass
                await context.bot.send_message(
                    chat_id=query.from_user.id,
                    text=get_message(language, 'subscription_required'),
                    reply_markup=get_subscription_keyboard(channel_url, language)
                )
            return SUBSCRIPTION
    
    async def check_subscription(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Check if user is subscribed to the channel"""
        query = update.callback_query
        await query.answer()
        
        user_id = query.from_user.id
        language = context.user_data.get('language', 'uz')
        
        try:
            # Check if user is a member of the channel
            member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
            if member.status in ['member', 'administrator', 'creator']:
                await query.edit_message_text(get_message(language, 'subscription_confirmed'))
                
                # Initialize registration data
                context.user_data['registration'] = {
                    'telegram_id': user_id,
                    'language': language
                }
                
                # Ask for full name
                await context.bot.send_message(
                    chat_id=user_id,
                    text=get_message(language, 'ask_fullname')
                )
                return FULLNAME
            else:
                await query.answer("❌ Siz hali kanalga a'zo bo'lmadingiz!", show_alert=True)
                return SUBSCRIPTION
        except Exception as e:
            logger.error(f"Error checking subscription: {e}")
            await query.answer("❌ Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.", show_alert=True)
            return SUBSCRIPTION
    
    async def receive_fullname(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive user's full name"""
        fullname = update.message.text
        language = context.user_data.get('language', 'uz')
        
        context.user_data['registration']['fullname'] = fullname
        
        # Tahrirlash rejimida bo'lsa, tasdiqlash sahifasiga qaytish
        if context.user_data.get('editing_field') == 'fullname':
            context.user_data['editing_field'] = None
            await self.show_confirmation(update, context)
            return CONFIRM
        
        # Ask for grade
        await update.message.reply_text(
            get_message(language, 'ask_grade'),
            reply_markup=get_grade_keyboard(language)
        )
        
        return GRADE
    
    async def receive_grade(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive user's grade"""
        query = update.callback_query
        await query.answer()
        
        grade_data = query.data.replace('grade_', '')
        language = context.user_data.get('language', 'uz')
        
        # Format grade display
        if '_' in grade_data:
            grade_num, lang_code = grade_data.split('_')
            grade = f"{grade_num}-sinf ({lang_code.upper()})"
        else:
            grade = f"{grade_data}-sinf"
        
        context.user_data['registration']['grade'] = grade
        context.user_data['grade_number'] = grade_data.split('_')[0] if '_' in grade_data else grade_data
        
        # Tahrirlash rejimida bo'lsa, tasdiqlash sahifasiga qaytish
        if context.user_data.get('editing_field') == 'grade':
            context.user_data['editing_field'] = None
            await query.message.delete()
            # Send confirmation in new message
            specialty_text = ""
            if context.user_data['registration'].get('specialty_subject1'):
                specialty_text = f"\n📖 Ixtisoslik fanlar: {context.user_data['registration'].get('specialty_subject1', '—')}, {context.user_data['registration'].get('specialty_subject2', '—')}"
            
            await context.bot.send_message(
                chat_id=query.from_user.id,
                text=get_message(
                    language, 'confirm_data',
                    fullname=context.user_data['registration'].get('fullname', '—'),
                    grade=context.user_data['registration'].get('grade', '—'),
                    education_language=context.user_data['registration'].get('education_language', '—'),
                    school=context.user_data['registration'].get('school', '—'),
                    parent=context.user_data['registration'].get('parent', '—'),
                    phone=context.user_data['registration'].get('phone', '—'),
                    extra_phone=context.user_data['registration'].get('extra_phone', '—'),
                    specialty_text=specialty_text
                ),
                reply_markup=get_confirmation_keyboard(language)
            )
            return CONFIRM
        
        # Check if grade requires specialty subjects (8, 9, 10)
        grade_num = context.user_data.get('grade_number', '')
        if grade_num in ['8', '9', '10']:
            # Ask for first specialty subject
            await query.edit_message_text(
                get_message(language, 'specialty_first'),
                reply_markup=get_specialty_subjects_keyboard(language)
            )
            return SPECIALTY_FIRST
        
        # Ask for education language for other grades
        await query.edit_message_text(
            get_message(language, 'ask_education_language'),
            reply_markup=get_education_language_keyboard(language)
        )
        
        return EDU_LANGUAGE
    
    async def receive_specialty_first(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive first specialty subject for grades 8-10"""
        query = update.callback_query
        await query.answer()
        
        subject = query.data.replace('specialty_', '').replace('_', ' ').title()
        language = context.user_data.get('language', 'uz')
        
        # Save first subject and callback_data for comparison
        context.user_data['registration']['specialty_subject1'] = subject
        context.user_data['first_specialty_data'] = query.data
        
        # Tahrirlash rejimida bo'lsa
        if context.user_data.get('editing_specialty') == 1:
            context.user_data['editing_specialty'] = None
            context.user_data['editing_field'] = None
            await query.message.delete()
            # Send confirmation in new message
            specialty_text = ""
            if context.user_data['registration'].get('specialty_subject1'):
                specialty_text = f"\n📖 Ixtisoslik fanlar: {context.user_data['registration'].get('specialty_subject1', '—')}, {context.user_data['registration'].get('specialty_subject2', '—')}"
            
            await context.bot.send_message(
                chat_id=query.from_user.id,
                text=get_message(
                    language, 'confirm_data',
                    fullname=context.user_data['registration'].get('fullname', '—'),
                    grade=context.user_data['registration'].get('grade', '—'),
                    education_language=context.user_data['registration'].get('education_language', '—'),
                    school=context.user_data['registration'].get('school', '—'),
                    parent=context.user_data['registration'].get('parent', '—'),
                    phone=context.user_data['registration'].get('phone', '—'),
                    extra_phone=context.user_data['registration'].get('extra_phone', '—'),
                    specialty_text=specialty_text
                ),
                reply_markup=get_confirmation_keyboard(language)
            )
            return CONFIRM
        
        # Ask for second specialty subject (excluding the first one)
        await query.edit_message_text(
            get_message(language, 'specialty_second'),
            reply_markup=get_specialty_subjects_keyboard(language, exclude_subject=query.data)
        )
        
        return SPECIALTY_SECOND
    
    async def receive_specialty_second(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive second specialty subject for grades 8-10"""
        query = update.callback_query
        await query.answer()
        
        subject = query.data.replace('specialty_', '').replace('_', ' ').title()
        language = context.user_data.get('language', 'uz')
        
        # Check if same as first subject
        if query.data == context.user_data.get('first_specialty_data'):
            await query.edit_message_text(
                get_message(language, 'specialty_same_error'),
                reply_markup=get_specialty_subjects_keyboard(language, exclude_subject=query.data)
            )
            return SPECIALTY_SECOND
        
        # Save second subject
        context.user_data['registration']['specialty_subject2'] = subject
        
        # Tahrirlash rejimida bo'lsa
        if context.user_data.get('editing_specialty') == 2:
            context.user_data['editing_specialty'] = None
            context.user_data['editing_field'] = None
            await query.message.delete()
            # Send confirmation in new message
            specialty_text = ""
            if context.user_data['registration'].get('specialty_subject1'):
                specialty_text = f"\n📖 Ixtisoslik fanlar: {context.user_data['registration'].get('specialty_subject1', '—')}, {context.user_data['registration'].get('specialty_subject2', '—')}"
            
            await context.bot.send_message(
                chat_id=query.from_user.id,
                text=get_message(
                    language, 'confirm_data',
                    fullname=context.user_data['registration'].get('fullname', '—'),
                    grade=context.user_data['registration'].get('grade', '—'),
                    education_language=context.user_data['registration'].get('education_language', '—'),
                    school=context.user_data['registration'].get('school', '—'),
                    parent=context.user_data['registration'].get('parent', '—'),
                    phone=context.user_data['registration'].get('phone', '—'),
                    extra_phone=context.user_data['registration'].get('extra_phone', '—'),
                    specialty_text=specialty_text
                ),
                reply_markup=get_confirmation_keyboard(language)
            )
            return CONFIRM
        
        # Ask for education language
        await query.edit_message_text(
            get_message(language, 'ask_education_language'),
            reply_markup=get_education_language_keyboard(language)
        )
        
        return EDU_LANGUAGE
    
    async def receive_edu_language(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive education language"""
        query = update.callback_query
        await query.answer()
        
        edu_lang = "O'zbek" if 'uz' in query.data else "Rus"
        language = context.user_data.get('language', 'uz')
        
        context.user_data['registration']['education_language'] = edu_lang
        
        # Tahrirlash rejimida bo'lsa, tasdiqlash sahifasiga qaytish
        if context.user_data.get('editing_field') == 'language':
            context.user_data['editing_field'] = None
            await query.message.delete()
            # Send confirmation in new message
            specialty_text = ""
            if context.user_data['registration'].get('specialty_subject1'):
                specialty_text = f"\n📖 Ixtisoslik fanlar: {context.user_data['registration'].get('specialty_subject1', '—')}, {context.user_data['registration'].get('specialty_subject2', '—')}"
            
            await context.bot.send_message(
                chat_id=query.from_user.id,
                text=get_message(
                    language, 'confirm_data',
                    fullname=context.user_data['registration'].get('fullname', '—'),
                    grade=context.user_data['registration'].get('grade', '—'),
                    education_language=context.user_data['registration'].get('education_language', '—'),
                    school=context.user_data['registration'].get('school', '—'),
                    parent=context.user_data['registration'].get('parent', '—'),
                    phone=context.user_data['registration'].get('phone', '—'),
                    extra_phone=context.user_data['registration'].get('extra_phone', '—'),
                    specialty_text=specialty_text
                ),
                reply_markup=get_confirmation_keyboard(language)
            )
            return CONFIRM
        
        # Ask for school
        await query.edit_message_text(get_message(language, 'ask_school'))
        
        return SCHOOL
    
    async def receive_school(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive school name"""
        school = update.message.text
        language = context.user_data.get('language', 'uz')
        
        context.user_data['registration']['school'] = school
        
        # Check if school name contains "eljas" in any form (latin or cyrillic, case insensitive)
        school_lower = school.lower()
        is_eljas = 'eljas' in school_lower or 'элжас' in school_lower or 'елжас' in school_lower
        
        if is_eljas:
            # Show warning for Eljas School students
            await update.message.reply_text(
                get_message(language, 'eljas_warning'),
                reply_markup=get_eljas_warning_keyboard(language)
            )
            context.user_data['waiting_eljas_decision'] = True
            return CONFIRM  # Wait for button press
        
        # Tahrirlash rejimida bo'lsa, tasdiqlash sahifasiga qaytish
        if context.user_data.get('editing_field') == 'school':
            context.user_data['editing_field'] = None
            await self.show_confirmation(update, context)
            return CONFIRM
        
        # Ask for parent name
        await update.message.reply_text(get_message(language, 'ask_parent'))
        
        return PARENT
    
    async def handle_eljas_decision(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle Eljas School warning decision"""
        query = update.callback_query
        await query.answer()
        
        language = context.user_data.get('language', 'uz')
        
        if query.data == 'stop_registration':
            # Student confirmed they are from Eljas School - stop registration
            if language == 'uz':
                await query.edit_message_text(
                    "❌ Ro'yxatdan o'tish to'xtatildi.\n\n"
                    "E'tiboringiz uchun rahmat!"
                )
            else:
                await query.edit_message_text(
                    "❌ Регистрация остановлена.\n\n"
                    "Этот конкурс недоступен для учеников Eljas School.\n\n"
                    "Спасибо!"
                )
            return ConversationHandler.END
        
        elif query.data == 'continue_registration':
            # Student confirmed they are from another school - continue
            context.user_data['waiting_eljas_decision'] = False
            
            # TEKSHIRISH: Yana bir bor eljas so'zini check qilish
            school = context.user_data['registration'].get('school', '')
            school_lower = school.lower()
            is_eljas = 'eljas' in school_lower or 'элжас' in school_lower or 'елжас' in school_lower
            
            if is_eljas:
                # Hali ham eljas so'zi bor! Yana ogohlantirish
                if language == 'uz':
                    await query.edit_message_text(
                        "⚠️ DIQQAT!\n\n"
                        "Siz kiritgan maktab nomida 'eljas' so'zi mavjud:\n"
                        f"📝 {school}\n\n"
                        "Agar siz Eljas school o'quvchisi BO'LMASANGIZ, maktab nomini o'zgartiring.\n\n"
                        "Maktabingizni qaytadan kiriting:"
                    )
                else:
                    await query.edit_message_text(
                        "⚠️ ВНИМАНИЕ!\n\n"
                        "В названии школы, которое вы указали, есть слово 'eljas':\n"
                        f"📝 {school}\n\n"
                        "Если вы НЕ учитесь в Eljas school, измените название школы.\n\n"
                        "Введите вашу школу заново:"
                    )
                # Maktab nomini qayta so'rash
                return SCHOOL
            
            # Hammasi joyida - davom etish
            await query.edit_message_text(get_message(language, 'ask_parent'))
            
            return PARENT
        
        return CONFIRM
    
    async def receive_parent(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive parent's full name"""
        parent = update.message.text
        language = context.user_data.get('language', 'uz')
        
        context.user_data['registration']['parent'] = parent
        
        # Tahrirlash rejimida bo'lsa, tasdiqlash sahifasiga qaytish
        if context.user_data.get('editing_field') == 'parent':
            context.user_data['editing_field'] = None
            await self.show_confirmation(update, context)
            return CONFIRM
        
        # Ask for phone with share button
        await update.message.reply_text(
            get_message(language, 'ask_phone'),
            reply_markup=get_phone_keyboard(language)
        )
        
        return PHONE
    
    async def receive_phone(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive phone number"""
        language = context.user_data.get('language', 'uz')
        
        # Check if contact was shared
        if update.message.contact:
            phone = f"+{update.message.contact.phone_number}"
        else:
            phone = update.message.text
            if not validate_phone(phone):
                await update.message.reply_text(
                    get_message(language, 'invalid_phone'),
                    reply_markup=get_phone_keyboard(language)
                )
                return PHONE
        
        context.user_data['registration']['phone'] = phone
        
        # Tahrirlash rejimida bo'lsa, tasdiqlash sahifasiga qaytish
        if context.user_data.get('editing_field') == 'phone':
            context.user_data['editing_field'] = None
            await self.show_confirmation(update, context)
            return CONFIRM
        
        # Ask for extra phone with skip button
        await update.message.reply_text(
            get_message(language, 'ask_extra_phone'),
            reply_markup=get_skip_keyboard(language)
        )
        
        return EXTRA_PHONE
    
    async def receive_extra_phone(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive extra phone number"""
        extra_phone = update.message.text
        language = context.user_data.get('language', 'uz')
        
        # Check if user skipped
        if "O'tkazib yuborish" in extra_phone or "Пропустить" in extra_phone:
            extra_phone = "—"
        elif not validate_phone(extra_phone):
            # Invalid phone, but allow to continue
            extra_phone = "—"
        
        context.user_data['registration']['extra_phone'] = extra_phone
        
        # Tahrirlash rejimida bo'lsa yoki oddiy ro'yxatdan o'tishda, tasdiqlash sahifasiga o'tish
        if context.user_data.get('editing_field') == 'extra_phone':
            context.user_data['editing_field'] = None
        
        # Show confirmation (remove keyboard)
        await self.show_confirmation(update, context)
        
        return CONFIRM
    
    async def show_confirmation(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show registration data for confirmation"""
        language = context.user_data.get('language', 'uz')
        reg_data = context.user_data['registration']
        
        # Prepare specialty text
        specialty_text = ""
        if reg_data.get('specialty_subject1'):
            specialty_text = f"\n📖 Ixtisoslik fanlar: {reg_data.get('specialty_subject1', '—')}, {reg_data.get('specialty_subject2', '—')}"
        
        message = get_message(
            language, 'confirm_data',
            fullname=reg_data.get('fullname', '—'),
            grade=reg_data.get('grade', '—'),
            education_language=reg_data.get('education_language', '—'),
            school=reg_data.get('school', '—'),
            parent=reg_data.get('parent', '—'),
            phone=reg_data.get('phone', '—'),
            extra_phone=reg_data.get('extra_phone', '—'),
            specialty_text=specialty_text
        )
        
        # Remove any reply keyboard
        if update.callback_query:
            await update.callback_query.edit_message_text(
                message,
                reply_markup=get_confirmation_keyboard(language)
            )
        else:
            await update.message.reply_text(
                message,
                reply_markup=get_confirmation_keyboard(language)
            )
        
        return CONFIRM
    
    async def confirm_registration(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Confirm and save registration"""
        query = update.callback_query
        await query.answer()
        
        language = context.user_data.get('language', 'uz')
        reg_data = context.user_data.get('registration', {})
        
        # Debug logging
        logger.info(f"Registration data before saving: {reg_data}")
        
        # Ensure all required fields are present
        if not reg_data.get('fullname'):
            await query.edit_message_text("❌ Xatolik: Ma'lumotlar to'liq emas. Qaytadan urinib ko'ring.")
            return ConversationHandler.END
        
        # Set created_at in UTC (database stores UTC, we convert on display)
        reg_data['created_at'] = datetime.now().isoformat()
        
        # Save to database
        try:
            result = db.create_registration(reg_data)
            logger.info(f"Database save result: {result}")
            
            if result and len(result) > 0:
                # Update user as registered
                db.update_user(query.from_user.id, {'is_registered': True})
                
                # Send success message WITHOUT new registration button
                success_message = get_message(language, 'registration_success')
                await query.edit_message_text(success_message)
                
                # Notify admin
                admin_message = format_admin_notification(result[0]['id'], reg_data)
                # Barcha admin'larga yuborish
                for admin_id in ADMIN_IDS:
                    if admin_id > 0:  # 0 bo'lmagan ID lar
                        try:
                            await context.bot.send_message(chat_id=admin_id, text=admin_message)
                            logger.info(f"Admin notification sent to {admin_id}")
                        except Exception as e:
                            logger.error(f"Error sending admin notification to {admin_id}: {e}")
            else:
                logger.error("Database returned empty result")
                await query.edit_message_text("❌ Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")
        except Exception as e:
            logger.error(f"Error in confirm_registration: {e}")
            await query.edit_message_text("❌ Xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")
        
        return ConversationHandler.END
    
    async def edit_data(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Show edit menu"""
        query = update.callback_query
        await query.answer()
        
        language = context.user_data.get('language', 'uz')
        
        # Check if user has specialty subjects (8-9-10 grade)
        grade = context.user_data.get('registration', {}).get('grade', '')
        has_specialty = any(g in grade for g in ['8-sinf', '9-sinf', '10-sinf'])
        
        await query.edit_message_text(
            get_message(language, 'edit_field'),
            reply_markup=get_edit_keyboard(language, has_specialty=has_specialty)
        )
        
        return CONFIRM
    
    async def edit_field(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle field editing"""
        query = update.callback_query
        await query.answer()
        
        field = query.data.replace('edit_', '')
        language = context.user_data.get('language', 'uz')
        
        context.user_data['editing_field'] = field
        
        # Map field to state and handle each separately
        if field == 'fullname':
            await query.edit_message_text(get_message(language, 'ask_fullname'))
            return FULLNAME
        elif field == 'grade':
            await query.edit_message_text(
                get_message(language, 'ask_grade'),
                reply_markup=get_grade_keyboard(language)
            )
            return GRADE
        elif field == 'language':
            await query.edit_message_text(
                get_message(language, 'ask_education_language'),
                reply_markup=get_education_language_keyboard(language)
            )
            return EDU_LANGUAGE
        elif field == 'school':
            await query.edit_message_text(get_message(language, 'ask_school'))
            # Faqat maktab o'zgartirilsa, to'g'ridan-to'g'ri SCHOOL holatiga qaytsin
            return SCHOOL
        elif field == 'parent':
            await query.edit_message_text(get_message(language, 'ask_parent'))
            return PARENT
        elif field == 'phone':
            # Send new message for phone with keyboard
            await context.bot.send_message(
                chat_id=query.from_user.id,
                text=get_message(language, 'ask_phone'),
                reply_markup=get_phone_keyboard(language)
            )
            await query.message.delete()
            return PHONE
        elif field == 'extra_phone':
            # Send new message for extra phone with skip button
            await context.bot.send_message(
                chat_id=query.from_user.id,
                text=get_message(language, 'ask_extra_phone'),
                reply_markup=get_skip_keyboard(language)
            )
            await query.message.delete()
            return EXTRA_PHONE
        elif field == 'specialty1':
            # Edit first specialty subject
            await query.edit_message_text(
                get_message(language, 'specialty_first'),
                reply_markup=get_specialty_subjects_keyboard(language)
            )
            context.user_data['editing_specialty'] = 1
            return SPECIALTY_FIRST
        elif field == 'specialty2':
            # Edit second specialty subject (exclude first one)
            first_subject_data = context.user_data.get('first_specialty_data')
            await query.edit_message_text(
                get_message(language, 'specialty_second'),
                reply_markup=get_specialty_subjects_keyboard(language, exclude_subject=first_subject_data)
            )
            context.user_data['editing_specialty'] = 2
            return SPECIALTY_SECOND
        
        return CONFIRM
    
    async def admin_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /admin command"""
        user_id = update.effective_user.id
        
        if user_id not in ADMIN_IDS:
            await update.message.reply_text("❌ Sizda admin huquqlari yo'q.")
            return
        
        await update.message.reply_text(
            get_message('uz', 'admin_panel'),
            reply_markup=get_admin_keyboard()
        )
    
    async def open_admin_panel(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Open admin panel from inline button"""
        query = update.callback_query
        await query.answer()
        
        user_id = query.from_user.id
        
        if user_id not in ADMIN_IDS:
            await query.answer("❌ Sizda admin huquqlari yo'q.", show_alert=True)
            return
        
        await query.edit_message_text(
            get_message('uz', 'admin_panel'),
            reply_markup=get_admin_keyboard()
        )
    
    async def new_registration_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle new registration request after successful registration"""
        query = update.callback_query
        await query.answer()
        
        # Admin uchun yangi ro'yxatdan o'tishni boshlash
        await query.edit_message_text(
            "🎓 Yangi o'quvchini ro'yxatdan o'tkazish uchun tilni tanlang:",
            reply_markup=get_language_keyboard()
        )

    
    async def admin_menu(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle admin menu actions"""
        query = update.callback_query
        await query.answer()
        
        action = query.data
        
        if action == 'admin_stats':
            stats = db.get_statistics()
            message = format_statistics(stats)
            await query.edit_message_text(message, reply_markup=get_admin_keyboard())
        
        elif action == 'admin_export_all':
            registrations = db.get_all_registrations()
            if registrations and len(registrations) > 0:
                try:
                    file_path = export_to_excel(registrations, 'Barcha_royxat')
                    # Barcha admin'larga yuborish
                    for admin_id in ADMIN_IDS:
                        if admin_id > 0:  # 0 bo'lmagan ID lar
                            try:
                                with open(file_path, 'rb') as file:
                                    await context.bot.send_document(
                                        chat_id=admin_id,
                                        document=file,
                                        filename=f"Barcha_royxat_{datetime.now().strftime('%Y-%m-%d')}.xlsx",
                                        caption=f"📊 Jami: {len(registrations)} ta ro'yxatdan o'tgan"
                                    )
                            except Exception as e:
                                logger.error(f"Error sending to admin {admin_id}: {e}")
                    
                    os.remove(file_path)
                    # Muvaffaqiyatli yuborildi deb javob berish (alert emas)
                    await query.answer("✅ Excel file yuborildi!", show_alert=False)
                except Exception as e:
                    logger.error(f"Error sending Excel: {e}")
                    await query.answer(f"❌ Xatolik: {str(e)}", show_alert=True)
            else:
                await query.answer("❌ Hali hech kim ro'yxatdan o'tmagan!", show_alert=True)
        
        elif action.startswith('admin_grade_'):
            grade = action.replace('admin_grade_', '')
            # Format grade
            if '_' in grade:
                grade_num, lang_code = grade.split('_')
                grade_name = f"{grade_num}-sinf ({lang_code.upper()})"
            else:
                grade_name = f"{grade}-sinf"
            
            registrations = db.get_registrations_by_grade(grade_name)
            if registrations and len(registrations) > 0:
                try:
                    file_path = export_to_excel(registrations, grade_name)
                    # Barcha admin'larga yuborish
                    for admin_id in ADMIN_IDS:
                        if admin_id > 0:  # 0 bo'lmagan ID lar
                            try:
                                with open(file_path, 'rb') as file:
                                    await context.bot.send_document(
                                        chat_id=admin_id,
                                        document=file,
                                        filename=f"{grade_name}_{datetime.now().strftime('%Y-%m-%d')}.xlsx",
                                        caption=f"📚 {grade_name}: {len(registrations)} ta o'quvchi"
                                    )
                            except Exception as e:
                                logger.error(f"Error sending to admin {admin_id}: {e}")
                    
                    os.remove(file_path)
                    # Muvaffaqiyatli yuborildi deb javob berish (alert emas)
                    await query.answer("✅ Excel file yuborildi!", show_alert=False)
                except Exception as e:
                    logger.error(f"Error sending Excel: {e}")
                    await query.answer(f"❌ Xatolik: {str(e)}", show_alert=True)
            else:
                await query.answer(f"❌ {grade_name} uchun hali ro'yxat yo'q!", show_alert=True)
        
        elif action == 'admin_broadcast':
            await query.edit_message_text(get_message('uz', 'broadcast_title'))
            return BROADCAST_TITLE
        
        elif action == 'admin_poll':
            await query.edit_message_text(
                "📊 So'rovnoma yuborish\n\n"
                "Iltimos, so'rovnoma savolini kiriting:\n\n"
                "Masalan:\n"
                "Ertaga 27-dekabr Eljas school da 101 ta grant tanlovi soat 8:30 da! Tayyormisiz?"
            )
            return POLL_QUESTION
        
        elif action == 'admin_upload_results':
            await self.admin_upload_results(update, context)
            return ConversationHandler.END
        
        elif action == 'admin_grade_stats':
            await self.admin_grade_statistics(update, context)
            return ConversationHandler.END
        
        elif action == 'admin_grant_stats':
            await self.admin_grant_statistics(update, context)
            return ConversationHandler.END
        
        elif action == 'admin_check_code':
            await query.edit_message_text(
                "🔍 <b>KOD BILAN TEKSHIRISH</b>\n\n"
                "Maxsus kodni kiriting:\n\n"
                "Masalan: 7305, 3690, 3761",
                parse_mode='HTML'
            )
            return ADMIN_CHECK_CODE
        
        elif action.startswith('grant_export_'):
            await self.admin_export_grant_feedback(update, context)
            return ConversationHandler.END
        
        return ConversationHandler.END
    
    async def receive_broadcast_title(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive broadcast message title"""
        context.user_data['broadcast_title'] = update.message.text
        await update.message.reply_text(get_message('uz', 'broadcast_content'))
        return BROADCAST_CONTENT
    
    async def receive_broadcast_content(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive and send broadcast message"""
        content = update.message.text
        title = context.user_data.get('broadcast_title', '')
        
        message = f"📢 {title}\n\n{content}"
        
        # Get all registered users
        users = db.get_all_users()
        
        # Show initial info
        await update.message.reply_text(
            f"📊 Jami ro'yxatdan o'tgan foydalanuvchilar: {len(users)}\n\n"
            f"📤 Xabar yuborilmoqda...\n\n"
            f"📝 Xabar:\n{message}"
        )
        
        success_count = 0
        failed_count = 0
        blocked_count = 0
        
        # Send to all users with rate limiting
        for i, user_id in enumerate(users):
            try:
                await context.bot.send_message(chat_id=user_id, text=message)
                success_count += 1
                
                # Rate limiting: 25 messages per second, then 1 second pause
                if (i + 1) % 25 == 0:
                    await asyncio.sleep(1)
                    
            except Exception as e:
                error_msg = str(e).lower()
                if 'blocked' in error_msg or 'blocked by the user' in error_msg:
                    blocked_count += 1
                    logger.warning(f"User {user_id} has blocked the bot")
                else:
                    failed_count += 1
                    logger.error(f"Error sending message to {user_id}: {e}")
        
        # Show final statistics
        await update.message.reply_text(
            f"✅ Xabar yuborish yakunlandi!\n\n"
            f"📊 Natijalar:\n"
            f"✅ Muvaffaqiyatli: {success_count}\n"
            f"🚫 Bot bloklangan: {blocked_count}\n"
            f"❌ Xatolik: {failed_count}\n"
            f"📝 Jami: {len(users)}\n\n"
            f"💡 {success_count}/{len(users)} foydalanuvchiga yetkazildi!"
        )
        
        return ConversationHandler.END
    
    async def receive_poll_question(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive poll question"""
        question = update.message.text
        context.user_data['poll_question'] = question
        
        await update.message.reply_text(
            f"📝 Savol qabul qilindi:\n\n"
            f"{question}\n\n"
            f"Endi javob variantlarini kiriting (har bir qatorda bitta variant):\n\n"
            f"Masalan:\n"
            f"Ha tayyorman, albatta boraman. Grantlardan biri meniki\n"
            f"Ha sabrsizlik bilan kutmoqdaman, o'zim bilan rucha olib borishni ham eshitdim.\n"
            f"Ro'yhatdan o'tdim, lekin borolmasam kerak\n\n"
            f"💡 Kamida 2 ta variant kiriting!"
        )
        
        return POLL_OPTIONS
    
    async def receive_poll_options(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive poll options and send poll to all users"""
        options_text = update.message.text
        question = context.user_data.get('poll_question', '')
        
        # Split options by newline
        options = [opt.strip() for opt in options_text.split('\n') if opt.strip()]
        
        # Validation
        if len(options) < 2:
            await update.message.reply_text(
                "❌ Kamida 2 ta variant kerak!\n\n"
                "Iltimos, javob variantlarini qaytadan kiriting (har bir qatorda bitta):"
            )
            return POLL_OPTIONS
        
        if len(options) > 10:
            await update.message.reply_text(
                "❌ Maksimal 10 ta variant bo'lishi mumkin!\n\n"
                "Iltimos, javob variantlarini qaytadan kiriting (har bir qatorda bitta):"
            )
            return POLL_OPTIONS
        
        # Get all registered users
        users = db.get_all_users()
        
        # Show initial info
        await update.message.reply_text(
            f"📊 Jami ro'yxatdan o'tgan foydalanuvchilar: {len(users)}\n\n"
            f"📤 So'rovnoma yuborilmoqda...\n\n"
            f"❓ Savol: {question}\n\n"
            f"📝 Variantlar:\n" + "\n".join([f"{i+1}. {opt}" for i, opt in enumerate(options)])
        )
        
        success_count = 0
        failed_count = 0
        blocked_count = 0
        
        # Send poll to all users with rate limiting
        for i, user_id in enumerate(users):
            try:
                await context.bot.send_poll(
                    chat_id=user_id,
                    question=question,
                    options=options,
                    is_anonymous=False,  # Non-anonymous to track who voted
                    allows_multiple_answers=False
                )
                success_count += 1
                
                # Rate limiting: 25 messages per second, then 1 second pause
                if (i + 1) % 25 == 0:
                    await asyncio.sleep(1)
                    
            except Exception as e:
                error_msg = str(e).lower()
                if 'blocked' in error_msg or 'blocked by the user' in error_msg:
                    blocked_count += 1
                    logger.warning(f"User {user_id} has blocked the bot")
                else:
                    failed_count += 1
                    logger.error(f"Error sending poll to {user_id}: {e}")
        
        # Show final statistics
        await update.message.reply_text(
            f"✅ So'rovnoma yuborish yakunlandi!\n\n"
            f"📊 Natijalar:\n"
            f"✅ Muvaffaqiyatli: {success_count}\n"
            f"🚫 Bot bloklangan: {blocked_count}\n"
            f"❌ Xatolik: {failed_count}\n"
            f"📝 Jami: {len(users)}\n\n"
            f"💡 {success_count}/{len(users)} foydalanuvchiga yetkazildi!\n\n"
            f"ℹ️ Natijalarni Telegram'da so'rovnomani bosib ko'rishingiz mumkin."
        )
        
        return ConversationHandler.END
    
    async def admin_receive_code(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Admin: Receive and check result code (unlimited)"""
        global RESULTS_DATA
        
        code = update.message.text.strip()
        
        # Check if results are loaded
        if not RESULTS_DATA:
            await update.message.reply_text(
                "❌ Natijalar hali yuklanmagan!\n\n"
                "Iltimos, keyinroq qayta urinib ko'ring.",
                reply_markup=get_admin_keyboard()
            )
            return ConversationHandler.END
        
        # Find result by code
        if code not in RESULTS_DATA:
            await update.message.reply_text(
                f"❌ Maxsus kod '{code}' topilmadi.\n\n"
                "Iltimos, to'g'ri kodni kiriting yoki boshqa kod kiriting:",
                reply_markup=get_admin_keyboard()
            )
            return ADMIN_CHECK_CODE
        
        # Get result
        result_data = RESULTS_DATA[code]
        message = format_result_message(result_data, code)
        
        # Send result message
        await update.message.reply_text(message, parse_mode='HTML')
        
        # Send admin keyboard to continue
        await update.message.reply_text(
            "✅ <b>Natija ko'rsatildi</b>\n\n"
            "Yana kod kiritish uchun 🔍 tugmasini bosing yoki boshqa amal tanlang:",
            parse_mode='HTML',
            reply_markup=get_admin_keyboard()
        )
        
        return ConversationHandler.END
    
    async def check_result_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /natija command - check olimpiada results"""
        user_id = update.effective_user.id
        
        # Check user's check count
        check_count = db.get_user_check_count(user_id)
        
        if check_count >= 3:
            await update.message.reply_text(
                "❌ LIMITGA YETDINGIZ!\n\n"
                "🔒 <b>Ma'lumotlar xavfsizligi sababli, siz faqat o'zingizning natijangizni ko'rishingiz mumkin.</b>\n\n"
                f"Siz allaqachon {check_count} marta tekshirdingiz.\n\n"
                "📞 Qo'shimcha ma'lumot uchun:\n"
                "Eljas School bilan bog'laning.",
                parse_mode='HTML'
            )
            return ConversationHandler.END
        
        remaining = 3 - check_count
        
        await update.message.reply_text(
            f"🏆 OLIMPIADA NATIJALARI\n\n"
            f"Olimpiada natijalaringizni bilish uchun maxsus kodingizni kiriting.\n\n"
            f"Maxsus kod 4 raqamdan iborat (masalan: 1234)\n\n"
            f"⚠️ Sizda {remaining} ta tekshirish imkoniyati qoldi!\n\n"
            f"👉 Maxsus kodingizni kiriting:"
        )
        
        return CHECK_RESULT_CODE
    
    async def check_result_button(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle 'Check Results' button press"""
        query = update.callback_query
        await query.answer()
        
        user_id = query.from_user.id
        
        # Check user's check count
        check_count = db.get_user_check_count(user_id)
        
        if check_count >= 3:
            await query.edit_message_text(
                "❌ LIMITGA YETDINGIZ!\n\n"
                "🔒 Ma'lumotlar xavfsizligi sababli, siz faqat o'zingizning natijangizni ko'rishingiz mumkin.\n\n"
                f"Siz allaqachon {check_count} marta tekshirdingiz.\n\n"
                "📞 Qo'shimcha ma'lumot uchun:\n"
                "Eljas School bilan bog'laning."
            )
            return ConversationHandler.END
        
        remaining = 3 - check_count
        
        await query.edit_message_text(
            f"🏆 OLIMPIADA NATIJALARI\n\n"
            f"Olimpiada natijalaringizni bilish uchun maxsus kodingizni kiriting.\n\n"
            f"Maxsus kod 4 raqamdan iborat (masalan: 1234)\n\n"
            f"⚠️ Sizda {remaining} ta tekshirish imkoniyati qoldi!\n\n"
            f"👉 Maxsus kodingizni kiriting:"
        )
        
        return CHECK_RESULT_CODE
    
    async def receive_result_code(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Receive and check result code"""
        global RESULTS_DATA
        
        user_id = update.effective_user.id
        code = update.message.text.strip()
        
        # Check user's limit again (in case they tried multiple times)
        check_count = db.get_user_check_count(user_id)
        
        if check_count >= 3:
            await update.message.reply_text(
                "❌ LIMITGA YETDINGIZ!\n\n"
                "🔒 <b>Ma'lumotlar xavfsizligi sababli, siz faqat o'zingizning natijangizni ko'rishingiz mumkin.</b>\n\n"
                f"Siz allaqachon {check_count} marta tekshirdingiz.\n\n"
                "📞 Qo'shimcha ma'lumot uchun:\n"
                "Eljas School bilan bog'laning.",
                parse_mode='HTML'
            )
            return ConversationHandler.END
        
        # Increment check count FIRST (before checking if code exists)
        new_count = db.increment_check_count(user_id)
        remaining = 3 - new_count
        
        # Check if results are loaded
        if not RESULTS_DATA:
            await update.message.reply_text(
                "❌ Natijalar hali yuklanmagan!\n\n"
                "Iltimos, keyinroq qayta urinib ko'ring.\n\n"
                f"⚠️ Sizda yana {remaining} ta tekshirish imkoniyati qoldi!"
            )
            return ConversationHandler.END
        
        # Find result by code
        if code not in RESULTS_DATA:
            if remaining > 0:
                await update.message.reply_text(
                    f"❌ Maxsus kod '{code}' topilmadi.\n\n"
                    f"Iltimos, to'g'ri kodni kiriting."
                )
                return CHECK_RESULT_CODE
            else:
                await update.message.reply_text(
                    f"❌ Maxsus kod '{code}' topilmadi."
                )
                return ConversationHandler.END
        
        # Get result
        result_data = RESULTS_DATA[code]
        message = format_result_message(result_data, code)
        
        # Save result data to context for feedback
        context.user_data['last_result'] = {
            'kod': code,
            'sinf': result_data['sinf'],
            'grant_percent': result_data.get('grant_foiz', 0)
        }
        
        # Send result message
        await update.message.reply_text(message, parse_mode='HTML')
        
        # Check if user has grant
        grant_foiz = result_data.get('grant_foiz', 0)
        
        # Parse grant percentage
        grant_percent = 0
        if grant_foiz is not None and grant_foiz != '' and str(grant_foiz).strip() != '':
            try:
                if isinstance(grant_foiz, str):
                    grant_percent = float(grant_foiz.replace('%', '').strip())
                elif isinstance(grant_foiz, (int, float)):
                    if grant_foiz <= 1:
                        grant_percent = grant_foiz * 100
                    else:
                        grant_percent = grant_foiz
            except:
                grant_percent = 0
        
        # If grant > 0, ask feedback question
        if grant_percent > 0:
            from telegram import InlineKeyboardButton, InlineKeyboardMarkup
            keyboard = [
                [InlineKeyboardButton("✅ Ha", callback_data='grant_yes'),
                 InlineKeyboardButton("❌ Yo'q", callback_data='grant_no')]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                "━━━━━━━━━━━━━━\n<b>❓ Grant imtiyozidan foydalanasizmi?</b>",
                parse_mode='HTML',
                reply_markup=reply_markup
            )
        else:
            # Grant = 0%, show encouraging message
            await update.message.reply_text(
                "━━━━━━━━━━━━━━"
                "😔 <b>Afsuski, siz grantni qo'lga kiritolmadingiz.</b>\n\n"
                "Lekin sizning o'qish imkoniyatingiz bor! 💪\n\n"
                "📞 Biz bilan bog'laning: <b>732002010</b>",
                parse_mode='HTML'
            )
        
        # Return appropriate state
        if remaining > 0:
            return CHECK_RESULT_CODE
        else:
            return ConversationHandler.END
    
    async def admin_upload_results(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Admin: Upload Excel file with results"""
        query = update.callback_query
        await query.answer()
        
        await query.edit_message_text(
            "📤 Excel faylni yuklash\n\n"
            "Iltimos, natijalar bilan Excel faylni yuboring.\n\n"
            "Fayl formati: .xlsx\n"
            "Columns: №, F.I.O, Sinf, Mat(to'g'ri), Mat(ball), Ing(to'g'ri), Ing(ball), Umumiy ball, Grant %, Maktab, Maxsus kod"
        )
        
        return ConversationHandler.END
    
    async def admin_grade_statistics(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Admin: Show grade statistics"""
        query = update.callback_query
        await query.answer()
        
        global RESULTS_DATA
        
        if not RESULTS_DATA:
            await query.answer("❌ Natijalar yuklanmagan!", show_alert=True)
            return ConversationHandler.END
        
        # Get available grades
        grades = set()
        for data in RESULTS_DATA.values():
            if data['sinf']:
                grades.add(data['sinf'])
        
        if not grades:
            await query.answer("❌ Ma'lumot topilmadi!", show_alert=True)
            return ConversationHandler.END
        
        # Create keyboard with grades
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup
        
        keyboard = []
        for grade in sorted(grades):
            keyboard.append([InlineKeyboardButton(grade, callback_data=f'stats_{grade}')])
        
        keyboard.append([InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')])
        
        await query.edit_message_text(
            "📈 Sinf statistikasi\n\n"
            "Qaysi sinf statistikasini ko'rmoqchisiz?",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        
        return ConversationHandler.END
    
    async def grant_feedback_yes(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle 'Yes' response to grant question"""
        query = update.callback_query
        await query.answer()
        
        # Get saved result data
        last_result = context.user_data.get('last_result', {})
        
        # Save feedback to database
        feedback_data = {
            'telegram_id': query.from_user.id,
            'maxsus_kod': last_result.get('kod'),
            'sinf': last_result.get('sinf'),
            'grant_percent': int(last_result.get('grant_percent', 0) * 100) if last_result.get('grant_percent', 0) <= 1 else int(last_result.get('grant_percent', 0)),
            'will_use_grant': True,
            'reason': None,
            'custom_reason': None
        }
        
        db.save_grant_feedback(feedback_data)
        
        await query.edit_message_text(
            "<b>✅ Rahmat!</b>\n\n"
            "Biz siz bilan tez orada bog'lanamiz.\n\n"
            "📞 Eljas School",
            parse_mode='HTML'
        )
        
        return CHECK_RESULT_CODE
    
    async def grant_feedback_no(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle 'No' response - ask for reason"""
        query = update.callback_query
        await query.answer()
        
        # Create keyboard with reasons
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup
        
        keyboard = [
            [InlineKeyboardButton("1️⃣ Imtiyoz foizi kam", callback_data='reason_low_grant')],
            [InlineKeyboardButton("2️⃣ Boshqa sabab", callback_data='reason_other')]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "<b>❓ Nima uchun grant imtiyozidan foydalanmaysiz?</b>",
            parse_mode='HTML',
            reply_markup=reply_markup
        )
        
        return GRANT_REASON
    
    async def grant_reason_selected(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle reason selection"""
        query = update.callback_query
        await query.answer()
        
        reason_map = {
            'reason_low_grant': 'Grant imtiyoz foizi kam',
            'reason_other': 'Boshqa sabab'
        }
        
        reason = reason_map.get(query.data, 'Unknown')
        
        # Save to context
        context.user_data['feedback_reason'] = reason
        
        # If "other", ask for custom reason
        if query.data == 'reason_other':
            await query.edit_message_text(
                "<b>✍️ Iltimos, sabab yozib qoldiring:</b>",
                parse_mode='HTML'
            )
            return GRANT_CUSTOM_REASON
        
        # Save feedback to database
        last_result = context.user_data.get('last_result', {})
        feedback_data = {
            'telegram_id': query.from_user.id,
            'maxsus_kod': last_result.get('kod'),
            'sinf': last_result.get('sinf'),
            'grant_percent': int(last_result.get('grant_percent', 0) * 100) if last_result.get('grant_percent', 0) <= 1 else int(last_result.get('grant_percent', 0)),
            'will_use_grant': False,
            'reason': reason,
            'custom_reason': None
        }
        
        db.save_grant_feedback(feedback_data)
        
        await query.edit_message_text(
            "<b>✅ Rahmat fikr-mulohazangiz uchun!</b>\n\n"
            "📞 Eljas School",
            parse_mode='HTML'
        )
        
        return CHECK_RESULT_CODE
    
    async def grant_custom_reason(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle custom reason text"""
        custom_reason = update.message.text
        
        # Save feedback to database
        last_result = context.user_data.get('last_result', {})
        feedback_reason = context.user_data.get('feedback_reason', 'Boshqa sabab')
        
        feedback_data = {
            'telegram_id': update.effective_user.id,
            'maxsus_kod': last_result.get('kod'),
            'sinf': last_result.get('sinf'),
            'grant_percent': int(last_result.get('grant_percent', 0) * 100) if last_result.get('grant_percent', 0) <= 1 else int(last_result.get('grant_percent', 0)),
            'will_use_grant': False,
            'reason': feedback_reason,
            'custom_reason': custom_reason
        }
        
        db.save_grant_feedback(feedback_data)
        
        await update.message.reply_text(
            "<b>✅ Rahmat fikr-mulohazangiz uchun!</b>\n\n"
            "📞 Eljas School",
            parse_mode='HTML'
        )
        
        return CHECK_RESULT_CODE
    
    async def handle_admin_callbacks(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle all admin callback queries outside conversation"""
        query = update.callback_query
        action = query.data
        
        # Handle grant export callbacks
        if action.startswith('grant_export_'):
            await self.admin_export_grant_feedback(update, context)
        
        # Handle admin grant statistics
        elif action == 'admin_grant_stats':
            await self.admin_grant_statistics(update, context)
        
        # Handle admin results statistics
        elif action == 'admin_results_stats':
            await self.admin_results_statistics(update, context)
        
        # Handle export results view
        elif action == 'export_results_view':
            await self.admin_export_results_view(update, context)
        
        # Handle admin menu
        elif action == 'admin_menu':
            await query.answer()
            await query.edit_message_text(
                "👨‍💼 Admin Panel",
                reply_markup=get_admin_keyboard()
            )
    
    async def admin_grant_statistics(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Admin: Show grant feedback statistics with grade selection"""
        query = update.callback_query
        await query.answer()
        
        # Get available grades from feedback
        all_feedback = db.get_grant_feedback_by_grade()
        
        if not all_feedback:
            await query.edit_message_text(
                "❌ Hali hech qanday fikr-mulohaza yo'q!",
                reply_markup=get_admin_keyboard()
            )
            return
        
        # Get unique grades
        grades = sorted(set(f['sinf'] for f in all_feedback if f['sinf']))
        
        # Create keyboard with grades
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup
        
        keyboard = []
        # Add "Barchasi" button
        keyboard.append([InlineKeyboardButton("📊 Barchasi", callback_data='grant_export_all')])
        
        # Add grade buttons
        for grade in grades:
            feedback_count = len([f for f in all_feedback if f['sinf'] == grade])
            keyboard.append([InlineKeyboardButton(
                f"{grade} ({feedback_count} ta)", 
                callback_data=f'grant_export_{grade}'
            )])
        
        keyboard.append([InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')])
        
        await query.edit_message_text(
            "<b>📋 GRANT STATISTIKASI</b>\n\n"
            "Qaysi sinf bo'yicha ma'lumot olmoqchisiz?\n\n"
            "Excel faylni yuklash uchun sinfni tanlang:",
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    
    async def admin_results_statistics(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Admin: Show results viewing statistics"""
        query = update.callback_query
        await query.answer()
        
        logger.info("Admin results statistics requested")
        
        # Get statistics
        view_stats = db.get_results_view_statistics()
        feedback_stats = db.get_grant_feedback_summary()
        
        logger.info(f"View stats: {view_stats}")
        logger.info(f"Feedback stats: {feedback_stats}")
        
        total_users = view_stats.get('total_users_checked', 0)
        total_checks = view_stats.get('total_checks', 0)
        limit_reached = view_stats.get('users_reached_limit', 0)
        
        feedback_total = feedback_stats.get('total_feedback', 0)
        will_use = feedback_stats.get('will_use', 0)
        wont_use = feedback_stats.get('wont_use', 0)
        
        # Calculate percentages
        will_use_percent = (will_use / feedback_total * 100) if feedback_total > 0 else 0
        wont_use_percent = (wont_use / feedback_total * 100) if feedback_total > 0 else 0
        
        message = (
            "<b>📈 NATIJALAR STATISTIKASI</b>\n\n"
            "━━━━━━━━━━━━━━\n"
            "<b>👥 NATIJANI KO'RGANLAR:</b>\n\n"
            f"• Jami foydalanuvchilar: <b>{total_users}</b> ta\n"
            f"• Jami tekshirishlar: <b>{total_checks}</b> marta\n"
            f"• Limitga yetganlar: <b>{limit_reached}</b> ta\n"
            f"• O'rtacha tekshirish: <b>{total_checks / total_users if total_users > 0 else 0:.1f}</b> marta\n\n"
            "━━━━━━━━━━━━━━\n"
            "<b>💬 GRANT IMTIYOZI JAVOBI:</b>\n\n"
            f"• Jami javob berganlar: <b>{feedback_total}</b> ta\n"
            f"• ✅ Foydalanadi: <b>{will_use}</b> ta ({will_use_percent:.1f}%)\n"
            f"• ❌ Foydalanmaydi: <b>{wont_use}</b> ta ({wont_use_percent:.1f}%)\n\n"
            "━━━━━━━━━━━━━━\n"
            "📊 <b>Konversiya:</b> "
        )
        
        # Calculate conversion rate
        if total_users > 0:
            conversion = (feedback_total / total_users * 100)
            message += f"<b>{conversion:.1f}%</b>\n"
            message += f"({feedback_total} ta foydalanuvchi {total_users} tadan javob berdi)"
        else:
            message += "<b>0%</b>"
        
        # Add back button
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup
        keyboard = [
            [InlineKeyboardButton("📥 Excel yuklash", callback_data='export_results_view')],
            [InlineKeyboardButton("🔙 Orqaga", callback_data='admin_menu')]
        ]
        
        await query.edit_message_text(
            message,
            parse_mode='HTML',
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    
    async def admin_export_results_view(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Admin: Export results view data to Excel"""
        query = update.callback_query
        await query.answer()
        
        from bot.results_view_export import export_results_view_to_excel
        import os
        
        # Get users who viewed results
        users_data = db.get_users_who_viewed_results()
        
        if not users_data or len(users_data) == 0:
            await query.answer("❌ Hali hech kim natijani ko'rmagan!", show_alert=True)
            return
        
        try:
            # Export to Excel
            file_path = export_results_view_to_excel(users_data)
            
            if not file_path:
                await query.answer("❌ Excel yaratishda xatolik!", show_alert=True)
                return
            
            # Send to all admins
            for admin_id in ADMIN_IDS:
                if admin_id > 0:
                    try:
                        with open(file_path, 'rb') as file:
                            await context.bot.send_document(
                                chat_id=admin_id,
                                document=file,
                                filename=os.path.basename(file_path),
                                caption=f"📊 Natijani ko'rganlar ro'yxati\n\n"
                                       f"Jami: {len(users_data)} ta foydalanuvchi"
                            )
                    except Exception as e:
                        logger.error(f"Error sending to admin {admin_id}: {e}")
            
            # Delete file after sending
            try:
                os.remove(file_path)
            except:
                pass
            
            await query.answer("✅ Excel file yuborildi!", show_alert=False)
            
        except Exception as e:
            logger.error(f"Error exporting results view: {e}")
            await query.answer(f"❌ Xatolik: {str(e)}", show_alert=True)
    
    async def admin_export_grant_feedback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Admin: Export grant feedback to Excel"""
        query = update.callback_query
        await query.answer()
        
        from bot.grant_export import export_grant_feedback_to_excel
        import os
        
        # Parse grade from callback
        action = query.data
        
        if action == 'grant_export_all':
            grade_name = "Barcha"
            feedback_data = db.get_grant_feedback_by_grade()
        else:
            grade_name = action.replace('grant_export_', '')
            feedback_data = db.get_grant_feedback_by_grade(grade_name)
        
        if not feedback_data or len(feedback_data) == 0:
            await query.answer(f"❌ {grade_name} uchun ma'lumot yo'q!", show_alert=True)
            return
        
        try:
            # Export to Excel
            file_path = export_grant_feedback_to_excel(feedback_data, grade_name)
            
            if not file_path:
                await query.answer("❌ Excel yaratishda xatolik!", show_alert=True)
                return
            
            # Send to all admins
            for admin_id in ADMIN_IDS:
                if admin_id > 0:
                    try:
                        with open(file_path, 'rb') as file:
                            await context.bot.send_document(
                                chat_id=admin_id,
                                document=file,
                                filename=os.path.basename(file_path),
                                caption=f"📋 Grant Feedback - {grade_name}\n📊 Jami: {len(feedback_data)} ta"
                            )
                    except Exception as e:
                        logger.error(f"Error sending to admin {admin_id}: {e}")
            
            # Remove file
            os.remove(file_path)
            
            await query.answer("✅ Excel file yuborildi!", show_alert=False)
            
        except Exception as e:
            logger.error(f"Error exporting grant feedback: {e}")
            await query.answer(f"❌ Xatolik: {str(e)}", show_alert=True)
    
    def run(self):
        """Run the bot with optimized polling"""
        import asyncio
        import sys
        
        logger.info("Bot started...")
        
        # Python 3.14+ uchun event loop yaratish
        if sys.version_info >= (3, 10):
            try:
                loop = asyncio.get_event_loop()
            except RuntimeError:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
        
        # Tezlashtirish: polling interval ni kamaytirish
        self.application.run_polling(
            allowed_updates=Update.ALL_TYPES,
            poll_interval=0.5,  # 0.5 soniya (default 1.0)
            timeout=10,  # Request timeout
            drop_pending_updates=True  # Eski updatelarni o'chirish
        )

# Bot instance ni faqat kerak bo'lganda yaratamiz
def get_bot():
    """Get bot instance"""
    return OlimpiadaBot()
