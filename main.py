import urllib.request
import json
import time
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
    gains=[]; losses=[]
    for i in range(1, len(prices)):
        diff=prices[i]-prices[i-1]
        if diff>0: gains.append(diff); losses.append(0)
        else: gains.append(0); losses.append(abs(diff))
    avg_gain=sum(gains[-period:])/period
    avg_loss=sum(losses[-period:])/period
    if avg_loss==0: return 100
    rs=avg_gain/avg_loss
    return 100-(100/(1+rs))
kirim_telegram("🤖 Robot MODE 1 MENIT AKTIF - Railway ON!")
while True:
    try:
        harga=get_candles(); rsi=hitung_rsi(harga); harga_now=harga[-1]
        print(f"Harga: {harga_now} | RSI: {rsi:.1f}", flush=True)
        if rsi<30:
            kirim_telegram(f"🟢 BUY / CALL\nHarga: {harga_now}\nRSI: {rsi:.1f}"); time.sleep(120)
        elif rsi>70:
            kirim_telegram(f"🔴 PUT / SELL\nHarga: {harga_now}\nRSI: {rsi:.1f}"); time.sleep(120)
        time.sleep(60)
    except Exception as e:
        print(f"Error: {e}", flush=True); time.sleep(10)
