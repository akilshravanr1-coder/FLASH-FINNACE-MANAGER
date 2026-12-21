"""Nova — FastAPI backend.

Serves the single-file app at ``/`` and exposes a small REST API with
server-side SQLite backup of the app state.

Run:
    .venv/bin/uvicorn server:app --host 0.0.0.0 --port 8080

Endpoints:
    GET    /              the app (single HTML file)
    GET    /api/health    liveness + whether a backup exists
    GET    /api/state     restore the saved state (404 if none)
    PUT    /api/state     save/replace the state backup
    DELETE /api/state     delete the state backup
    GET    /api/stats     summary numbers computed from the backup
    GET    /api/transactions  transactions from the backup
"""
import json
import os
import sqlite3
import threading
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse

BASE_DIR = Path(__file__).resolve().parent
HTML_FILE = BASE_DIR / "index.html"
DB_PATH = Path(os.environ.get("FFM_DB", BASE_DIR / "flashfm_state.db"))
VERSION = "1.0.0"

app = FastAPI(title="Nova API", version=VERSION)

_lock = threading.Lock()


def _connect():
    conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    # Self-heal: the file may have been removed while the server was running.
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS state (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )
    return conn


@contextmanager
def _db():
    """Serialize access and always commit/close."""
    with _lock:
        conn = _connect()
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()


def _init_db():
    with _db() as conn:
        pass  # schema is created lazily in _connect()


_init_db()


def _now():
    return datetime.now(timezone.utc).isoformat()


def _get_row(key):
    with _db() as conn:
        return conn.execute(
            "SELECT value, updated_at FROM state WHERE key = ?", (key,)
        ).fetchone()


def _state_dict():
    row = _get_row("app_state")
    if row is None:
        return None
    try:
        return json.loads(row["value"])
    except json.JSONDecodeError:
        return None


@app.get("/", include_in_schema=False)
def index():
    if not HTML_FILE.exists():
        raise HTTPException(404, "App HTML not found")
    return FileResponse(HTML_FILE, media_type="text/html")


@app.get("/api/health")
def health():
    row = _get_row("app_state")
    return {
        "status": "ok",
        "time": _now(),
        "version": VERSION,
        "has_state": row is not None,
        "state_updated_at": row["updated_at"] if row else None,
    }


@app.put("/api/state")
async def put_state(request: Request):
    try:
        data = await request.json()
    except Exception:
        raise HTTPException(422, "Body must be valid JSON")
    if not isinstance(data, dict):
        raise HTTPException(422, "Body must be a JSON object")
    if not isinstance(data.get("transactions"), list):
        raise HTTPException(422, "State must include a 'transactions' array")
    for key in ("transactions", "dailySavings", "budgets", "goals", "subscriptions", "debts"):
        if key in data and not isinstance(data[key], list):
            raise HTTPException(422, f"'{key}' must be an array")
        if isinstance(data.get(key), list) and not all(isinstance(x, dict) for x in data[key]):
            raise HTTPException(422, f"every '{key}' entry must be a JSON object")
    if "settings" in data and not isinstance(data["settings"], dict):
        raise HTTPException(422, "'settings' must be a JSON object")
    with _db() as conn:
        conn.execute(
            "INSERT INTO state (key, value, updated_at) VALUES (?, ?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value, "
            "updated_at = excluded.updated_at",
            ("app_state", json.dumps(data), _now()),
        )
    return {"ok": True, "updated_at": _now()}


@app.get("/api/state")
def get_state():
    row = _get_row("app_state")
    if row is None:
        raise HTTPException(404, "No state saved yet")
    try:
        return json.loads(row["value"])
    except json.JSONDecodeError:
        raise HTTPException(500, "Stored state is corrupt")


@app.delete("/api/state")
def delete_state():
    with _db() as conn:
        cur = conn.execute("DELETE FROM state WHERE key = ?", ("app_state",))
    return {"ok": True, "deleted": cur.rowcount > 0}


@app.get("/api/stats")
def stats():
    state = _state_dict()
    if state is None:
        return {"has_state": False, "transactions": 0, "income": 0.0, "expense": 0.0}
    txs = state.get("transactions") or []
    income = 0.0
    expense = 0.0
    for t in txs:
        try:
            amount = float(t.get("amount") or 0)
        except (TypeError, ValueError):
            continue
        if t.get("type") == "income":
            income += amount
        else:
            expense += amount
    return {
        "has_state": True,
        "transactions": len(txs),
        "income": round(income, 2),
        "expense": round(expense, 2),
        "balance": round(income - expense, 2),
        "budgets": len(state.get("budgets") or []),
        "goals": len(state.get("goals") or []),
        "subscriptions": len(state.get("subscriptions") or []),
        "daily_savings": len(state.get("dailySavings") or []),
    }


@app.get("/api/transactions")
def transactions():
    state = _state_dict() or {}
    return {"transactions": state.get("transactions") or []}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8080)
