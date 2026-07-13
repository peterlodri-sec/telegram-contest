"""ContestBot — Telegram contest submission bot.

Environment variables:
    CONTEST_BOT_TOKEN   — Telegram bot token from @BotFather (required)
    CONTEST_ADMIN_IDS   — Comma-separated Telegram user IDs for admin features
    CONTEST_DB_PATH     — Path to SQLite database file (default: ./contest.db)
    CONTEST_LOG_LEVEL   — Logging level (default: INFO)
"""

import logging
import sys

from telegram.ext import ApplicationBuilder, CommandHandler

from .config import BOT_TOKEN, LOG_LEVEL
from .database import init_db
from .handlers import build_conversation_handler, help_command, error_handler
from .admin import admin_handler


def main() -> None:
    if not BOT_TOKEN:
        print("ERROR: CONTEST_BOT_TOKEN environment variable not set.", file=sys.stderr)
        sys.exit(1)

    logging.basicConfig(
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        level=getattr(logging, LOG_LEVEL.upper(), logging.INFO),
        stream=sys.stdout,
    )
    logger = logging.getLogger(__name__)

    # Initialize database
    init_db()
    logger.info("Database initialized")

    # Build application
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Conversation handler for /start flow
    conv_handler = build_conversation_handler()
    app.add_handler(conv_handler)

    # Standalone command handlers
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(admin_handler)

    # Error handler
    app.add_error_handler(error_handler)

    logger.info("ContestBot starting...")
    app.run_polling(allowed_updates=["message", "callback_query"])


if __name__ == "__main__":
    main()
