import os
import logging

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

BOT_TOKEN = os.environ["BOT_TOKEN"]
WEBAPP_URL = os.environ["WEBAPP_URL"].rstrip("/")
WEBHOOK_SECRET = os.environ["WEBHOOK_SECRET"]
BASE_URL = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")
PORT = int(os.environ.get("PORT", "10000"))
WEBHOOK_PATH = "telegram"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💜 Создать открытку", web_app=WebAppInfo(url=WEBAPP_URL))],
        [InlineKeyboardButton("ℹ️ Как пользоваться", callback_data="help")],
    ]
    await update.effective_message.reply_text(
        "💜 Добро пожаловать в Nos Nard!\n\n"
        "Создавай персональные открытки, добавляй фотографии, "
        "пиши важные слова и делись готовой страницей.\n\n"
        "Нажми кнопку ниже, чтобы начать:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.effective_message.reply_text(
        "💌 Как создать открытку:\n\n"
        "1. Открой редактор.\n"
        "2. Добавь заголовок и текст.\n"
        "3. Создай дополнительные страницы, добавь даты и фотографии.\n"
        "4. Выбери оформление.\n"
        "5. Скачай готовую открытку."
    )


async def help_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.message.reply_text(
        "💌 Как создать открытку:\n\n"
        "1. Открой редактор.\n"
        "2. Добавь заголовок и текст.\n"
        "3. Создай дополнительные страницы, добавь даты и фотографии.\n"
        "4. Выбери оформление.\n"
        "5. Скачай готовую открытку."
    )


def main():
    if not all([BOT_TOKEN, WEBAPP_URL, WEBHOOK_SECRET, BASE_URL]):
        raise RuntimeError(
            "Нужно задать BOT_TOKEN, WEBAPP_URL, WEBHOOK_SECRET и RENDER_EXTERNAL_URL."
        )

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(help_button, pattern="^help$"))

    webhook_url = f"{BASE_URL}/{WEBHOOK_PATH}"
    logger.info("Starting webhook server on port %s", PORT)
    app.run_webhook(
        listen="0.0.0.0",
        port=PORT,
        url_path=WEBHOOK_PATH,
        webhook_url=webhook_url,
        secret_token=WEBHOOK_SECRET,
        drop_pending_updates=True,
    )


if __name__ == "__main__":
    main()
