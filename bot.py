import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise SystemExit("BOT_TOKEN not set")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("⚽ Football", callback_data="football"),
         InlineKeyboardButton("🏀 Basketball", callback_data="basketball")],
        [InlineKeyboardButton("🎾 Tennis", callback_data="tennis"),
         InlineKeyboardButton("📰 General News", callback_data="news")],
    ]
    await update.message.reply_text(
        "Welcome to Sports News! ⚽🏀\n\nChoose a sport:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    sport = query.data

    if sport == "football":
        text = "⚽ Football\n\n• Man City 2-1 Arsenal\n• Real Madrid 3-0 Getafe\n• Inter 1-0 Juventus\n\n/start for menu"
    elif sport == "basketball":
        text = "🏀 Basketball\n\n• Lakers 112-108 Warriors\n• Celtics 120-105 Heat\n• Liaoning 98-92 Guangdong\n\n/start for menu"
    elif sport == "tennis":
        text = "🎾 Tennis\n\n• Djokovic into quarters\n• Swiatek wins 2-0\n• Zheng Qinwen next match\n\n/start for menu"
    else:
        text = "📰 General News\n\n• Olympic qualifiers update\n• World Athletics selection\n• Esports Asian Games\n\n/start for menu"

    await query.edit_message_text(text=text)


def main() -> None:
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_callback))
    logger.info("Bot started")
    app.run_polling()


if __name__ == "__main__":
    main()
