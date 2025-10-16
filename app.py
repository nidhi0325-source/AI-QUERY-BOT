import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from openai import OpenAI
from conversation_manager import ConversationManager

# Load environment variables
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)
chat = ConversationManager()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_message = request.json.get("message")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    chat.add_message("user", user_message)

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=chat.get_conversation()
        )

        bot_reply = response.choices[0].message.content.strip()
        chat.add_message("assistant", bot_reply)

        return jsonify({"reply": bot_reply})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/reset", methods=["POST"])
def reset():
    chat.clear_history()
    return jsonify({"message": "Chat has been reset!"})

if __name__ == "__main__":
    app.run(debug=True)
