from flask import Flask, request
import requests

app = Flask(__name__)

BOT_TOKEN = "8671928767:AAEx9_umqb2T06QmCOYWG9XcS-9dghgjac0"
CHAT_ID = "1376208601"

def send_to_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": text
    })

@app.route('/sms', methods=['POST'])
def sms():
    data = request.json
    message = data.get("message", "No message")
    sender = data.get("from", "Unknown")

    text = f"📩 SMS keldi:\n\n📞 {sender}\n💬 {message}"
    send_to_telegram(text)

    return "OK"

app.run(host="0.0.0.0", port=10000)
