from flask import Flask, request, jsonify, render_template
from google import genai
from dotenv import load_dotenv
import os

# Load variables from .env into the environment
load_dotenv()

# Create the Flask app
app = Flask(__name__)

# Create the Gemini client using our API key
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# This route serves our chat webpage
@app.route("/")
def home():
    return render_template("index.html")

# This route receives messages from the browser and talks to Gemini
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message
    )

    return jsonify({"reply": response.text})

if __name__ == "__main__":
    app.run(debug=True)