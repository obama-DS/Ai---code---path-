# Development Guide

## Prerequisites

- Python 3.11+
- Node.js 18+
- Git

---

## Setup

### 1. Clone & enter

```powershell
git clone <repo-url>
cd AI-Code-Judge
```

### 2. Python environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Node dependencies

```powershell
npm install
```

### 4. Environment variables

```powershell
Copy-Item .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

---

## Run the backend

```powershell
python backend/app.py
```

Run this command from the `AI-Code-Judge` project folder. The Flask server
serves both the API and frontend at `http://127.0.0.1:5000`.

The SQLite database is created automatically at `database/judge.db`.

On Windows, you can start the backend by opening `start.bat` from the project
folder. Then open `http://127.0.0.1:5000/` in your browser.

If you open `frontend/index.html` directly or use a separate static server, the
Flask backend must still be running for login, registration, and API features.

---

## Run the auto-commit watcher

```powershell
node auto-commit/watcher.js
```

Or point it at a specific project:

```powershell
node auto-commit/watcher.js C:\Projects\my-project
```

If you want watched judgments to appear in your account history, copy your JWT from the browser after logging in and set `AICJ_API_TOKEN` in `.env`. The watcher also honours `API_BASE` if the backend runs on a different port.

For a non-default backend port, set `window.AICJ_API_BASE` in the page before `main.js` loads:

```html
<script>window.AICJ_API_BASE = 'http://127.0.0.1:5099';</script>
```

---

## Run tests

```powershell
pytest
```

Expected output: all tests pass. Tests use an in-memory SQLite database and do not call the real AI API.

---

## AI Configuration

Set `AI_PROVIDER` in `.env`:

| Provider   | Key needed        | Notes                        |
|------------|-------------------|------------------------------|
| `openai`   | `OPENAI_API_KEY`  | Default. Uses `gpt-4o-mini`. |
| `anthropic`| `ANTHROPIC_API_KEY` | Uses Claude Haiku by default.|

If no key is set, the app falls back to static scoring (fully functional, no AI cost).

---

## Project structure

```
AI-Code-Judge/
├── backend/          Flask API
│   ├── app.py        Application factory
│   ├── config.py     Configuration
│   ├── models/       SQLAlchemy models
│   ├── routes/       API blueprints
│   ├── services/     Business logic
│   └── utils/        Helpers
├── ai/               AI integration layer
├── auto-commit/      Node.js file watcher
├── database/         DB init + schema reference
├── frontend/         Static HTML/CSS/JS UI
├── tests/            Pytest suite
└── docs/             Documentation
```
