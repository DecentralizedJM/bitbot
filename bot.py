import os
import requests
import datetime
import math
import asyncio
from dotenv import load_dotenv
from telegram import Bot
from telegram.error import TelegramError

# Load environment variables
load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID")

# Dictionary to store the last celebrated time for each milestone
# Key: Milestone (int), Value: datetime object
milestone_history = {}

def get_btc_price():
    """Fetches the current BTC price from Binance."""
    try:
        url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return float(data['price'])
    except Exception as e:
        print(f"Error fetching price: {e}")
        return None

async def send_message(message):
    """Sends a message to the Telegram channel."""
    if not TOKEN or not CHANNEL_ID:
        print(f"Dry Run (No Token/Channel): {message}")
        return

    try:
        bot = Bot(token=TOKEN)
        await bot.send_message(chat_id=CHANNEL_ID, text=message)
        print(f"Sent: {message}")
    except TelegramError as e:
        print(f"Telegram Error: {e}")

def check_milestone(price):
    """
    Checks if the price hits a 1000-dollar milestone.
    Returns the milestone value.
    """
    current_milestone = math.floor(price / 1000) * 1000
    return current_milestone

async def job():
    """Main job to run every minute."""
    price = get_btc_price()
    if price is None:
        return

    milestone = check_milestone(price)
    now = datetime.datetime.now()
    
    # Check if we should celebrate this milestone
    should_celebrate = False
    
    # If we haven't celebrated this specific milestone in the last 24 hours
    if milestone not in milestone_history:
        should_celebrate = True
    else:
        last_celebrated = milestone_history[milestone]
        if (now - last_celebrated).total_seconds() > 24 * 3600:
            should_celebrate = True

    msg = ""
    if should_celebrate:
        msg = f"🚀 Milestone Alert\n\nBitcoin crossed ${milestone:,}!"
        milestone_history[milestone] = now
    else:
        msg = f"Current Bitcoin Price: ${price:,.2f}"

    await send_message(msg)

async def main():
    print("Starting Bitcoin Price Bot...")
    while True:
        await job()
        # Wait for 60 seconds
        await asyncio.sleep(60)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped.")
