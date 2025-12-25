import requests
import time
from telegram import Bot

BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

TARGET_PRICE = 2350
CHECK_INTERVAL = 60

bot = Bot(token=BOT_TOKEN)

def get_xau_price():
    return float(requests.get("https://api.gold-api.com/price/XAU").json()["price"])

print("XAUUSD BOT STARTED")

while True:
    try:
        price = get_xau_price()
        print(price)

        if price <= TARGET_PRICE:
            bot.send_message(
                chat_id=CHAT_ID,
                text=f"🚨 XAUUSD ALERT\nPrice: {price}"
            )

        time.sleep(CHECK_INTERVAL)

    except:
        time.sleep(30)
