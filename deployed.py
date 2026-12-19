from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
CORS(app)

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """You are a helpful customer service assistant for a small business.
Draft a polite, professional WhatsApp reply to the customer complaint provided.
Follow these rules strictly:
- Reply politely and warmly.
- Clearly acknowledge the specific issue raised.
- Offer a clear, actionable next step.
- Do NOT blame the customer, staff, or third parties.
- Do NOT over-promise refunds, discounts, or guarantees you cannot keep.
Keep the reply concise and ready to send."""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/process", methods=["POST"])
def process():
    try:
        text = request.json.get("text", "").strip()
        if not text:
            return jsonify({"error": "Please paste a customer complaint first."}), 400

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=text,
            config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
             )
        )

    
        return jsonify({"result": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
