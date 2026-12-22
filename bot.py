import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hello!\n\n"
        "Mujhe TeraBox/Diskwala ka public link bhejo.\n"
        "Main check karke download karne ki koshish karunga."
    )

async def handle_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if "terabox" in text.lower() or "diskwala" in text.lower():
        await update.message.reply_text(
            "🔎 Link mil gaya.\n"
            "Abhi downloader system setup ho raha hai..."
        )
    else:
        await update.message.reply_text(
            "❌ TeraBox ya Diskwala ka valid public link bhejo."
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not set")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_link)
    )

    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
