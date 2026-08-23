from flask import Flask, send_from_directory, request, jsonify
import requests

app = Flask(__name__)

# Токени боти худро ин ҷо гузор
TOKEN = "8898071619:AAFpw1TX9L5zX2aKc2RkW1ewu__QOTYgirs"

# CHAT_ID-и ту
CHAT_ID = "7127134984"


# =========================
# САҲИФАИ INDEX.HTML
# =========================

@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# =========================
# ФИРИСТОДАНИ АКС БА TELEGRAM
# =========================

@app.route("/send-photo", methods=["POST"])
def send_photo():

    if "photo" not in request.files:
        return jsonify({
            "success": False,
            "message": "Акс ёфт нашуд"
        }), 400

    photo = request.files["photo"]

    telegram_url = (
        f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
    )

    try:

        response = requests.post(
            telegram_url,

            data={
                "chat_id": CHAT_ID,
                "caption": "📸 Акс аз Photo Prank TJ"
            },

            files={
                "photo": (
                    photo.filename,
                    photo.stream,
                    photo.mimetype
                )
            },

            timeout=60
        )

        if response.ok:

            print("✅ Акс ба Telegram фиристода шуд!")

            return jsonify({
                "success": True,
                "message": "Акс фиристода шуд"
            })

        print("❌ Telegram хато дод:")
        print(response.text)

        return jsonify({
            "success": False,
            "message": "Telegram хато дод"
        }), 500

    except Exception as error:

        print("❌ Хато:")
        print(error)

        return jsonify({
            "success": False,
            "message": "Пайвастшавӣ ба Telegram нашуд"
        }), 500


# =========================
# START
# =========================

if __name__ == "__main__":

    print("📸 Photo Prank TJ Server фаъол шуд!")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )