from flask import Flask, request, jsonify
import requests

app = Flask(_name_)

BOT_TOKEN = "8085171246:AAEamRMnmiIPp4UOQEJuemJqc1MZgAkil3w"
CHAT_ID = "6128779565"

@app.route("/")
def home():
    return open("index.html").read()

@app.route("/send", methods=["POST"])
def send():
    data = request.get_json()
    ip = request.remote_addr
    message = (
        f"📢 New Visitor Detected!
"
        f"IP: {ip}
"
        f"Device: {data.get('device')}
"
        f"OS: {data.get('os')}
"
        f"Browser: {data.get('browser')}
"
        f"Platform: {data.get('platform')}
"
        f"User Agent: {data.get('userAgent')}"
    )

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, json=payload)
    return jsonify({"status": "Message sent"})


if _name_ == "_main_":
    app.run(debug=True, port=5000)