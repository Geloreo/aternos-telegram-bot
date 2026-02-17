import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8381031965:AAGyMsn7RHv2ZigExY9bxvO7mbisQinSYAE"
SERVER_IP = "divaspoliticalparty.aternos.me"
PORT = 46945


def get_status():
    url = f"https://api.mcsrvstat.us/bedrock/2/{SERVER_IP}:{PORT}"
    return requests.get(url, timeout=10).json()


async def online(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        data = get_status()

        if data.get("online"):
            text = f"🟢 Онлайн: {data['players']['online']}/{data['players']['max']}"
        else:
            text = "🔴 Сервер офлайн."
    except Exception:
        text = "⚠️ Помилка отримання статусу."

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(text)
    else:
        await update.message.reply_text(text)


async def players(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        data = get_status()

        if data.get("players") and data["players"].get("list"):
            text = "👥 Гравці онлайн:\n" + "\n".join(data["players"]["list"])
        else:
            text = "Наразі гравців не видно або сервер офлайн."
    except Exception:
        text = "⚠️ Помилка отримання списку гравців."

    if update.callback_query:
        await update.callback_query.answer()
        await update.callback_query.edit_message_text(text)
    else:
        await update.message.reply_text(text)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 Онлайн", callback_data="online")],
        [InlineKeyboardButton("👥 Гравці", callback_data="players")],
    ]

    await update.message.reply_text(
        "Керування Bedrock-сервером:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    data = update.callback_query.data

    if data == "online":
        await online(update, context)
    elif data == "players":
        await players(update, context)


def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("online", online))
    app.add_handler(CommandHandler("players", players))
    app.add_handler(CallbackQueryHandler(buttons))

    print("Bedrock-бот працює...")
    app.run_polling()


if __name__ == "__main__":
    main()