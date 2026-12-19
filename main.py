import urllib.request
import json
import time
import os
from datetime import datetime

TOKEN = "9267846212:AAHgMgNaQdJz1JyBX7UvGV7oG18IjXmWqq8"
CHAT_ID = "-1005646623911"
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

def kirim_telegram(pesan):
    try:
        data = json.dumps({"chat_id": CHAT_ID, "text": pesan}).encode()
        req = urllib.request.Request(BASE_URL + "/sendMessage", data=data, headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=10)
    except Exception as e:
        print("Gagal kirim:", e)

def get_candles():
    url = "https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1m&limit=100"
    with urllib.request.urlopen(url, timeout=10) as r:
        data = json.loads(r.read())
    return [float(c[4]) for c in data]

def hitung_r
