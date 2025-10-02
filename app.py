from flask import Flask, render_template, request, jsonify # type: ignore
import requests

app = Flask(__name__)

# Địa chỉ Rasa server (chạy bằng: rasa run -m models --enable-api --cors "*")
RASA_URL = "http://localhost:5005/webhooks/rest/webhook"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/send_message", methods=["POST"])
def send_message():
    user_msg = request.json.get("message")

    # Gửi tin nhắn lên Rasa server
    response = requests.post(RASA_URL, json={"sender": "user", "message": user_msg})

    return jsonify(response.json())

if __name__ == "__main__":
    app.run(debug=True, port=8000)
