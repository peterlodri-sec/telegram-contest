"""Telegram message handlers for the contest bot."""

import re
from typing import Optional

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ConversationHandler,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)
from telegram.constants import ParseMode

from .config import CONTESTS
from .database import upsert_user, get_state, set_state, clear_state, save_submission
from .states import States

# ── Helpers ───────────────────────────────────────────────────────────────────

ALLOWED_DOMAINS_PATTERN = re.compile(
    r"https?://(?:www\.)?(" + "|".join(
        re.escape(d).replace(r"\.", r"\.") for contest in CONTESTS.values()
        for d in contest["allowed_platforms"]
    ) + r")[/\w\-._~:/?#\[\]@!$&'()*+,;=]*",
    re.IGNORECASE,
)


def _extract_username_link(text: str) -> Optional[str]:
    """Extract a Telegram @username mention or t.me link from text."""
    mention = re.search(r"@(\w{5,32})", text)
    if mention:
        return mention.group(0)
    tme = re.search(r"t\.me/(\w{5,32})", text)
    if tme:
        return "@" + tme.group(1)
    return None


def _validate_links(text: str) -> tuple[bool, str]:
    """Validate that all provided links are from allowed platforms."""
    lines = [line.strip() for line in text.strip().split("\n") if line.strip()]
    if not lines:
        return False, "Please provide at least one link."

    allowed = set()
    for c in CONTESTS.values():
        allowed.update(c["allowed_platforms"])

    invalid = []
    for link in lines:
        if not link.startswith(("http://", "https://")):
            invalid.append(f"Not a valid URL: {link}")
            continue
        domain_match = re.search(r"https?://(?:www\.)?([^/]+)", link)
        if not domain_match or domain_match.group(1) not in allowed:
            invalid.append(f"Platform not recognized: {link}")

    if invalid:
        platforms = ", ".join(sorted(allowed))
        return False, (
            "Some links are invalid or from unsupported platforms.\n\n"
            + "\n".join(invalid)
            + f"\n\nAllowed platforms: {platforms}"
        )

    return True, "\n".join(lines)


def _contest_keyboard() -> InlineKeyboardMarkup:
    """Build selection keyboard for available contests."""
    buttons = [
        [InlineKeyboardButton(c["name"], callback_data=f"contest_{key}")]
        for key, c in CONTESTS.items()
    ]
    buttons.append([InlineKeyboardButton("❌ Cancel", callback_data="cancel")])
    return InlineKeyboardMarkup(buttons)


# ── Command handlers ─────────────────────────────────────────────────────────


async def start(update: Update, _context) -> int:
    """Handle /start — welcome user and show contest selection."""
    user = update.effective_user
    upsert_user(user.id, user.username, user.first_name, user.last_name)

    await update.message.reply_text(
        f"👋 Welcome, {user.first_name}!\n\n"
        "I'm the ContestBot — I'll guide you through submitting your entry.\n\n"
        "Please select a contest below to get started:",
        reply_markup=_contest_keyboard(),
    )
    return States.SELECTING_CONTEST


async def cancel(update: Update, _context) -> int:
    """Cancel the current operation."""
    query = update.callback_query
    await query.answer()
    user_id = update.effective_user.id
    clear_state(user_id)
    await query.edit_message_text(
        "Operation cancelled. Send /start to begin again."
    )
    return ConversationHandler.END


async def help_command(update: Update, _context) -> None:
    """Handle /help."""
    await update.message.reply_text(
        "📋 *ContestBot Help*\n\n"
        "`/start` — Begin a new submission\n"
        "`/help` — Show this message\n"
        "`/cancel` — Cancel current operation\n\n"
        "*Submission Rules:*\n"
        "• Videos must be posted on TikTok, Instagram, YouTube, Snapchat, or X\n"
        "• Include your Telegram @username in the caption or bio\n"
        "• Videos must gain at least 10,000 views by the deadline\n"
        "• Send multiple links in a single message (one per line)",
        parse_mode=ParseMode.MARKDOWN,
    )


# ── Contest selection ─────────────────────────────────────────────────────────


async def contest_selected(update: Update, _context) -> int:
    """Handle contest selection from the inline keyboard."""
    query = update.callback_query
    await query.answer()

    if query.data == "cancel":
        return await cancel(update, _context)

    contest_key = query.data.replace("contest_", "")
    contest = CONTESTS.get(contest_key)
    if not contest:
        await query.edit_message_text("Unknown contest. Send /start to try again.")
        return ConversationHandler.END

    user_id = update.effective_user.id
    set_state(user_id, contest_key, "questions_pending", {"question_index": 0, "answers": []})

    questions = contest["questions"]
    if questions:
        q = questions[0]
        await query.edit_message_text(
            f"*{contest['name']}*\n\n"
            f"Great choice! Let me ask you a few questions first.\n\n"
            f"*Question 1/{len(questions)}:* {q}\n\n"
            "_(Send /cancel at any time to abort)_",
            parse_mode=ParseMode.MARKDOWN,
        )
        return States.ANSWERING_QUESTIONS
    else:
        # No questions — go straight to links
        await query.edit_message_text(
            f"*{contest['name']}*\n\n"
            "Now, please send me the link(s) to your video(s).\n"
            "Send multiple links in a single message, one per line.",
            parse_mode=ParseMode.MARKDOWN,
        )
        return States.AWAITING_LINKS


async def handle_answer(update: Update, _context) -> int:
    """Handle answers to contest questions."""
    user_id = update.effective_user.id
    state = get_state(user_id)
    if not state or state["step"] != "questions_pending":
        await update.message.reply_text("Please start over with /start.")
        return ConversationHandler.END

    contest_key = state["contest_key"]
    contest = CONTESTS.get(contest_key)
    if not contest:
        await update.message.reply_text("Contest not found. Start over with /start.")
        return ConversationHandler.END

    data = state["data"]
    answers = data.get("answers", [])
    answers.append(update.message.text)
    q_idx = data.get("question_index", 0) + 1
    questions = contest["questions"]

    if q_idx < len(questions):
        # More questions
        set_state(user_id, contest_key, "questions_pending", {
            "question_index": q_idx,
            "answers": answers,
        })
        await update.message.reply_text(
            f"*Question {q_idx + 1}/{len(questions)}:* {questions[q_idx]}",
            parse_mode=ParseMode.MARKDOWN,
        )
        return States.ANSWERING_QUESTIONS
    else:
        # All questions answered — proceed to links
        description = answers[0] if len(answers) > 0 else None
        platform = answers[1] if len(answers) > 1 else None
        set_state(user_id, contest_key, "awaiting_links", {
            "description": description,
            "platform": platform,
        })
        await update.message.reply_text(
            "Thank you! Now, please send me the link(s) to your video(s).\n\n"
            "You can send multiple links in a single message, one per line:\n"
            "https://tiktok.com/...\n"
            "https://youtube.com/...\n\n"
            "_(Send /cancel to abort)_",
        )
        return States.AWAITING_LINKS


async def handle_links(update: Update, _context) -> int:
    """Validate and save video links."""
    user_id = update.effective_user.id
    state = get_state(user_id)
    if not state or state["step"] != "awaiting_links":
        await update.message.reply_text("Please start over with /start.")
        return ConversationHandler.END

    text = update.message.text.strip()
    valid, result = _validate_links(text)

    if not valid:
        await update.message.reply_text(result)
        return States.AWAITING_LINKS

    links = result
    contest_key = state["contest_key"]
    contest = CONTESTS[contest_key]
    data = state["data"]

    # Store submission
    sub_id = save_submission(
        user_id=user_id,
        contest_key=contest_key,
        links=links,
        description=data.get("description"),
        platform=data.get("platform"),
    )

    clear_state(user_id)

    link_count = len(links.split("\n"))
    await update.message.reply_text(
        f"✅ *Submission received!*\n\n"
        f"Contest: {contest['name']}\n"
        f"Submission ID: `{sub_id}`\n"
        f"Links submitted: {link_count}\n\n"
        f"*⚠️ Reminders:*\n"
        f"• Your video must gain at least **{contest['min_views']:,} views** "
        f"by the deadline.\n"
        f"• {contest['username_requirement']}\n\n"
        f"Videos that don't meet these criteria will be automatically discarded.\n\n"
        f"Good luck! 🍀\n\n"
        f"Send /start to submit another entry.",
        parse_mode=ParseMode.MARKDOWN,
    )
    return ConversationHandler.END


# ── Error handler ─────────────────────────────────────────────────────────────


async def error_handler(update: Update, context) -> None:
    """Log errors and notify user."""
    import logging
    logger = logging.getLogger(__name__)
    logger.error("Update %s caused error %s", update, context.error)
    try:
        if update and update.effective_message:
            await update.effective_message.reply_text(
                "Sorry, something went wrong. Please try again with /start."
            )
    except Exception:
        pass


# ── Conversation handler builder ──────────────────────────────────────────────


def build_conversation_handler() -> ConversationHandler:
    """Build the main conversation handler."""
    return ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            States.SELECTING_CONTEST: [
                CallbackQueryHandler(contest_selected, pattern=r"^contest_|^cancel$"),
            ],
            States.ANSWERING_QUESTIONS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, handle_answer),
                CommandHandler(["cancel", "start"], cancel),
            ],
            States.AWAITING_LINKS: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, handle_links),
                CommandHandler(["cancel", "start"], cancel),
            ],
            States.CONFIRMING: [
                CommandHandler(["cancel", "start"], cancel),
            ],
        },
        fallbacks=[
            CommandHandler("cancel", cancel),
            CommandHandler("start", start),
        ],
        per_message=False,
        name="contest_submission",
        persistent=False,
    )
