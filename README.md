# Call Log (P1)

A small full-stack app that stores phone calls and shows them on a web page.
Built for **FDE training, weeks 1–2**.

You add a call by sending a `POST` request (curl or Postman). The API saves it in Postgres,
and the React page lists every call, newest first.

## Live links

| Part | URL |
|---|---|
| Web page (React, on Vercel) | https://call-logs-kappa.vercel.app |
| API (FastAPI, on Render) | https://call-logs.onrender.com |
| Interactive API docs | https://call-logs.onrender.com/docs |

> The API runs on Render's free plan, which sleeps after ~15 minutes without traffic.
> The first request after a break can take up to a minute; after that it's fast.

## How it works

```
curl / Postman ──POST /calls──▶ ┌─────────────────────┐        ┌──────────────────────┐
                                │ FastAPI + uvicorn   │──SQL──▶│ Postgres on Neon     │
React page ──────GET /calls───▶ │ on Render           │◀───────│ table: calls         │
(on Vercel)  ◀──── JSON ─────── └─────────────────────┘        └──────────────────────┘
```

| Layer | Tech | Hosted on |
|---|---|---|
| Frontend | React + Vite | Vercel |
| Backend | Python 3.12, FastAPI, uvicorn, psycopg, managed with uv | Render (Singapore) |
| Database | PostgreSQL | Neon (Singapore) |

## API

| Method | Path | What it does | Success |
|---|---|---|---|
| `GET` | `/health` | Health check (used by Render) | `200` `{"status": "ok"}` |
| `GET` | `/calls` | List all calls, newest first | `200` + list of calls |
| `POST` | `/calls` | Save a new call | `201` + the saved call |

A request body for `POST /calls` must have a non-empty `caller` and `summary`;
otherwise the API replies `422` and saves nothing.

### Add a call with curl

```bash
curl -i -X POST https://call-logs.onrender.com/calls \
  -H "Content-Type: application/json" \
  -d '{"caller": "Asha", "summary": "Wants a loan for her shop"}'
```

Response (`201 Created`):

```json
{"caller": "Asha", "summary": "Wants a loan for her shop", "id": 1, "created_at": "2026-11-12T06:14:34.705775Z"}
```

### Add a call with Postman

`POST {{baseUrl}}/calls` with a raw JSON body, where `baseUrl` is `https://call-logs.onrender.com`:

![Postman request adding a call](docs/postman-add-call.png)

## Project structure

```
.
├── backend/
│   ├── main.py          # creates the app, CORS, /health; plugs in the routes
│   ├── routes/calls.py  # GET /calls, POST /calls
│   ├── schemas.py       # CallIn (data in) and Call (data out)
│   ├── db.py            # database connection
│   ├── config.py        # reads settings from .env
│   ├── check_db.py      # quick script to test the database connection
│   ├── pyproject.toml   # Python dependencies (uv)
│   └── uv.lock          # exact locked versions
├── frontend/
│   ├── src/App.jsx      # the page: fetches /calls and lists them
│   └── package.json     # JavaScript dependencies (npm)
├── db/schema.sql        # the calls table
├── docs/                # screenshots
└── .env.example         # template for local settings (no secrets)
```

## Run it locally

You need [uv](https://docs.astral.sh/uv/), Node.js, and a Postgres database (a free [Neon](https://neon.tech) project works).

**1. Database:** run [`db/schema.sql`](db/schema.sql) once in your database (e.g. Neon's SQL Editor).

**2. Backend**

```bash
cp .env.example .env            # then put your real DATABASE_URL in .env
cd backend
uv sync
uv run uvicorn main:app --reload
```

The API runs at http://localhost:8000 (docs at http://localhost:8000/docs).

**3. Frontend** (in a second terminal)

```bash
cd frontend
npm install
echo "VITE_API_URL=http://localhost:8000" > .env
npm run dev
```

The page runs at http://localhost:5173.

## Configuration

| Variable | Where | Purpose |
|---|---|---|
| `DATABASE_URL` | backend (`.env` locally, Render settings in production) | Postgres connection string. **Secret: never commit it.** |
| `ALLOWED_ORIGINS` | backend | Comma-separated websites allowed to call the API from a browser (CORS). Defaults to `http://localhost:5173`. |
| `VITE_API_URL` | frontend (`frontend/.env` locally, Vercel settings in production) | Where the page sends its requests. Public, it ends up in the page's JavaScript. |

`.env` files are listed in `.gitignore` and are never pushed to GitHub.

## Deployment settings

**Render (backend):** Root directory `backend` · Build `pip install uv && uv sync --frozen` ·
Start `uv run --frozen uvicorn main:app --host 0.0.0.0 --port $PORT` · Health check `/health` ·
Env vars `DATABASE_URL`, `ALLOWED_ORIGINS`.

**Vercel (frontend):** Root directory `frontend` · Framework preset Vite · Env var `VITE_API_URL`.
