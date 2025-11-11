import asyncio
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# 🔑 Токен вставь свой
TOKEN = "7576069722:AAEatY_erx0bi0fqDZ1gJIPCa6Kg5r10EJk"

# 🎴 Карты и шансы выпадения
cards = [
    ("СУПЕР КРУТО 💥", 0.5),
    ("Хорошо 😁", 10),
    ("Нормально 🙂", 50),
    ("Не очень 😐", 70),
    ("Плохо 😞", 90)
]

def get_random_card():
    r = random.uniform(0, 100)
    total = 0
    for name, chance in cards:
        total += chance
        if r <= total:
            return name
    return cards[-1][0]

# 🔘 Команда /cards
async def cards_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    markup = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔃 Начать загрузку", callback_data="load")]
    ])
    await update.message.reply_text(
        "🎲 Генератор карт готов!\nНажми кнопку ниже 👇",
        reply_markup=markup
    )

# ⚡ Анимация загрузки + результат
async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    for p in [1, 10, 50, 100]:
        await q.edit_message_text(f"🔃 Загрузка... {p}%")
        await asyncio.sleep(0.5)

    card = get_random_card()
    await q.edit_message_text(f"🎴 Ваша карта: <b>{card}</b>", parse_mode="HTML")

# 🚀 Запуск бота
def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("cards", cards_command))
    app.add_handler(CallbackQueryHandler(button_callback, pattern="load"))

    print("✅ Бот запущен. Нажми Ctrl+C для остановки.")
    app.run_polling()

if __name__ == "__main__":
    main()

