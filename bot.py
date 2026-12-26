from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")

# Welcome message with the link at the top
WELCOME_TEXT = """🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!

🔗បង្កើតអាខោន: https://t.me/Win88kh1bot?start=telegram"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Put the same link under the message as a press button
    keyboard = [
        [InlineKeyboardButton("បង្កើតអាខោន", url="https://t.me/Win88kh1bot?start=telegram")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Send the welcome message with the button attached
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=reply_markup,
        disable_web_page_preview=True # Hides the big link preview box, matching your image
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    
    # Start polling
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
