"""
Bot messages and text templates
"""

MESSAGES = {
    'uz': {
        'welcome': """
🎓 Assalomu alaykum!

Bu Eljas School xususiy maktabining rasmiy olimpiada boti.

🎓 101 TA GRANT TANLOVI!

🏆 Grant va mukofotlar:

🔹1 ta — 100% grant + 1 000 000 so'm pul mukofoti
🔹10 ta — 100% grant
🔹10 ta — 50% grant
🔹30 ta — 30% grant
🔹50 ta — 20% grant

📅 Sana: 27-dekabr
🕗 Vaqt: 08:00
📍 Manzil: Eljas School maktabi

Ushbu bot orqali grantlar yutib olish uchun olimpiadadan ro'yxatdan o'tish kerak.

Davom etish uchun tilni tanlang 👇
""",
        'subscription_required': """
📢 Botdan foydalanish uchun kanalimizga a'zo bo'lishingiz kerak!

Kanalga a'zo bo'lib, "✅ A'zo bo'ldim, tekshirish" tugmasini bosing.
""",
        'subscription_confirmed': "✅ Rahmat! Kanalga a'zolik tasdiqlandi. Endi ro'yxatdan o'tishni boshlashingiz mumkin.",
        'already_registered': "❌ Siz allaqachon ro'yxatdan o'tgansiz. Qayta ro'yxatdan o'tish mumkin emas.",
        'ask_fullname': "👤 Iltimos, to'liq ism-familiyangizni kiriting:",
        'ask_grade': "📚 Qaysi sinfda o'qiysiz? Tanlang:",
        'ask_specialty': "📖 Mutaxassislik fanlaringizni tanlang (2 ta fan):",
        'specialty_first': "1️⃣ Birinchi mutaxassislik fanini tanlang:",
        'specialty_second': "2️⃣ Ikkinchi mutaxassislik fanini tanlang:",
        'specialty_same_error': "❌ Bir xil fanni ikki marta tanlay olmaysiz. Iltimos, boshqa fan tanlang:",
        'ask_education_language': "🌐 Ta'lim tilini tanlang:",
        'ask_school': "🏫 Hozirda qaysi maktabda tahsil olyapsiz?",
        'eljas_warning': """
⚠️ DIQQAT!

Kechirasiz! Ushbu grant tanlovi Eljas school da o'qimaydigan o'quvchilar uchun.

Hozirda Eljas school da o'qiydigan o'quvchilar tanlovda qatnasha olmaydi.

🔽 Agar siz Eljas school o'quvchisi BO'LMASANGIZ, "Davom etish" tugmasini bosing.
🔴 Agar Eljas school o'quvchisi bo'lsangiz, "To'xtatish" tugmasini bosing.
""",
        'ask_parent': "👨‍👩‍👧 Ota-onangizning to'liq ism-familiyasini kiriting:",
        'ask_phone': "📱 Telefon raqamingizni kiriting yoki 'Raqamni ulashish' tugmasini bosing:",
        'ask_extra_phone': "📞 Qo'shimcha telefon raqami:\n\n(Yoki 'O'tkazib yuborish' tugmasini bosing)",
        'skip_message': "Qo'shimcha fikringiz bo'lsa yozing yoki 'O'tkazib yuborish' tugmasini bosing",
        'confirm_data': """
✅ Ma'lumotlaringizni tekshiring:

👤 F.I.SH: {fullname}
📚 Sinf: {grade}
🌐 Ta'lim tili: {education_language}
🏫 Maktab: {school}
👨‍👩‍👧 Ota-ona: {parent}
📱 Telefon: {phone}
📞 Qo'shimcha: {extra_phone}
{specialty_text}

Ma'lumotlaringiz to'g'riligiga ishonchingiz komilmi?
""",
        'edit_field': "✏️ Qaysi ma'lumotni tahrirlashni xohlaysiz?",
        'registration_success': """
🎉 Tabriklaymiz!

Ro'yxatdan o'tish muvaffaqiyatli yakunlandi!

Biz siz bilan tez orada bog'lanamiz va o'zgarishlardan habardor qilamiz.

Omad tilaymiz! 🍀
""",
        'admin_panel': "🔧 Admin panel\n\nQuyidagi amallardan birini tanlang:",
        'broadcast_title': "📢 Xabar yuborish\n\nIltimos, xabar mavzusini kiriting:",
        'broadcast_content': "📝 Endi xabar mazmunini kiriting:",
        'broadcast_confirm': "✅ Xabar {count} ta foydalanuvchiga yuborildi!",
        'invalid_phone': "❌ Noto'g'ri telefon raqami. Iltimos, to'g'ri formatda kiriting (masalan: +998901234567)",
        'no_grant': """
📚 Afsuski, siz bu safar grant sovrindorlari qatoridan joy olmadingiz.

🏫 Shunga qaramay, sizda Eljas School'da ta'lim olish imkoniyati mavjud.

💰 Standart oylik to'lov: 1 700 000 so'm.

🌟 Farzandingizning yorqin kelajagi sari biz bilan birga qadam tashlang!
""",
    },
    'ru': {
        'welcome': """
🎓 Здравствуйте!

Это официальный бот олимпиады частной школы Eljas School.

🎓 101 ГРАНТОВЫЙ КОНКУРС!

🏆 Гранты и призы:

🔹1 — 100% грант + 1 000 000 сум денежный приз
🔹10 — 100% грант
🔹10 — 50% грант
🔹30 — 30% грант
🔹50 — 20% грант

📅 Дата: 27 декабря
🕗 Время: 08:00
📍 Адрес: школа Eljas School

Через этот бот необходимо зарегистрироваться на олимпиаду, чтобы выиграть гранты.

Выберите язык для продолжения 👇
""",
        'subscription_required': """
📢 Для использования бота необходимо подписаться на наш канал!

Подпишитесь на канал и нажмите "✅ Подписался, проверить".
""",
        'subscription_confirmed': "✅ Спасибо! Подписка на канал подтверждена. Теперь вы можете начать регистрацию.",
        'already_registered': "❌ Вы уже зарегистрированы. Повторная регистрация невозможна.",
        'ask_fullname': "👤 Пожалуйста, введите вашу полную Ф.И.О:",
        'ask_grade': "📚 В каком классе вы учитесь? Выберите:",
        'ask_specialty': "📖 Выберите ваши специальные предметы (2 предмета):",
        'specialty_first': "1️⃣ Выберите первый специальный предмет:",
        'specialty_second': "2️⃣ Выберите второй специальный предмет:",
        'specialty_same_error': "❌ Нельзя выбрать один и тот же предмет дважды. Пожалуйста, выберите другой предмет:",
        'ask_education_language': "🌐 Выберите язык обучения:",
        'ask_school': "🏫 В какой школе вы сейчас учитесь?",
        'eljas_warning': """
⚠️ ВНИМАНИЕ!

Извините! Этот грантовый конкурс для учеников, которые НЕ учатся в Eljas school.

В настоящее время ученики Eljas school не могут участвовать в конкурсе.

🔽 Если вы НЕ учитесь в Eljas school, нажмите "Продолжить".
🔴 Если вы ученик Eljas school, нажмите "Остановить".
""",
        'ask_parent': "👨‍👩‍👧 Введите полную Ф.И.О вашего родителя:",
        'ask_phone': "📱 Введите номер телефона или нажмите 'Поделиться номером':",
        'ask_extra_phone': "📞 Дополнительный номер телефона:\n\n(Или нажмите 'Пропустить')",
        'skip_message': "Если есть дополнительные комментарии, напишите или нажмите 'Пропустить'",
        'confirm_data': """
✅ Проверьте ваши данные:

👤 Ф.И.О: {fullname}
📚 Класс: {grade}
🌐 Язык обучения: {education_language}
🏫 Школа: {school}
👨‍👩‍👧 Родитель: {parent}
📱 Телефон: {phone}
📞 Доп. телефон: {extra_phone}
{specialty_text}

Вы уверены, что данные верны?
""",
        'edit_field': "✏️ Какие данные вы хотите изменить?",
        'registration_success': """
🎉 Поздравляем!

Регистрация успешно завершена!

Мы свяжемся с вами в ближайшее время и будем информировать об изменениях.

Желаем удачи! 🍀
""",
        'admin_panel': "🔧 Панель администратора\n\nВыберите действие:",
        'broadcast_title': "📢 Отправка сообщения\n\nПожалуйста, введите тему сообщения:",
        'broadcast_content': "📝 Теперь введите содержание сообщения:",
        'broadcast_confirm': "✅ Сообщение отправлено {count} пользователям!",
        'invalid_phone': "❌ Неверный номер телефона. Пожалуйста, введите в правильном формате (например: +998901234567)",
        'no_grant': """
📚 К сожалению, вы не вошли в список грантополучателей в этот раз.

🏫 Тем не менее, у вас есть возможность получить образование в Eljas School.

💰 Стандартная ежемесячная плата: 1 700 000 сум.

🌟 Сделайте шаг к светлому будущему вашего ребенка вместе с нами!
""",
    }
}

def get_message(language: str, key: str, **kwargs) -> str:
    """Get message in specified language with formatting"""
    message = MESSAGES.get(language, MESSAGES['uz']).get(key, '')
    if kwargs:
        return message.format(**kwargs)
    return message

def format_admin_notification(reg_id: int, data: dict) -> str:
    """Format admin notification message"""
    from .utils import format_datetime
    
    specialty_text = ""
    if data.get('specialty_subject1') or data.get('specialty_subject2'):
        specialty_text = f"\n📖 Ixtisoslik fanlar: {data.get('specialty_subject1', '—')}, {data.get('specialty_subject2', '—')}"
    
    return f"""
🆕 Yangi ro'yxatdan o'tish!

📌 ID: #{reg_id}
👤 F.I.SH: {data.get('fullname', '—')}
📚 Sinf: {data.get('grade', '—')}
🌐 Ta'lim tili: {data.get('education_language', '—')}
🏫 Maktab: {data.get('school', '—')}
👨‍👩‍👧 Ota-ona: {data.get('parent', '—')}
📱 Telefon: {data.get('phone', '—')}
📞 Qo'shimcha: {data.get('extra_phone', '—')}{specialty_text}
🕐 Sana: {format_datetime(data.get('created_at', '—'))}
"""

def format_statistics(stats: dict) -> str:
    """Format statistics message"""
    message = f"📊 Statistika\n\n📈 Jami ro'yxatdan o'tganlar: {stats['total']} ta\n\n"
    
    grades = ['1-sinf (UZ)', '1-sinf (RU)', '2-sinf (UZ)', '2-sinf (RU)', 
              '3-sinf', '4-sinf (UZ)', '4-sinf (RU)', '5-sinf', '6-sinf', 
              '7-sinf', '8-sinf', '9-sinf', '10-sinf']
    
    for grade in grades:
        count = stats['by_grade'].get(grade, 0)
        message += f"📚 {grade}: {count} ta\n"
    
    return message
