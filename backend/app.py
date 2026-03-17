
from flask import Flask, request, jsonify
from flask_cors import CORS
from modules.notifications import get_notification

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "NeuroPlan AI Ultimate Running"

@app.route("/notify", methods=["POST"])
def notify():
    data = request.json
    hour = data.get("hour", 0)
    message = get_notification(hour)
    return jsonify({"message": message})

if __name__ == "__main__":
    app.run(debug=True)
