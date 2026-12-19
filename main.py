import requests, time
from datetime import datetime

# === ISI 2 IKI TOK, LIYANE OJO DIUBAH ===
TOKEN = "9267846212:AAHJYfb17LKOkHKiGx9TMbrmIc9Q2AEC0Bc"
CHAT_ID = "-1005646623911"
# ==========================================

def kirim(pesan):
    try:
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        requests.post(url, data={"chat_id": CHAT_ID, "text": pesan}, timeout=10)
    except:
        pass

def get_harga():
    r = requests.get("https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1m&limit=100", timeout=10).json()
    return [float(x[4]) for x in r]

def hitung_rsi(data):
    naik = turun = 0
    for i in range(1, 15):
        d = data[-15+i] - data[-15+i-1]
        if d > 0: naik += d
        else: turun += -d
    if turun == 0: return 100
    rs = (naik/14) / (turun/14)
    return 100 - (100/(1+rs))

print("BOT JALAN - Nunggu sinyal...", flush=True)

while True:
    try:
        closes = get_harga()
        harga = closes[-1]
        rsi = hitung_rsi(closes)
        ema50 = sum(closes[-50:]) / 50

        print(f"{datetime.now().strftime('%H:%M:%S')} | Harga: {harga} | RSI: {rsi:.1f} | EMA: {ema50:.1f}", flush=True)

        sinyal = ""
        if rsi < 30 and harga > ema50:
            sinyal = "BUY / CALL 🟢"
        elif rsi > 70 and harga < ema50:
            sinyal = "PUT / SELL 🔴"

        if sinyal != "":
            kirim(f"🔥 SINYAL BARU\n\n{sinyal}\nHarga Masuk: {harga}\nRSI: {rsi:.1f}\nJam: {datetime.now().strftime('%H:%M')}\nTarget: 1 Menit")
            print("Sinyal dikirim, nunggu hasil 60 detik...", flush=True)

            time.sleep(60)
            harga_akhir = get_harga()[-1]

            menang = False
            if "BUY" in sinyal and harga_akhir > harga:
                menang = True
            if "PUT" in sinyal and harga_akhir < harga:
                menang = True

            if menang:
                kirim(f"✅ HASIL: WIN\n\n{sinyal}\nMasuk: {harga}\nKeluar: {harga_akhir}\nProfit +")
            else:
                kirim(f"❌ HASIL: LOSS\n\n{sinyal}\nMasuk: {harga}\nKeluar: {harga_akhir}\nTetap semangat!")

            time.sleep(60)

        time.sleep(10)

    except Exception as e:
        print("Error:", e, flush=True)
        time.sleep(10)
