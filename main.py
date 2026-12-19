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

def hitung_rsi(prices, period=14):
    gains = []
    losses = []
    for i in range(1, len(prices)):
        diff = prices[i] - prices[i-1]
        if diff > 0:
            gains.append(diff)
            losses.append(0)
        else:
            gains.append(0)
            losses.append(abs(diff))
    avg_gain = sum(gains[-period:]) / period
    avg_loss = sum(losses[-period:]) / period
    if avg_loss == 0:
        return 100
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def hitung_ema(prices, period=50):
    k = 2 / (period + 1)
    ema = prices[0]
    for p in prices[1:]:
        ema = p * k + ema * (1 - k)
    return ema

kirim_telegram("🤖 Robot V2 AKTIF - Wes enek Filter Trend!")

sudah_kirim = ""
while True:
    try:
        harga = get_candles()
        rsi = hitung_rsi(harga)
        ema50 = hitung_ema(harga, 50)
        harga_now = harga[-1]
        jam = datetime.now().strftime("%H:%M")
        print(f"{jam} | Harga: {harga_now:.1f} | EMA50: {ema50:.1f} | RSI: {rsi:.1f}", flush=True)
        sinyal = ""
        if rsi < 30 and harga_now > ema50:
            sinyal = "CALL"
        elif rsi > 70 and harga_now < ema50:
            sinyal = "PUT"
        if sinyal != "" and sinyal != sudah_kirim:
            arah = "🟢 BUY / CALL" if sinyal == "CALL" else "🔴 PUT / SELL"
            kirim_telegram(f"{arah}\nHarga: {harga_now:.1f}\nRSI: {rsi:.1f} | EMA50: {ema50:.1f}\nJam: {jam}\nTrend: {'Munggah' if harga_now > ema50 else 'Mudun'}")
            sudah_kirim = sinyal
        elif sinyal == "":
            sudah_kirim = ""
        time.sleep(60)
    except Exception as e:
        print(f"Error: {e}", flush=True)
        time.sleep(10)
