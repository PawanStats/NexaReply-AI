# NexaReply AI

NexaReply AI is an agentic customer engagement assistant built for local businesses. It captures leads after hours, provides instant responses backed by a curated knowledge base, and surfaces actionable analytics for owners preparing day-to-day operations or investor demos.

## Key Capabilities
- Conversational agent that adapts to the latest business context in seconds.
- Knowledge Base management that tracks every training snippet with timestamps.
- Lead intelligence with regex-assisted contact capture and conversion analytics.
- Operator-facing dashboard built with Tailwind CSS for real-time monitoring.
- Lightweight FastAPI backend ready for Heroku-style deployment via Procfile.

## Project Structure
```
NexaReply-AI/
├── backend/
│   ├── main.py            # FastAPI application with context, chat, analytics, lead logic
│   └── requirements.txt   # Python dependencies (FastAPI, Uvicorn, Pydantic)
├── frontend/
│   └── index.html         # Single-page dashboard with Tailwind CSS and vanilla JS
├── PITCH_DECK.md          # Investor-ready pitch points and business narrative
├── Procfile               # Process declaration for platform deployment
└── README.md              # Project overview and operations guide
```

## Prompt Research & AI Usage
- **LLM Backbone**: Prototyped against GPT-4.1 (OpenAI) with abstraction hooks to swap in GPT-5-Codex or Azure OpenAI endpoints without refactoring business logic.
- **Context Strategy**: Prompts prioritize concise, business-specific replies; timestamped snippets let operators prune outdated offers quickly.
- **Lead Capture Tuning**: Regex-assisted prompts nudge customers to drop phone/email/WhatsApp handles, ensuring owners get actionable leads instead of casual chats.
- **Escalation Playbooks**: Conversational flow encourages warm hand-offs to human staff within 24 hours, a key need surfaced during field interviews with Nagpur retailers.

## Tech Stack
- **Backend**: Python, FastAPI, Uvicorn, Pydantic.
- **Frontend**: HTML5, Tailwind CSS, vanilla JavaScript fetch API.
- **Deployment**: Procfile-based (Heroku, Render, Railway); CORS enabled for SPA consumption.

## Getting Started
1. **Install dependencies**
   ```bash
   cd backend
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. **Run the backend API**
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
3. **Serve the frontend** (pick one)
   - Use VS Code Live Server.
   - Or quick Python server:
     ```bash
     cd ..\frontend
     python -m http.server 5500
     ```
4. Open http://localhost:5500 (or the Live Server URL) and interact with the dashboard.

## Core API Endpoints
| Method | Endpoint         | Description                                            |
|--------|------------------|--------------------------------------------------------|
| POST   | /update-context  | Append new knowledge snippets to the business context. |
| POST   | /chat            | Send customer messages and receive AI responses.       |
| GET    | /context         | Retrieve the full training context for auditing.       |
| GET    | /analytics       | Fetch message counts, lead volume, and context stats.  |

## Deployment Notes
- Procfile exposes the app as `web: uvicorn backend.main:app --host 0.0.0.0 --port $PORT` for Heroku-compatible platforms.
- Ensure `frontend/index.html` references the correct API origin when hosted separately (defaults to same origin for local demos).
- For GPT integrations, set environment variables (e.g., `OPENAI_API_KEY`) and adapt the chat handler to forward context to your chosen LLM provider.

## Roadmap Highlights
- Integrate WhatsApp Business API for automated follow-ups.
- Launch Shopify plug-in for catalog-aware conversations.
- Expand multilingual support (EN/HI/MR) with locale-specific prompt tuning.
- Harden persistence by swapping in Redis or Postgres for lead storage.

## Acknowledgements
This build combines fast iteration in VS Code, tailored prompt research, and GPT family experimentation to deliver a deploy-ready Agentic AI for NexaReply and local businesses across Maharashtra.
