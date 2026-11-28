# INSAREVIUW

An AI-powered coding judge that reviews solutions, explains bugs and security issues, tracks progress, and records coding history with Git.

## Quick start (Windows)

From `AI-Code-Judge/`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
npm install
```

Start the backend:

```powershell
start.bat
```

Then open `frontend/index.html` in your browser. The backend runs at `http://127.0.0.1:5000`.

Optional: start the file watcher in a second terminal:

```powershell
npm run watch
```

## Verify

```powershell
python -m pytest -q
```

Tests use an in-memory SQLite database and never call a real AI provider.

## Documentation

- `AI-Code-Judge/docs/development.md` — setup and configuration
- `AI-Code-Judge/docs/api.md` — REST API reference
- `AI-Code-Judge/docs/postgres-migration.md` — production database notes
