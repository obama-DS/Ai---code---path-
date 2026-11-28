# API Reference

Base URL: `http://localhost:5000`

---

## Core

### `GET /`
Returns API info.

### `GET /api/health`
```json
{ "status": "ok" }
```

---

## Auth — `/api/auth`

### `POST /api/auth/register`
**Body:**
```json
{ "username": "alex", "email": "alex@example.com", "password": "secret123", "first_name": "Alex" }
```
**Returns:** `201` `{ "token": "...", "user": {...} }`

### `POST /api/auth/login`
**Body:** `{ "email": "you@example.com or username", "password": "..." }`
The `email` field also accepts a username.
**Returns:** `200` `{ "token": "...", "user": {...} }`

### `GET /api/auth/me`
Requires `Authorization: Bearer <token>`
**Returns:** `200` `{ "user": {...} }`

### `POST /api/auth/logout`
Requires auth. Client discards token.

---

## Judge — `/api/judge`

### `POST /api/judge`
**Body:**
```json
{
  "language":    "python",
  "code":        "def hello(): pass",
  "personality": "friendly"
}
```
**Returns:** `200`
```json
{
  "overall_score": 82,
  "scores": {
    "quality": 8, "readability": 9, "security": 10,
    "performance": 7, "maintainability": 8, "bug_risk": 7
  },
  "bugs":            [ { "title": "...", "description": "...", "severity": "high", "line": 3 } ],
  "security_issues": [],
  "suggestions":     ["Use descriptive names."],
  "verdict":         "Not bad at all.",
  "judgment_id":     42
}
```

Supported languages: `python`, `javascript`, `typescript`, `java`, `cpp`, `csharp`, `go`, `rust`, `php`, `ruby`

Personalities: `friendly`, `professional`, `brutal`, `hacker`

---

## History — `/api/history`  *(auth required)*

### `GET /api/history/?page=1&per_page=20&language=python`
Returns paginated list of past judgments.

### `GET /api/history/<id>`
Full judgment detail including code.

### `DELETE /api/history/<id>`
Delete a judgment.

### `POST /api/history/commit`
Called by the auto-commit watcher. Send a JWT when available so the commit and judgment belong to that account; a `user_id` in the body is ignored.
```json
{
  "file_name":      "app.py",
  "commit_hash":    "abc1234...",
  "commit_message": "Auto: app.py",
  "language":       "python",
  "score":          76,
  "judgment_id":    42
}
```

---

## Statistics — `/api/stats`  *(auth required)*

### `GET /api/stats/`
Returns aggregated dashboard data:
```json
{
  "total": 47,
  "average_score": 78,
  "best_score": 96,
  "worst_score": 42,
  "languages": { "python": 30, "javascript": 17 },
  "common_problems": [ { "title": "eval() detected", "count": 5 } ],
  "score_history": [ { "score": 76, "language": "python", "created_at": "..." } ],
  "category_averages": { "quality": 7.8, "security": 9.1, ... }
}
```

---

## GitHub — `/api/github`

### `POST /api/github/analyse`
**Body:** `{ "url": "https://github.com/owner/repo" }`

Analyses public source files and returns repository metadata, per-file scores, language counts, and recurring issues.

---

## Admin — `/api/admin` *(admin JWT required)*

### `GET /api/admin/overview`
Platform-wide totals, language counts, and recent activity.

### `GET /api/admin/users?page=1&per_page=25&q=alex`
Paginated users with judgment counts.

### `DELETE /api/admin/users/<id>`
Delete a non-admin user and their data.

### `POST /api/admin/users/<id>/make-admin`
Promote a user to admin.

### `GET /api/admin/judgments?page=1&per_page=25`
Paginated judgments across all users.
