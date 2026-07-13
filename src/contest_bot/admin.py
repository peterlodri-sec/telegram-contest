"""Admin command handlers for the contest bot."""

import io
import sqlite3
from typing import Optional

from telegram import Update
from telegram.ext import CommandHandler, ContextTypes
from telegram.constants import ParseMode

from .config import ADMIN_IDS, CONTESTS, DATABASE_PATH
from .graph import ContestGraph


def _is_admin(user_id: int) -> bool:
    return not ADMIN_IDS or user_id in ADMIN_IDS


async def admin_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle /admin — show contest stats."""
    user_id = update.effective_user.id
    if not _is_admin(user_id):
        await update.message.reply_text("⛔ Unauthorized.")
        return

    args = context.args
    if args and args[0] == "graph":
        await _send_graph(update)
        return

    # Stats overview
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    total = conn.execute("SELECT COUNT(*) as c FROM submissions").fetchone()["c"]
    by_status = {
        r["status"]: r["c"]
        for r in conn.execute(
            "SELECT status, COUNT(*) as c FROM submissions GROUP BY status"
        ).fetchall()
    }
    by_platform = {
        r["platform"] or "unknown": r["c"]
        for r in conn.execute(
            "SELECT platform, COUNT(*) as c FROM submissions GROUP BY platform"
        ).fetchall()
    }
    user_count = conn.execute(
        "SELECT COUNT(DISTINCT user_id) as c FROM submissions"
    ).fetchone()["c"]
    pending = by_status.get("pending", 0)
    verified = by_status.get("verified", 0)
    rejected = by_status.get("rejected", 0)
    conn.close()

    lines = [
        "📊 *Admin Dashboard*\n",
        f"Total submissions: `{total}`",
        f"Unique users: `{user_count}`",
        "",
        "*By status:*",
        f"  🟡 Pending: `{pending}`",
        f"  🟢 Verified: `{verified}`",
        f"  🔴 Rejected: `{rejected}`",
        "",
        "*By platform:*",
    ]
    for plat, count in sorted(by_platform.items(), key=lambda x: -x[1]):
        lines.append(f"  • {plat.title()}: `{count}`")

    lines.append("")
    lines.append("`/admin graph` — Show knowledge graph")

    await update.message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)


async def _send_graph(update: Update) -> None:
    """Render and send the knowledge graph SVG."""
    msg = await update.message.reply_text("🔄 Building knowledge graph...")

    graph = ContestGraph()
    svg = graph.build_svg()

    # Send as file (Telegram doesn't render SVG inline)
    buf = io.BytesIO(svg.encode("utf-8"))
    buf.name = "contest-knowledge-graph.svg"

    await msg.delete()
    await update.message.reply_document(
        document=buf,
        filename="contest-knowledge-graph.svg",
        caption=(
            f"📊 *Knowledge Graph*\n"
            f"{len(graph.rows)} submissions · {len(graph.platforms)} platforms\n\n"
            f"_Open the SVG in a browser to view_"
        ),
        parse_mode=ParseMode.MARKDOWN,
    )


# Handler factory
admin_handler = CommandHandler("admin", admin_command)
