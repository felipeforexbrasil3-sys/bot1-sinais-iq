import os
import requests

TELEGRAM_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
API_KEY = os.environ["SIGNAL_API_KEY"]

def enviar_telegram(mensagem):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    resposta = requests.post(
        url,
        data={"chat_id": CHAT_ID, "text": mensagem},
        timeout=20
    )
    resposta.raise_for_status()
    print("Mensagem enviada ao Telegram.")

def analisar():
    url = "https://api.twelvedata.com/time_series"
    params = {
        "symbol": "EUR/USD",
        "interval": "5min",
        "outputsize": 5,
        "apikey": API_KEY
    }

    resposta = requests.get(url, params=params, timeout=20)
    resposta.raise_for_status()
    dados = resposta.json()

    if "values" not in dados:
        print("Erro da API:", dados)
        return

    velas = dados["values"]

    if len(velas) < 5:
        print("Dados insuficientes.")
        return

    altas = sum(
        float(v["close"]) > float(v["open"])
        for v in velas[:5]
    )
    baixas = sum(
        float(v["close"]) < float(v["open"])
        for v in velas[:5]
    )

    if altas >= 4:
        enviar_telegram("📉 EUR/USD - POSSÍVEL VENDA")
    elif baixas >= 4:
        enviar_telegram("📈 EUR/USD - POSSÍVEL COMPRA")
    else:
        print("Nenhum sinal nesta análise.")

try:
    analisar()
except Exception as erro:
    print("Erro na análise:", erro)
    raise
