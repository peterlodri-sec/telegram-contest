"""Configuration for the Telegram Contest Bot."""

import os
import sys
import pathlib

# Bot token from environment
BOT_TOKEN = os.environ.get("CONTEST_BOT_TOKEN")
if not BOT_TOKEN:
    print("ERROR: CONTEST_BOT_TOKEN environment variable not set.", file=sys.stderr)
    sys.exit(1)

# Admin user IDs (comma-separated integer IDs)
ADMIN_IDS = [
    int(uid.strip())
    for uid in os.environ.get("CONTEST_ADMIN_IDS", "").split(",")
    if uid.strip().isdigit()
]

# Contest configuration
CONTESTS = {
    "digital_freedom": {
        "name": "Digital Freedom Contest",
        "min_views": 10_000,
        "deadline": os.environ.get("CONTEST_DEADLINE", "TBD"),
        "allowed_platforms": [
            "tiktok.com",
            "instagram.com",
            "youtube.com",
            "youtu.be",
            "snapchat.com",
            "x.com",
            "twitter.com",
        ],
        "username_requirement": (
            "Your Telegram @username must be visible in the video caption on "
            "the external platform. If captions cannot be edited, your Telegram "
            "@username must be visible in your bio or About section."
        ),
        "questions": [
            "What is your video about? (Brief description)",
            "Which platform did you post on?",
        ],
    }
}

# Database path
DATABASE_PATH = os.environ.get(
    "CONTEST_DB_PATH",
    str(pathlib.Path(__file__).resolve().parent.parent.parent / "contest.db"),
)

# Logging
LOG_LEVEL = os.environ.get("CONTEST_LOG_LEVEL", "INFO")
