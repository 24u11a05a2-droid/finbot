import os
import time
import re
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

app = Flask(__name__, static_folder="static")
CORS(app)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json
    user_msg = data.get("message", "")
    context = data.get("context", "")

    prompt = (
        "You are FinBot, a friendly personal finance advisor. "
        "Give clear, actionable advice using bullet points. Keep it concise.\n\n"
    )
    if context:
        prompt += f"User's financial data:\n{context}\n\n"
    prompt += f"User: {user_msg}"

    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.3-70b-versatile",
        )
        return jsonify({"reply": response.choices[0].message.content})
    except Exception as e:
        error_str = str(e)
        # If rate limited
        if "429" in error_str:
            return jsonify({
                "reply": "⏳ The Groq API is rate-limited right now. Please wait a moment and try again."
            })
        else:
            return jsonify({"reply": f"Error: {error_str}"}), 500

if __name__ == "__main__":
    app.run(debug=False, port=5000)
