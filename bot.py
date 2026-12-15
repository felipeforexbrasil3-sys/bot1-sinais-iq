import os
import requests

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

resposta = requests.post(
    url,
    data={
        "chat_id": CHAT_ID,
        "text": "✅ TESTE OK! Bot 1 conectado ao Telegram."
    },
    timeout=20
)

print(resposta.text)
resposta.raise_for_status()
