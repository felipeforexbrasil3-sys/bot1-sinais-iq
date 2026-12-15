
import os
import time
import requests

TELEGRAM_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
API_KEY = os.environ["SIGNAL_API_KEY"]

SYMBOL = "EUR/USD"
INTERVAL = "5min"

def enviar_telegram(mensagem):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": mensagem
    }, timeout=20)

def analisar():
    url = "https://api.twelvedata.com/time_series"
    params = {
        "symbol": SYMBOL,
        "interval": INTERVAL,
        "outputsize": 6,
        "apikey": API_KEY
    }

    resposta = requests.get(url, params=params, timeout=20)
    dados = resposta.json()

    if "values" not in dados:
        print("Erro na API:", dados)
        return

    velas = dados["values"]

    if len(velas) < 5:
        return

    fechamentos = [float(v["close"]) for v in velas[:5]]
    aberturas = [float(v["open"]) for v in velas[:5]]

    altas = sum(c > a for c, a in zip(fechamentos, aberturas))
    baixas = sum(c < a for c, a in zip(fechamentos, aberturas))

    if altas >= 4:
        enviar_telegram("📉 EUR/USD OTC - POSSÍVEL VENDA")
    elif baixas >= 4:
        enviar_telegram("📈 EUR/USD OTC - POSSÍVEL COMPRA")

while True:
    try:
        analisar()
    except Exception as erro:
        print("Erro:", erro)

    time.sleep(300)
    
