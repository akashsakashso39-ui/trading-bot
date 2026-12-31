import os
import requests
from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_WEBHOOK_SECRET = os.getenv("TELEGRAM_WEBHOOK_SECRET", "mysecret")

class TradeSignal(BaseModel):
    symbol: str
    action: str  # e.g., "BUY", "SELL"

@app.get("/")
def read_root():
    return {"status": "running"}

@app.post("/trade")
async def execute_trade(signal: TradeSignal):
    print(f"Executing {signal.action} for {signal.symbol}")
    # இங்கு உங்கள் க்ரோவ் ஏபிஐ வர்த்தகக் கட்டளை
    return {"status": "success", "symbol": signal.symbol, "action": signal.action}

@app.post(f"/{TELEGRAM_WEBHOOK_SECRET}")
async def telegram_webhook(request: Request):
    data = await request.json()
    if "message" in data:
        message = data["message"]
        chat_id = message["chat"]["id"]
        text = message.get("text", "")

        if text == "/start":
            reply_text = "வணக்கம்! டிரேடிங் பாட் தயார்."
        elif text.lower() == "nifty 50":
            reply_text = "நிஃப்டி 50 தற்போதைய நிலவரம்: 25,086.90 (+0.03%)"
        else:
            reply_text = "நீங்கள் அனுப்பியது: " + text

        if TELEGRAM_BOT_TOKEN:
            url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
            requests.post(url, json={"chat_id": chat_id, "text": reply_text})

    return {"status": "ok"}
