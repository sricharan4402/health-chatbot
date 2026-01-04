from flask import Flask, request, jsonify
from flask_cors import CORS
from chatbot import get_response

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Backend running with chatbot module"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    reply = get_response(message)

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
