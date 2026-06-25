from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters
from dotenv import load_dotenv
from handlers.start import start, help_command, button_handler
from handlers.image_to_pdf import handle_image
import os

load_dotenv()

async def handle_unsupported(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❌ <b>Unsupported file type!</b>\n\n"
        "I can only process the following right now:\n"
        "🖼 Images (JPG, PNG, WEBP) for Image to PDF\n\n"
        "Send /start to see all available features.",
        parse_mode="HTML"
    )

def main():
    app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.PHOTO, handle_image))
    app.add_handler(MessageHandler(
        filters.VIDEO | filters.AUDIO | filters.Document.ALL |
        filters.VOICE | filters.Sticker.ALL | filters.ANIMATION | filters.TEXT,
        handle_unsupported
    ))

    print("FileFlixBot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
