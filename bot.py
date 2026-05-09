import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Bot Token
BOT_TOKEN = "8635335336:AAEpEvpLYFJsf-IA60sL0WL14ejovicbAWE"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /start"""
    await update.message.reply_text(
        "Halo! Saya adalah bot Sslowly 🤖\n"
        "Saya sudah aktif dan siap membantu!\n\n"
        "Ketik /help untuk melihat perintah yang tersedia."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /help"""
    await update.message.reply_text(
        "📋 Daftar Perintah:\n"
        "/start - Memulai bot\n"
        "/help - Menampilkan bantuan\n"
        "/ping - Cek apakah bot aktif"
    )


async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler untuk command /ping"""
    await update.message.reply_text("Pong! 🏓 Bot aktif dan berjalan.")


async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Echo pesan yang dikirim user"""
    await update.message.reply_text(f"Kamu bilang: {update.message.text}")


def main():
    """Start the bot."""
    # Buat aplikasi bot
    application = Application.builder().token(BOT_TOKEN).build()

    # Tambah handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("ping", ping))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Jalankan bot
    logger.info("Bot mulai berjalan...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
