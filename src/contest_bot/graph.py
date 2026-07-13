"""Knowledge graph — builds an UltraGraph from submissions and renders SVG."""

import math
import sqlite3
from datetime import datetime
from typing import Optional

from .config import CONTESTS, DATABASE_PATH


class ContestGraph:
    """Builds a knowledge graph from contest submissions using ultra-graph."""

    def __init__(self, contest_key: str = "digital_freedom"):
        self.contest_key = contest_key
        self.contest = CONTESTS[contest_key]
        self.rows: list[dict] = []
        self.platforms: set[str] = set()
        self._load()

    def _load(self) -> None:
        conn = sqlite3.connect(DATABASE_PATH)
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            """SELECT s.id, s.user_id, u.username, u.first_name,
                      s.platform, s.description, s.links, s.status,
                      s.view_count, s.username_verified, s.submitted_at
               FROM submissions s
               JOIN users u ON u.user_id = s.user_id
               WHERE s.contest_key = ?
               ORDER BY s.submitted_at DESC""",
            (self.contest_key,),
        ).fetchall()
        conn.close()
        self.rows = [dict(r) for r in rows]
        self.platforms = {r["platform"] or "unknown" for r in self.rows}

    def build_svg(self) -> str:
        """Build a self-contained SVG diagram of the contest submissions."""
        return _render_diagram(self.rows, self.contest, self.platforms)


# ── SVG builder ──────────────────────────────────────────────────────────────


_COLORS = {
    "pending": "#f59e0b",
    "verified": "#22c55e",
    "rejected": "#ef4444",
}

_PLATFORM_COLORS = {
    "youtube": "#ff0000",
    "tiktok": "#00f2ea",
    "instagram": "#e4405f",
    "snapchat": "#fffc00",
    "x": "#000000",
    "twitter": "#000000",
}


def _esc(s) -> str:
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


def _platform_color(platform: Optional[str]) -> str:
    return _PLATFORM_COLORS.get((platform or "").lower(), "#666666")


def _status_color(status: str) -> str:
    return _COLORS.get(status, "#888")


def _svg_open(w, h) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" font-family="system-ui, sans-serif" font-size="12">'
    )


def _render_diagram(rows: list[dict], contest: dict, platforms: set[str]) -> str:
    if not rows:
        return _empty_svg(contest)

    pad = 20
    col_w = 200
    gap = 30
    row_h = 36
    header_h = 50
    col_header_h = 28
    platform_bar_h = 4

    # Sort platforms by submission count
    platform_counts: dict[str, int] = {}
    for r in rows:
        p = r["platform"] or "unknown"
        platform_counts[p] = platform_counts.get(p, 0) + 1
    sorted_platforms = sorted(platform_counts, key=lambda p: -platform_counts[p])

    # Calculate column widths and positions
    n_cols = len(sorted_platforms)
    total_w = pad * 2 + n_cols * col_w + (n_cols - 1) * gap
    total_h = pad * 2 + header_h + col_header_h + len(rows) * row_h + 40  # +40 for status bar at bottom

    parts = [
        _svg_open(total_w, total_h),
        f'<rect width="{total_w}" height="{total_h}" fill="#f8f9fa" rx="12"/>',
    ]

    # Header
    name = contest["name"]
    parts.append(
        f'<text x="{pad}" y="32" fill="#111" font-size="16" font-weight="bold">'
        f'{_esc(name)} — {len(rows)} submissions</text>'
    )
    parts.append(
        f'<text x="{total_w - pad}" y="32" fill="#888" font-size="11" '
        f'text-anchor="end">{datetime.now().strftime("%Y-%m-%d %H:%M")}</text>'
    )

    # Platform columns
    y_col = pad + header_h
    for ci, platform in enumerate(sorted_platforms):
        x_col = pad + ci * (col_w + gap)
        count = platform_counts[platform]
        pcolor = _platform_color(platform)

        # Column header
        parts.append(
            f'<rect x="{x_col}" y="{y_col}" width="{col_w}" height="{col_header_h}" '
            f'rx="6" fill="{pcolor}" opacity="0.15"/>'
        )
        parts.append(
            f'<text x="{x_col + col_w / 2}" y="{y_col + 18}" '
            f'text-anchor="middle" fill="{pcolor}" font-weight="bold" font-size="13">'
            f'{_esc(platform.title())} ({count})</text>'
        )

        # Submissions in this column
        y_item = y_col + col_header_h + 6
        for r in rows:
            if (r["platform"] or "unknown") != platform:
                continue

            scolor = _status_color(r["status"])
            username = r["username"] or r["first_name"] or f"user#{r['user_id']}"
            desc = (r["description"] or "")[:28]

            # Row background
            parts.append(
                f'<rect x="{x_col + 4}" y="{y_item}" width="{col_w - 8}" '
                f'height="{row_h - 4}" rx="4" fill="#fff" stroke="#e0e0e0" '
                f'stroke-width="0.5"/>'
            )
            # Status dot
            parts.append(
                f'<circle cx="{x_col + 16}" cy="{y_item + row_h / 2 - 2}" r="4" fill="{scolor}"/>'
            )
            # Submission ID + status
            status_label = r["status"].title()
            parts.append(
                f'<text x="{x_col + 26}" y="{y_item + 14}" fill="#333" font-size="11" '
                f'font-weight="600">#{r["id"]} {_esc(status_label)}</text>'
            )
            # Username
            parts.append(
                f'<text x="{x_col + 26}" y="{y_item + 26}" fill="#666" font-size="10">'
                f'@{_esc(username)}</text>'
            )
            # Description (if exists)
            if desc:
                parts.append(
                    f'<text x="{x_col + col_w - 14}" y="{y_item + 14}" fill="#999" '
                    f'font-size="10" text-anchor="end">{_esc(desc)}</text>'
                )

            y_item += row_h

    # Stats bar at bottom
    y_stats = total_h - 32
    parts.append(f'<line x1="{pad}" y1="{y_stats - 4}" x2="{total_w - pad}" y2="{y_stats - 4}" stroke="#ddd"/>')
    pending = sum(1 for r in rows if r["status"] == "pending")
    verified = sum(1 for r in rows if r["status"] == "verified")
    rejected = sum(1 for r in rows if r["status"] == "rejected")
    users = len({r["user_id"] for r in rows})
    parts.append(
        f'<text x="{pad}" y="{y_stats + 12}" fill="#666" font-size="11">'
        f'Pending: {pending}  |  Verified: {verified}  |  Rejected: {rejected}  |  '
        f'Total users: {users}  |  Min views required: {contest["min_views"]:,}</text>'
    )

    # Legend
    lx = total_w - pad - 200
    for status, color in _COLORS.items():
        parts.append(f'<circle cx="{lx}" cy="{y_stats + 6}" r="4" fill="{color}"/>')
        parts.append(f'<text x="{lx + 10}" y="{y_stats + 10}" fill="#666" font-size="10">{status.title()}</text>')
        lx += 70

    parts.append("</svg>")
    return "\n".join(parts)


def _empty_svg(contest: dict) -> str:
    parts = [
        _svg_open(400, 200),
        f'<rect width="400" height="200" fill="#f8f9fa" rx="12"/>',
        f'<text x="200" y="90" text-anchor="middle" fill="#888" font-size="14">'
        f'No submissions for {_esc(contest["name"])} yet.</text>',
        f'<text x="200" y="115" text-anchor="middle" fill="#aaa" font-size="11">'
        f'Send /start to submit your entry!</text>',
        "</svg>",
    ]
    return "\n".join(parts)
