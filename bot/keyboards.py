"""
Telegram keyboard layouts
"""
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

# Language selection
def get_language_keyboard():
    keyboard = [
        [
            InlineKeyboardButton("🇺🇿 O'zbek", callback_data='lang_uz'),
            InlineKeyboardButton("🇷🇺 Русский", callback_data='lang_ru')
        ],
        [
            InlineKeyboardButton("🏆 Natijani bilish", callback_data='check_results')
        ]
    ]
    return InlineKeyboardMarkup(keyboard)

# Channel subscription check
def get_subscription_keyboard(channel_url, language='uz'):
    if language == 'uz':
        keyboard = [
            [InlineKeyboardButton("📢 Kanalga a'zo bo'lish", url=channel_url)],
            [InlineKeyboardButton("✅ A'zo bo'ldim, tekshirish", callback_data='check_subscription')]
        ]
    else:
        keyboard = [
            [InlineKeyboardButton("📢 Подписаться на канал", url=channel_url)],
            [InlineKeyboardButton("✅ Я подписался, проверить", callback_data='check_subscription')]
        ]
    return InlineKeyboardMarkup(keyboard)

# Phone number share keyboard
def get_phone_keyboard(language='uz'):
    contact_text = "📱 Raqamni ulashish" if language == 'uz' else "📱 Поделиться номером"
    keyboard = [[KeyboardButton(contact_text, request_contact=True)]]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

# Skip button for extra phone
def get_skip_keyboard(language='uz'):
    skip_text = "⏭ O'tkazib yuborish" if language == 'uz' else "⏭ Пропустить"
    keyboard = [[skip_text]]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=True)

# Confirmation keyboard
def get_confirmation_keyboard(language='uz'):
    if language == 'uz':
        keyboard = [
            [
                InlineKeyboardButton("✅ Ha, to'g'ri", callback_data='confirm_yes'),
                InlineKeyboardButton("✏️ Tahrirlash", callback_data='confirm_edit')
            ]
        ]
    else:
        keyboard = [
            [
                InlineKeyboardButton("✅ Да, верно", callback_data='confirm_yes'),
                InlineKeyboardButton("✏️ Редактировать", callback_data='confirm_edit')
            ]
        ]
    return InlineKeyboardMarkup(keyboard)

# Edit field selection keyboard - IKKI QATOR
def get_edit_keyboard(language='uz', has_specialty=False):
    """Get edit keyboard, with specialty subjects if applicable"""
    if language == 'uz':
        keyboard = [
            [
                InlineKeyboardButton("👤 F.I.SH", callback_data='edit_fullname'),
                InlineKeyboardButton("📚 Sinf", callback_data='edit_grade')
            ],
            [
                InlineKeyboardButton("🌐 Ta'lim tili", callback_data='edit_language'),
                InlineKeyboardButton("🏫 Maktab", callback_data='edit_school')
            ],
            [
                InlineKeyboardButton("👨‍👩‍👧 Ota-ona", callback_data='edit_parent'),
                InlineKeyboardButton("📱 Telefon", callback_data='edit_phone')
            ],
            [
                InlineKeyboardButton("📞 Qo'shimcha telefon", callback_data='edit_extra_phone')
            ]
        ]
        # Add specialty subjects buttons if applicable
        if has_specialty:
            keyboard.append([
                InlineKeyboardButton("📖 1-fan", callback_data='edit_specialty1'),
                InlineKeyboardButton("📖 2-fan", callback_data='edit_specialty2')
            ])
        
        keyboard.append([
            InlineKeyboardButton("🔙 Orqaga", callback_data='back_to_confirm')
        ])
    else:
        keyboard = [
            [
                InlineKeyboardButton("👤 Ф.И.О", callback_data='edit_fullname'),
                InlineKeyboardButton("📚 Класс", callback_data='edit_grade')
            ],
            [
                InlineKeyboardButton("🌐 Язык обучения", callback_data='edit_language'),
                InlineKeyboardButton("🏫 Школа", callback_data='edit_school')
            ],
            [
                InlineKeyboardButton("👨‍👩‍👧 Родитель", callback_data='edit_parent'),
                InlineKeyboardButton("📱 Телефон", callback_data='edit_phone')
            ],
            [
                InlineKeyboardButton("📞 Доп. телефон", callback_data='edit_extra_phone')
            ]
        ]
        # Add specialty subjects buttons if applicable
        if has_specialty:
            keyboard.append([
                InlineKeyboardButton("📖 1-предмет", callback_data='edit_specialty1'),
                InlineKeyboardButton("📖 2-предмет", callback_data='edit_specialty2')
            ])
        
        keyboard.append([
            InlineKeyboardButton("🔙 Назад", callback_data='back_to_confirm')
        ])
    
    return InlineKeyboardMarkup(keyboard)

# Admin panel keyboard - TARTIB BILAN 4 QATOR
def get_admin_keyboard():
    keyboard = [
        [
            InlineKeyboardButton("📊 Statistika", callback_data='admin_stats'),
            InlineKeyboardButton("📥 Barchasi", callback_data='admin_export_all')
        ],
        # 1-qator: 1-sinf (UZ va RU)
        [
            InlineKeyboardButton("1-sinf (UZ)", callback_data='admin_grade_1_uz'),
            InlineKeyboardButton("1-sinf (RU)", callback_data='admin_grade_1_ru')
        ],
        # 2-qator: 2-sinf (UZ va RU)
        [
            InlineKeyboardButton("2-sinf (UZ)", callback_data='admin_grade_2_uz'),
            InlineKeyboardButton("2-sinf (RU)", callback_data='admin_grade_2_ru')
        ],
        # 3-qator: 3-sinf
        [
            InlineKeyboardButton("3-sinf", callback_data='admin_grade_3')
        ],
        # 4-qator: 4-sinf (UZ va RU)
        [
            InlineKeyboardButton("4-sinf (UZ)", callback_data='admin_grade_4_uz'),
            InlineKeyboardButton("4-sinf (RU)", callback_data='admin_grade_4_ru')
        ],
        # 5-qator: 5-sinf
        [
            InlineKeyboardButton("5-sinf", callback_data='admin_grade_5')
        ],
        # 6-qator: 6 va 7-sinf
        [
            InlineKeyboardButton("6-sinf", callback_data='admin_grade_6'),
            InlineKeyboardButton("7-sinf", callback_data='admin_grade_7')
        ],
        # 7-qator: 8, 9, 10-sinf
        [
            InlineKeyboardButton("8-sinf", callback_data='admin_grade_8'),
            InlineKeyboardButton("9-sinf", callback_data='admin_grade_9')
        ],
        [
            InlineKeyboardButton("10-sinf", callback_data='admin_grade_10')
        ],
        [
            InlineKeyboardButton("📢 Xabar yuborish", callback_data='admin_broadcast'),
            InlineKeyboardButton("📊 So'rovnoma", callback_data='admin_poll')
        ],
        [
            InlineKeyboardButton("📋 Grant Statistikasi", callback_data='admin_grant_stats')
        ],
        [
            InlineKeyboardButton("📈 Natijalar Statistikasi", callback_data='admin_results_stats')
        ],
        [
            InlineKeyboardButton("🔍 Kod bilan tekshirish", callback_data='admin_check_code')
        ]
    ]
    return InlineKeyboardMarkup(keyboard)

# Grade selection keyboard - TARTIBLI 2 qator
def get_grade_keyboard(language='uz'):
    if language == 'uz':
        keyboard = [
            # 1-qator: 1 va 2 sinf (UZ va RU)
            [
                InlineKeyboardButton("1-sinf (UZ)", callback_data='grade_1_uz'),
                InlineKeyboardButton("1-sinf (RU)", callback_data='grade_1_ru')
            ],
            [
                InlineKeyboardButton("2-sinf (UZ)", callback_data='grade_2_uz'),
                InlineKeyboardButton("2-sinf (RU)", callback_data='grade_2_ru')
            ],
            # 2-qator: 3 va 4 sinf
            [
                InlineKeyboardButton("3-sinf", callback_data='grade_3'),
                InlineKeyboardButton("4-sinf (UZ)", callback_data='grade_4_uz')
            ],
            [
                InlineKeyboardButton("4-sinf (RU)", callback_data='grade_4_ru'),
                InlineKeyboardButton("5-sinf", callback_data='grade_5')
            ],
            # 3-qator: 6, 7, 8 sinf
            [
                InlineKeyboardButton("6-sinf", callback_data='grade_6'),
                InlineKeyboardButton("7-sinf", callback_data='grade_7')
            ],
            # 4-qator: 8, 9, 10 sinf
            [
                InlineKeyboardButton("8-sinf", callback_data='grade_8'),
                InlineKeyboardButton("9-sinf", callback_data='grade_9')
            ],
            [
                InlineKeyboardButton("10-sinf", callback_data='grade_10')
            ]
        ]
    else:
        keyboard = [
            [
                InlineKeyboardButton("1 класс (УЗ)", callback_data='grade_1_uz'),
                InlineKeyboardButton("1 класс (РУ)", callback_data='grade_1_ru')
            ],
            [
                InlineKeyboardButton("2 класс (УЗ)", callback_data='grade_2_uz'),
                InlineKeyboardButton("2 класс (РУ)", callback_data='grade_2_ru')
            ],
            [
                InlineKeyboardButton("3 класс", callback_data='grade_3'),
                InlineKeyboardButton("4 класс (УЗ)", callback_data='grade_4_uz')
            ],
            [
                InlineKeyboardButton("4 класс (РУ)", callback_data='grade_4_ru'),
                InlineKeyboardButton("5 класс", callback_data='grade_5')
            ],
            [
                InlineKeyboardButton("6 класс", callback_data='grade_6'),
                InlineKeyboardButton("7 класс", callback_data='grade_7')
            ],
            [
                InlineKeyboardButton("8 класс", callback_data='grade_8'),
                InlineKeyboardButton("9 класс", callback_data='grade_9')
            ],
            [
                InlineKeyboardButton("10 класс", callback_data='grade_10')
            ]
        ]
    return InlineKeyboardMarkup(keyboard)

# Education language keyboard
def get_education_language_keyboard(language='uz'):
    if language == 'uz':
        keyboard = [
            [
                InlineKeyboardButton("🇺🇿 O'zbek", callback_data='edu_lang_uz'),
                InlineKeyboardButton("🇷🇺 Rus", callback_data='edu_lang_ru')
            ]
        ]
    else:
        keyboard = [
            [
                InlineKeyboardButton("🇺🇿 Узбекский", callback_data='edu_lang_uz'),
                InlineKeyboardButton("🇷🇺 Русский", callback_data='edu_lang_ru')
            ]
        ]
    return InlineKeyboardMarkup(keyboard)

# Main menu keyboard for users (admin or regular)
def get_main_menu_keyboard(language='uz', is_admin=False):
    if is_admin:
        # Admin uchun boshqaruv paneli
        if language == 'uz':
            keyboard = [
                [InlineKeyboardButton("👨‍💼 Admin Panel", callback_data='open_admin_panel')],
                [InlineKeyboardButton("📝 Yangi ro'yxatdan o'tish", callback_data='lang_uz')]
            ]
        else:
            keyboard = [
                [InlineKeyboardButton("👨‍💼 Админ панель", callback_data='open_admin_panel')],
                [InlineKeyboardButton("📝 Новая регистрация", callback_data='lang_ru')]
            ]
    else:
        # Oddiy foydalanuvchi uchun
        if language == 'uz':
            keyboard = [
                [InlineKeyboardButton("📝 Ro'yxatdan o'tish", callback_data='lang_uz')]
            ]
        else:
            keyboard = [
                [InlineKeyboardButton("📝 Регистрация", callback_data='lang_ru')]
            ]
    return InlineKeyboardMarkup(keyboard)

# New registration button after successful registration
def get_new_registration_keyboard(language='uz'):
    if language == 'uz':
        keyboard = [
            [InlineKeyboardButton("➕ Yangi ro'yxatdan o'tish", callback_data='new_registration')]
        ]
    else:
        keyboard = [
            [InlineKeyboardButton("➕ Новая регистрация", callback_data='new_registration')]
        ]
    return InlineKeyboardMarkup(keyboard)


# Specialty subjects keyboard for grades 8, 9, 10
def get_specialty_subjects_keyboard(language='uz', exclude_subject=None):
    """Get specialty subjects keyboard, optionally excluding a subject"""
    if language == 'uz':
        subjects = [
            ("📐 Matematika", "specialty_matematika"),
            ("⚡ Fizika", "specialty_fizika"),
            ("📜 Tarix", "specialty_tarix"),
            ("📝 Ona tili", "specialty_ona_tili"),
            ("🇬🇧 Ingliz tili", "specialty_ingliz_tili"),
            ("🇷🇺 Rus tili", "specialty_rus_tili"),
            ("⚖️ Huquq", "specialty_huquq"),
            ("🧪 Kimyo", "specialty_kimyo"),
            ("🧬 Biologiya", "specialty_biologiya")
        ]
    else:
        subjects = [
            ("📐 Математика", "specialty_matematika"),
            ("⚡ Физика", "specialty_fizika"),
            ("📜 История", "specialty_tarix"),
            ("📝 Родной язык", "specialty_ona_tili"),
            ("🇬🇧 Английский язык", "specialty_ingliz_tili"),
            ("🇷🇺 Русский язык", "specialty_rus_tili"),
            ("⚖️ Право", "specialty_huquq"),
            ("🧪 Химия", "specialty_kimyo"),
            ("🧬 Биология", "specialty_biologiya")
        ]
    
    # Filter out excluded subject if specified
    if exclude_subject:
        subjects = [(name, data) for name, data in subjects if data != exclude_subject]
    
    # Arrange in 2 columns
    keyboard = []
    for i in range(0, len(subjects), 2):
        row = [InlineKeyboardButton(name, callback_data=data) for name, data in subjects[i:i+2]]
        keyboard.append(row)
    
    return InlineKeyboardMarkup(keyboard)

# Eljas warning confirmation keyboard
def get_eljas_warning_keyboard(language='uz'):
    """Get keyboard for Eljas School warning"""
    if language == 'uz':
        keyboard = [
            [InlineKeyboardButton("✅ Davom etish (boshqa maktab)", callback_data='continue_registration')],
            [InlineKeyboardButton("❌ To'xtatish (Eljas School)", callback_data='stop_registration')]
        ]
    else:
        keyboard = [
            [InlineKeyboardButton("✅ Продолжить (другая школа)", callback_data='continue_registration')],
            [InlineKeyboardButton("❌ Остановить (Eljas School)", callback_data='stop_registration')]
        ]
    return InlineKeyboardMarkup(keyboard)
