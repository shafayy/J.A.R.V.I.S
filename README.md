# J.A.R.V.I.S — Beta

> *"Just A Rather Very Intelligent System"*

A personal AI assistant inspired by the JARVIS from Iron Man — holographic HUD aesthetic, streaming responses, built on Google Gemini. This is the **beta release** of a larger project in active development toward a fully multimodal assistant with built-in prompt caching.

![JARVIS Beta](https://img.shields.io/badge/STATUS-BETA-00c8ff?style=for-the-badge&labelColor=000d14&color=00c8ff)
![Python](https://img.shields.io/badge/Python-3.9+-00c8ff?style=for-the-badge&labelColor=000d14)
![Gemini](https://img.shields.io/badge/Gemini-2.0_Flash-00c8ff?style=for-the-badge&labelColor=000d14)

---

## What it looks like

- Deep space-black background with an animated holographic blue grid
- Arc reactor orb at the top, pulsing like Tony Stark's chest piece
- Scanline animation, corner HUD brackets, live UTC clock
- Streaming responses character-by-character
- Full markdown rendering in chat (code blocks, headers, lists)
- 6 quick-start suggestion commands

---

## Stack

| Layer | Technology |
|---|---|
| AI | Google Gemini 2.0 Flash (`google-genai`) |
| Backend | Flask (Python) with SSE streaming |
| Frontend | Vanilla HTML/CSS/JS — no frameworks, no build step |
| Fonts | Orbitron + Share Tech Mono |

---

## Quickstart (under 2 minutes)

### 1. Clone
```bash
git clone https://github.com/shafayiqbal/jarvis-beta.git
cd jarvis-beta
```

### 2. Get your free Gemini API key
→ **https://aistudio.google.com/apikey** — sign in with Google, one click, no credit card.

### 3. Install & run
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env: GEMINI_API_KEY=your_key_here
python app.py
```

Open **http://localhost:5000** — that's it.

---

## Project structure

```
jarvis-beta/
├── app.py              # Flask backend + Gemini streaming
├── templates/
│   └── index.html      # Full JARVIS UI (single file, no build step)
├── requirements.txt
├── .env.example
├── .gitignore
└── tests/
    └── test_app.py     # 12 unit tests, no API calls required
```

---

## Running tests

```bash
pytest tests/ -v
```

12 tests — all pass without any API key or network access.

---

## Roadmap

This is **v0.1-β**. The full vision:

- [ ] **Multimodal input** — images, documents, voice
- [ ] **Prompt caching** — persistent memory across sessions
- [ ] **Tool use** — web search, calendar, task management
- [ ] **Voice output** — text-to-speech with JARVIS voice profile
- [ ] **Mobile app** — React Native wrapper

---

## The vision

The goal is to build a genuinely useful personal AI system that feels less like a chat interface and more like an intelligent layer over your daily life — the way JARVIS functioned for Stark. This beta is the foundation.

---

## License

MIT — built by [Shafay Iqbal](https://linkedin.com/in/shafayiqbal)
