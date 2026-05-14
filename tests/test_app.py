"""
tests/test_app.py — Unit tests for JARVIS backend.
Run with: pytest tests/ -v
No API calls required.
"""

import sys, os, types, json
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

# ── Stub google.genai before importing app ────────────────────────────────────
genai_stub = types.ModuleType("google.genai")

class FakeClient:
    def __init__(self, api_key=""): pass
    class models:
        @staticmethod
        def generate_content_stream(model, contents, config=None):
            class FakeChunk:
                text = "Good day, sir. Systems nominal."
            return iter([FakeChunk()])

genai_stub.Client = FakeClient
google_stub = types.ModuleType("google")
google_stub.genai = genai_stub
sys.modules["google"] = google_stub
sys.modules["google.genai"] = genai_stub

os.environ["GEMINI_API_KEY"] = "test-key-stub"

import app as jarvis_app

client = jarvis_app.app.test_client()
jarvis_app.app.config["TESTING"] = True


# ─────────────────────────────────────────────────────────────────────────────
# Health endpoint
# ─────────────────────────────────────────────────────────────────────────────

def test_health_returns_200():
    r = client.get("/api/health")
    assert r.status_code == 200

def test_health_json_keys():
    r = client.get("/api/health")
    d = r.get_json()
    assert "status" in d
    assert "model"  in d
    assert "key_configured" in d

def test_health_status_online():
    r = client.get("/api/health")
    assert r.get_json()["status"] == "online"

def test_health_model_name():
    r = client.get("/api/health")
    assert "gemini" in r.get_json()["model"].lower()


# ─────────────────────────────────────────────────────────────────────────────
# Index route
# ─────────────────────────────────────────────────────────────────────────────

def test_index_returns_200():
    r = client.get("/")
    assert r.status_code == 200

def test_index_contains_jarvis():
    r = client.get("/")
    assert b"JARVIS" in r.data or b"jarvis" in r.data.lower()


# ─────────────────────────────────────────────────────────────────────────────
# Chat endpoint — validation
# ─────────────────────────────────────────────────────────────────────────────

def test_chat_missing_body_400():
    r = client.post("/api/chat", content_type="application/json", data="{}")
    assert r.status_code == 400

def test_chat_empty_message_400():
    r = client.post("/api/chat",
                    content_type="application/json",
                    data=json.dumps({"message": "   "}))
    assert r.status_code == 400

def test_chat_no_json_400():
    r = client.post("/api/chat", data="not json", content_type="text/plain")
    assert r.status_code == 400


# ─────────────────────────────────────────────────────────────────────────────
# Utility: build_gemini_contents
# ─────────────────────────────────────────────────────────────────────────────

def test_build_contents_empty_history():
    result = jarvis_app.build_gemini_contents([])
    assert result == []

def test_build_contents_roles():
    history = [
        {"role": "user",      "content": "hello"},
        {"role": "assistant", "content": "hi there"},
        {"role": "user",      "content": "how are you"},
    ]
    result = jarvis_app.build_gemini_contents(history)
    assert result[0]["role"] == "user"
    assert result[1]["role"] == "model"
    assert result[2]["role"] == "user"

def test_build_contents_text_preserved():
    history = [{"role": "user", "content": "test message"}]
    result = jarvis_app.build_gemini_contents(history)
    assert result[0]["parts"][0]["text"] == "test message"
