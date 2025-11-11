# src/notifier.py
import os
import asyncio
from dotenv import load_dotenv
from src.logger import setup_logger
from telegram import Bot

load_dotenv()
logger = setup_logger("notifier")

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

async def send_telegram_async(msg):
    if not BOT_TOKEN or not CHAT_ID:
        logger.warning("Telegram credentials not configured.")
        return

    try:
        bot = Bot(BOT_TOKEN)
        await bot.send_message(chat_id=CHAT_ID, text=msg)
        logger.info("Telegram notification sent.")
    except Exception as e:
        logger.error(f"Telegram error: {e}")

def send_telegram(msg):
    asyncio.run(send_telegram_async(msg))
