# J.A.R.V.I.S — Beta

> _"Just A Rather Very Intelligent System"_

A personal AI assistant inspired by the JARVIS from Iron Man — holographic HUD aesthetic, streaming responses, built on Google Gemini. This is the **initial public release** of a project I have been building for a while, with a much more capable version already in development.

![JARVIS Beta](https://img.shields.io/badge/STATUS-BETA-00c8ff?style=for-the-badge&labelColor=000d14&color=00c8ff)
![Python](https://img.shields.io/badge/Python-3.9+-00c8ff?style=for-the-badge&labelColor=000d14)
![Gemini](https://img.shields.io/badge/Gemini-2.0_Flash-00c8ff?style=for-the-badge&labelColor=000d14)

---

## What this is

This beta is the foundation. The goal has always been to build something that feels less like a chat interface and more like an intelligent layer over your daily life — the way JARVIS functioned for Stark. What you see here is the first stable version worth releasing publicly.

The **latest development version** (not yet pushed — still being stabilised) is a different beast entirely:

- Fully **multimodal** — processes images, documents, and audio
- **Speech-to-text and text-to-speech** powered by Claude Opus 4.7
- **Built-in prompt caching** via Claude's caching API for persistent context across sessions
- Currently being tested and iterated using **Google Antigravity** — Google's new agentic dev platform (released Nov 2025), which I've been experimenting with for autonomous testing workflows

This beta runs on Gemini 2.0 Flash and requires your own free API key. The multimodal Claude-powered version will be pushed once it is stable.

---

## What it looks like

- Deep space-black background with an animated holographic blue grid
- Arc reactor orb at the top, pulsing like Tony Stark's chest piece
- Scanline animation, corner HUD brackets, live UTC clock
- Streaming responses character-by-character
- Full markdown rendering in chat (code blocks, headers, lists)
- 6 quick-start suggestion commands on load

---

## Stack

| Layer                  | Technology                                              |
| ---------------------- | ------------------------------------------------------- |
| AI (this release)      | Google Gemini 2.0 Flash (`google-genai`)                |
| AI (next release)      | Claude Opus 4.7 with prompt caching                     |
| Backend                | Flask (Python) with SSE streaming                       |
| Frontend               | Vanilla HTML/CSS/JS — no frameworks, no build step      |
| Testing (next version) | Google Antigravity (agentic dev platform, experimental) |
| Fonts                  | Orbitron + Share Tech Mono                              |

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
# Edit .env and add: GEMINI_API_KEY=your_key_here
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

| Feature                                           | Status     |
| ------------------------------------------------- | ---------- |
| Holographic HUD UI + streaming chat               | ✅ Done    |
| Gemini 2.0 Flash integration                      | ✅ Done    |
| Markdown rendering + code blocks                  | ✅ Done    |
| SSE streaming responses                           | ✅ Done    |
| Multimodal input (image, doc, audio)              | ✅ Done    |
| Speech-to-text / text-to-speech (Claude Opus 4.7) | ✅ Done    |
| Prompt caching + persistent memory                | 🔧 In dev  |
| Tool use — web search, calendar                   | 🔜 Planned |
| Mobile app (React Native)                         | 🔜 Planned |

---

## Why Claude?

Claude Opus 4.7's prompt caching API makes it possible to maintain a persistent, evolving memory of the user across sessions without re-sending the full context every time — which is exactly what a system like JARVIS needs. Combined with its multimodal capabilities, it is the right foundation for where this project is going. But alot of the changes are ongoing and not included in this release. The code pushed to this repository is the initial beta J.A.R.V.I.S that was made by me 3 months ago. Latest version is not stable

---

## License

MIT — built by [Shafay Iqbal](https://linkedin.com/in/shafayiqbal)
