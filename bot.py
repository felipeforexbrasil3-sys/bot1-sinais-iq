
import os
import json
import urllib.request
import urllib.parse

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def enviar_telegram(mensagem):
    if not TELEGRAM_TOKEN or not CHAT_ID:
        raise RuntimeError("Configure TELEGRAM_TOKEN e TELEGRAM_CHAT_ID")

    url = (
        f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    )

    dados = urllib.parse.urlencode({
        "chat_id": CHAT_ID,
        "text": mensagem
    }).encode()

    requisicao = urllib.request.Request(url, data=dados)

    with urllib.request.urlopen(requisicao, timeout=20) as resposta:
        return json.loads(resposta.read().decode())

if __name__ == "__main__":
    enviar_telegram(
        "BOT 1 INICIADO\n"
        "Ativo: EUR/USD OTC\n"
        "Gráfico: M5\n"
        "Expiração: 5 minutos\n"
        "Conexão com Telegram preparada."
    )
    print("Mensagem enviada ao Telegram.")
  
