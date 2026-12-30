from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def read_root():

 return {"status": "running"}
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class TradeSignal(BaseModel):
    symbol: str
    action: str  # e.g., "BUY", "SELL"


@app.post("/trade")
def execute_trade(signal: TradeSignal):
    print(f"Executing {signal.action} for {signal.symbol}")
    # இங்கே உங்கள் க்ரோ ஏபிஐ வர்த்தகக் கட்டளையைச் சேர்க்க வேண்டும்
    return {"status": "success", "symbol": signal.symbol, "action": signal.action}
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class TradeSignal(BaseModel):
  symbol: str
  action: str  # e.g., "BUY", "SELL"


@app.post("/trade")
def execute_trade(signal: TradeSignal):
  print(f'Executing {signal.action} for {signal.symbol}')
  # இங்கே உங்கள் க்ரோ ஏபிஐ வர்த்தகக் கட்டளையைச் சேர்க்க வேண்டும்
  return {
      'status': 'success',
      'symbol': signal.symbol,
      'action': signal.action,
  }
