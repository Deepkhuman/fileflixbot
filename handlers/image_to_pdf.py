from telegram import Update
from telegram.ext import ContextTypes
from PIL import Image
import img2pdf
import os

MAX_FILE_SIZE_MB = 20
SUPPORTED_FORMATS = ["JPEG", "PNG", "WEBP"]

async def handle_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo = update.message.photo[-1]

    if photo.file_size > MAX_FILE_SIZE_MB * 1024 * 1024:
        await update.message.reply_text(
            f"⚠️ File is too large! Max allowed size is {MAX_FILE_SIZE_MB}MB.\n"
            "Please compress your image and try again."
        )
        return

    processing_msg = await update.message.reply_text("⏳ Got your image! Converting to PDF, hang tight...")

    try:
        file = await context.bot.get_file(photo.file_id)

        os.makedirs("downloads", exist_ok=True)
        img_path = f"downloads/{photo.file_id}.jpg"
        pdf_path = f"downloads/{photo.file_id}.pdf"

        await file.download_to_drive(img_path)

        image = Image.open(img_path)

        if image.format and image.format not in SUPPORTED_FORMATS:
            await processing_msg.edit_text(
                f"❌ Unsupported format: {image.format}\n"
                f"Please send a JPG, PNG, or WEBP image."
            )
            os.remove(img_path)
            return

        image = image.convert("RGB")
        image.save(img_path)

        with open(pdf_path, "wb") as f:
            f.write(img2pdf.convert(img_path))

        await processing_msg.edit_text("✅ Done! Sending your PDF now...")
        await update.message.reply_document(
            document=open(pdf_path, "rb"),
            filename="FileFlixBot_converted.pdf",
            caption="📄 <b>Here's your PDF!</b>\n\n"
                    "Converted by @file_flix_bot — free file converter inside Telegram!\n"
                    "Share it with friends who need it 👇\n"
                    "https://t.me/file_flix_bot",
            parse_mode="HTML"
        )

    except Exception as e:
        await processing_msg.edit_text(
            "❌ Something went wrong while converting your image.\n"
            "Please try again or contact @finalcall_7 if the issue persists."
        )
    finally:
        if os.path.exists(img_path):
            os.remove(img_path)
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
