import logging
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Токен бота
TOKEN = "8359078014:AAHKfyxmG4zbwyety9UjQQl08WO7upHqlRQ"

# Информация о магазине (можно редактировать)
SHOP_INFO = {
    "name": "Mush Cookie",
    "creation_date": "2025-10-19"
}

# Список товаров (можно редактировать)
PRODUCTS = [
    {"name": "🔥ЖИР ДОНАТНЫЕ АККАУНТЫ ОТ ТОП ПОСТАВА🔥", "price": "20 руб", "stock": "0 шт"},
]

# Создаем клавиатуру с кнопками внизу экрана
def get_main_keyboard():
    keyboard = [
        [KeyboardButton("🪷КУПИТЬ ВКУСНЯШКУ🪷")],
        [KeyboardButton("💡О магазине"), KeyboardButton("👤 Профиль")],
        [KeyboardButton("🐱Информация🐱"), KeyboardButton("🔥Правила возврата")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /start"""
    await update.message.reply_text(
        "Добро пожаловать в моего бота! Удачи вам в покупки cookie",
        reply_markup=get_main_keyboard()
    )

async def handle_buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик кнопки покупки"""
    products_text = "🛍️ <b>Доступные вкусняшки:</b>\n\n"
    
    for product in PRODUCTS:
        products_text += f"• {product['name']}\n"
        products_text += f"  💰 Цена: {product['price']}\n"
        products_text += f"  📦 В наличии: {product['stock']}\n\n"
    
    products_text += "📞 Покупка временно недоступна"
    
    await update.message.reply_text(
        products_text,
        parse_mode='HTML'
    )

async def handle_about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик кнопки о магазине"""
    about_text = (
        f"🏠 <b>Магазин:</b> {SHOP_INFO['name']}\n"
        f"⏰ <b>Дата создания:</b> {SHOP_INFO['creation_date']}\n\n"
        "🍪 Мы специализируемся на продаже качественных куки для Roblox!\n"
        "⚡ Быстрая доставка\n"
        "🔒 Гарантия качества\n"
        "💎 Лучшие цены на рынке"
    )
    
    await update.message.reply_text(
        about_text,
        parse_mode='HTML'
    )

async def handle_profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик кнопки профиль"""
    user = update.message.from_user
    user_id = user.id
    username = user.username or user.first_name or "Не указано"
    
    profile_text = (
        f"❤️ <b>Имя:</b> {username}\n"
        f"🔑 <b>ID:</b> {user_id}\n"
        f"💰 <b>Ваш баланс:</b> 0 ₽"
    )
    
    await update.message.reply_text(
        profile_text,
        parse_mode='HTML'
    )

async def handle_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик кнопки информации"""
    info_text = (
        "ℹ️ <b>Информация о боте:</b>\n\n"
        "1) <a href='https://telegra.ph/Polzovatelskoe-soglashenie-08-15-10'>Пользовательское соглашение</a>\n"
        "2) <a href='https://telegra.ph/Politika-konfidencialnosti-08-15-17'>Политика конфиденциальности</a>"
    )
    
    await update.message.reply_text(
        info_text,
        parse_mode='HTML',
        disable_web_page_preview=True
    )

async def handle_refund_rules(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик кнопки правил возврата"""
    refund_text = (
        "💱 <b>Правила возврата</b>\n\n"
        "Для оформления возврата необходимо предоставить:\n\n"
        "1. Причину замены (невалид, ошибка в товаре и т. д.)\n"
        "2. Название товара (точное название из магазина)\n"
        "3. Количество невалидных аккаунтов\n"
        "4. Сумму, на которую невалид\n"
        "5. Ваш username телеграмм\n"
        "6. Скрин оплаты + видео доказательство (показать как закидываете аккаунты в чекер для проверки на валидность)\n\n"
        "📌 Использовать чекер - @CoookieCheck_bot\n"
        "📌 Заявки без полного списка доказательств не рассматриваются!\n"
        "📌 Нарушение правил оформления — замена не производится.\n"
        "❗️Если товар не соответсвует описанию, покупатель обязуется в течение 15 минут после покупки предоставить доказательства, после 15 минут замены не производятся.\n\n"
        "Писать в поддержку - @bubiefne"
    )
    
    await update.message.reply_text(
        refund_text,
        parse_mode='HTML'
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик текстовых сообщений"""
    text = update.message.text
    
    if text == "🪷КУПИТЬ ВКУСНЯШКУ🪷":
        await handle_buy(update, context)
    elif text == "💡О магазине":
        await handle_about(update, context)
    elif text == "👤 Профиль":
        await handle_profile(update, context)
    elif text == "🐱Информация🐱":
        await handle_info(update, context)
    elif text == "🔥Правила возврата":
        await handle_refund_rules(update, context)
    else:
        # Если получено неизвестное сообщение, показываем клавиатуру снова
        await update.message.reply_text(
            "Используйте кнопки ниже для навигации:",
            reply_markup=get_main_keyboard()
        )

def main():
    """Основная функция"""
    # Создаем приложение
    application = Application.builder().token(TOKEN).build()
    
    # Добавляем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запускаем бота
    print("Бот запущен!")
    application.run_polling()

if __name__ == '__main__':
    main()