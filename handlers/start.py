from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

DEV_USERNAME = "@finalcall_7"

def main_menu_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🖼 Image to PDF", callback_data="feature_img2pdf")],
        [InlineKeyboardButton("📘 How to Use", callback_data="how_to_use"),
         InlineKeyboardButton("👨💻 Developer", callback_data="dev_info")],
    ])

def back_button():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Back to Menu", callback_data="main_menu")]
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    first_name = user.first_name if user.first_name else "there"

    await update.message.reply_text(
        f"Hey {first_name}! 👋\n\n"
        f"Welcome to <b>FileFlixBot</b> - your personal file toolkit right inside Telegram! 🚀\n\n"
        f"No apps. No signups. Just send a file and get results instantly.\n\n"
        f"What would you like to do today? 👇",
        parse_mode="HTML",
        reply_markup=main_menu_keyboard()
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 <b>FileFlixBot - Help Guide</b>\n\n"
        "🖼 <b>Image to PDF</b>\n"
        "› Just send any photo directly in chat\n"
        "› I'll convert it to a PDF instantly\n\n"
        "⚠️ <b>Things to note:</b>\n"
        "› Max file size: 20MB\n"
        "› Supported: JPG, PNG, WEBP\n"
        "› Send as photo (not as file) for best results\n\n"
        f"Need help? Contact the developer: {DEV_USERNAME}",
        parse_mode="HTML",
        reply_markup=main_menu_keyboard()
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "main_menu":
        user = update.effective_user
        first_name = user.first_name if user.first_name else "there"
        await query.edit_message_text(
            f"Hey {first_name}! 👋\n\n"
            f"Welcome to <b>FileFlixBot</b> - your personal file toolkit right inside Telegram! 🚀\n\n"
            f"No apps. No signups. Just send a file and get results instantly.\n\n"
            f"What would you like to do today? 👇",
            parse_mode="HTML",
            reply_markup=main_menu_keyboard()
        )

    elif query.data == "feature_img2pdf":
        await query.edit_message_text(
            "🖼 <b>Image to PDF Converter</b>\n\n"
            "Simply send me any image as a <b>photo</b> in this chat and I'll convert it to a PDF!\n\n"
            "✅ Supports JPG, PNG, WEBP\n"
            "✅ Fast and free\n"
            "✅ No quality loss\n\n"
            "Go ahead, send your image! 📸",
            parse_mode="HTML",
            reply_markup=back_button()
        )

    elif query.data == "how_to_use":
        await query.edit_message_text(
            "📖 <b>How to use FileFlixBot:</b>\n\n"
            "1. Tap the feature you want from the menu\n"
            "2. Send your file directly in the chat\n"
            "3. Get your result in seconds!\n\n"
            "It's that simple. No registration, no waiting. ⚡",
            parse_mode="HTML",
            reply_markup=back_button()
        )

    elif query.data == "dev_info":
        await query.edit_message_text(
            "👨💻 <b>About the Developer</b>\n\n"
            "Built with love by a developer who believes\n"
            "useful tools should be simple and free.\n\n"
            f"📬 Contact: {DEV_USERNAME}\n\n"
            "Have a feature idea or found a bug?\n"
            "Feel free to reach out anytime! 🙌",
            parse_mode="HTML",
            reply_markup=back_button()
        )
