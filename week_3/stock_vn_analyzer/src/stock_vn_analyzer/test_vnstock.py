
from pprint import pprint as p

from vnstock.api.company import Company
from vnstock.api.financial import Finance
from vnstock.api.quote import Quote
from vnstock.api.listing import Listing
from vnstock.api.trading import Trading
from vnstock import Retail
from vnstock.config import Config

import pandas_ta as ta

Config.RETRIES = 10

SOURCE = 'VCI'
SYMBOL = 'MBS'

c = Company(source=SOURCE, symbol=SYMBOL, show_log=False)
f = Finance(source=SOURCE, symbol=SYMBOL)
q = Quote(source=SOURCE, symbol=SYMBOL, random_agent=False, show_log=False)
l = Listing(source=SOURCE, random_agent=False, show_log=False)
t = Trading(source=SOURCE, show_log=False)
r = Retail()



df = q.history(
    start="2026-01-01",
    end="2026-05-20",
    interval="1D"
)

# MAs
df.ta.sma(length=10, append=True)
df.ta.sma(length=20, append=True)
df.ta.sma(length=50, append=True)

# RSI & MACD
df.ta.rsi(length=14, append=True)
df.ta.macd(fast=12, slow=26, signal=9, append=True)

# Bollinger Bands
df.ta.bbands(length=20, append=True)

# 3. Trích xuất dữ liệu phiên mới nhất (dòng cuối cùng của DataFrame)
latest = df.iloc[-1]

report = {
        "symbol": SYMBOL,
        "price_action": {
            "close": float(latest['close']),
            "open": float(latest['open']),
            "high": float(latest['high']),
            "low": float(latest['low']),
            "volume_current": int(latest['volume']),
            "volume_ma20": float(df['volume'].rolling(20).mean().iloc[-1])
        },
        "momentum_trend": {
            "ma10": float(latest['SMA_10']),
            "ma20": float(latest['SMA_20']),
            "ma50": float(latest['SMA_50']),
            "rsi_14": float(latest['RSI_14']),
            "macd": {
                "value": float(latest['MACD_12_26_9']),
                "signal": float(latest['MACDs_12_26_9']),
                "histogram": float(latest['MACDh_12_26_9'])
            }
        }
    }

p(report)