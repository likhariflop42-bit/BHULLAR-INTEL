import os
import requests
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to BHULLAR INTEL! 🔐\n\n"
        "Your personal security dashboard.\n"
        "Use /tools to see available commands."
    )

async def tools(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔐 BHULLAR INTEL TOOLS\n\n"
        "/weather - Weather information\n"
        "/news - Latest news\n"
        "/help - Help menu"
    )

async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            "?latitude=30.9010&longitude=75.8573"
            "&current=temperature_2m&timezone=Asia%2FKolkata"
        )
        data = requests.get(url, timeout=10).json()
        temp = data["current"]["temperature_2m"]

        await update.message.reply_text(
            f"🌤️ Ludhiana Temperature: {temp}°C"
        )
    except Exception:
        await update.message.reply_text("Weather unavailable. Try later.")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await tools(update, context)

def main():
    if not TOKEN:
        raise RuntimeError("Telegram token is not configured.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("tools", tools))
    app.add_handler(CommandHandler("weather", weather))
    app.add_handler(CommandHandler("help", help_command))

    app.run_polling()

if __name__ == "__main__":
    main()
