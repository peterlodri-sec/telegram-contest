"""SQLite database layer for contest submissions."""

import sqlite3
import threading
from typing import Optional

from .config import DATABASE_PATH

_local = threading.local()


def _get_connection() -> sqlite3.Connection:
    """Get a thread-local database connection."""
    if not hasattr(_local, "conn") or _local.conn is None:
        _local.conn = sqlite3.connect(DATABASE_PATH)
        _local.conn.row_factory = sqlite3.Row
        _local.conn.execute("PRAGMA journal_mode=WAL")
        _local.conn.execute("PRAGMA foreign_keys=ON")
    return _local.conn


def init_db() -> None:
    """Create tables if they don't exist."""
    conn = _get_connection()
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            first_name TEXT,
            last_name TEXT,
            created_at TEXT NOT NULL DEFAULT (datetime('now')),
            is_admin INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(user_id),
            contest_key TEXT NOT NULL,
            description TEXT,
            platform TEXT,
            links TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending'
                CHECK (status IN ('pending', 'verified', 'rejected')),
            view_count INTEGER DEFAULT NULL,
            username_verified INTEGER NOT NULL DEFAULT 0,
            submitted_at TEXT NOT NULL DEFAULT (datetime('now')),
            updated_at TEXT NOT NULL DEFAULT (datetime('now'))
        );

        CREATE TABLE IF NOT EXISTS user_state (
            user_id INTEGER PRIMARY KEY,
            contest_key TEXT,
            step TEXT,
            data TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_submissions_user
            ON submissions(user_id);
        CREATE INDEX IF NOT EXISTS idx_submissions_status
            ON submissions(status);
        CREATE INDEX IF NOT EXISTS idx_submissions_contest
            ON submissions(contest_key);
    """)
    conn.commit()


# ── User helpers ──────────────────────────────────────────────────────────────


def upsert_user(
    user_id: int,
    username: Optional[str],
    first_name: Optional[str],
    last_name: Optional[str],
) -> None:
    conn = _get_connection()
    conn.execute(
        """INSERT INTO users (user_id, username, first_name, last_name)
           VALUES (?, ?, ?, ?)
           ON CONFLICT(user_id) DO UPDATE SET
               username = COALESCE(?, username),
               first_name = COALESCE(?, first_name),
               last_name = COALESCE(?, last_name)""",
        (user_id, username, first_name, last_name, username, first_name, last_name),
    )
    conn.commit()


# ── State machine helpers ─────────────────────────────────────────────────────


def get_state(user_id: int) -> Optional[dict]:
    conn = _get_connection()
    row = conn.execute(
        "SELECT contest_key, step, data FROM user_state WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    if row is None:
        return None
    import json

    return {
        "contest_key": row["contest_key"],
        "step": row["step"],
        "data": json.loads(row["data"]) if row["data"] else {},
    }


def set_state(user_id: int, contest_key: str, step: str, data: dict) -> None:
    import json

    conn = _get_connection()
    conn.execute(
        """INSERT INTO user_state (user_id, contest_key, step, data)
           VALUES (?, ?, ?, ?)
           ON CONFLICT(user_id) DO UPDATE SET
               contest_key = ?, step = ?, data = ?""",
        (user_id, contest_key, step, json.dumps(data),
         contest_key, step, json.dumps(data)),
    )
    conn.commit()


def clear_state(user_id: int) -> None:
    conn = _get_connection()
    conn.execute("DELETE FROM user_state WHERE user_id = ?", (user_id,))
    conn.commit()


# ── Submission helpers ────────────────────────────────────────────────────────


def save_submission(
    user_id: int,
    contest_key: str,
    links: str,
    description: Optional[str] = None,
    platform: Optional[str] = None,
) -> int:
    conn = _get_connection()
    cur = conn.execute(
        """INSERT INTO submissions
               (user_id, contest_key, description, platform, links)
           VALUES (?, ?, ?, ?, ?)""",
        (user_id, contest_key, description, platform, links),
    )
    conn.commit()
    return cur.lastrowid


def get_user_submissions(user_id: int, contest_key: str) -> list:
    conn = _get_connection()
    rows = conn.execute(
        """SELECT id, contest_key, links, status, view_count,
                  username_verified, submitted_at
           FROM submissions
           WHERE user_id = ? AND contest_key = ?
           ORDER BY submitted_at DESC""",
        (user_id, contest_key),
    ).fetchall()
    return [dict(r) for r in rows]
