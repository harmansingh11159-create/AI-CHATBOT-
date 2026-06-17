from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Create Gemini client
client = genai.Client(api_key=api_key)

# Create Flask app
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()

        if not data:
            return jsonify({"response": "No message received"}), 400

        user_message = data.get("message")

        if not user_message:
            return jsonify({"response": "Please enter a message"}), 400

        prompt = f"""
You are a helpful AI assistant.

Instructions:
- Give clear and well-structured answers.
- Use bullet points where appropriate.
- Put code inside code blocks.
- Explain concepts simply.
- Make responses easy to read like ChatGPT.

User Question:
{user_message}
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return jsonify({
            "response": response.text
        })

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({
            "response": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)