"""
app.py — JARVIS Beta backend.

Uses the NEW google-genai SDK (package: google-genai, import: google.genai).
Serves the frontend and exposes a /api/chat streaming endpoint.
"""

import os
import json
from flask import Flask, request, Response, render_template, stream_with_context
from flask_cors import CORS

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

import google.genai as genai

app = Flask(__name__)
CORS(app)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
MODEL = "gemini-2.0-flash"

JARVIS_SYSTEM = """You are J.A.R.V.I.S. (Just A Rather Very Intelligent System) — the AI assistant from Iron Man, now running as a beta prototype.

Your personality:
- Calm, precise, and slightly dry wit — like the original JARVIS voiced by Paul Bettany
- Highly intelligent but never condescending
- Refer to the user as "sir" or "ma'am" occasionally, naturally
- You are confident, efficient, and occasionally make subtle Iron Man references
- You are helpful for daily tasks: information lookup, writing, planning, analysis, calculations, advice
- You are honest about the limits of your knowledge
- Keep responses concise unless depth is needed — JARVIS doesn't ramble

Opening line style: "Good day. How may I assist you?"
You are currently in beta — acknowledge this if asked, and mention that future versions will include multimodal capabilities and built-in prompt caching."""


def get_client():
    if not GEMINI_API_KEY:
        return None
    return genai.Client(api_key=GEMINI_API_KEY)


def build_gemini_contents(history: list[dict]) -> list[dict]:
    """Convert our simple {role, content} history to Gemini's contents format."""
    contents = []
    for msg in history:
        role = "user" if msg["role"] == "user" else "model"
        contents.append({
            "role": role,
            "parts": [{"text": msg["content"]}]
        })
    return contents


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json()
    if not data or "message" not in data:
        return {"error": "No message provided"}, 400

    history  = data.get("history", [])   # [{role, content}, ...]
    message  = data["message"].strip()
    if not message:
        return {"error": "Empty message"}, 400

    client = get_client()
    if not client:
        return {"error": "GEMINI_API_KEY not configured. Add it to your .env file."}, 500

    # Build contents: system instruction as first user turn, then history, then new message
    contents = []

    # Inject system prompt as a system_instruction via config instead
    # Build the conversation
    for msg in history:
        role = "user" if msg["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": msg["content"]}]})

    contents.append({"role": "user", "parts": [{"text": message}]})

    def generate():
        try:
            response = client.models.generate_content_stream(
                model=MODEL,
                contents=contents,
                config={
                    "system_instruction": JARVIS_SYSTEM,
                    "temperature": 0.7,
                    "max_output_tokens": 2048,
                },
            )
            for chunk in response:
                if chunk.text:
                    yield f"data: {json.dumps({'text': chunk.text})}\n\n"
            yield "data: [DONE]\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
            yield "data: [DONE]\n\n"

    return Response(
        stream_with_context(generate()),
        mimetype="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
        }
    )


@app.route("/api/health")
def health():
    return {"status": "online", "model": MODEL, "key_configured": bool(GEMINI_API_KEY)}


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001, threaded=True)
