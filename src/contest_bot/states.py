"""Conversation states for the contest bot."""

from enum import Enum, auto


class States(Enum):
    """State machine states for conversation handling."""

    SELECTING_CONTEST = auto()
    ANSWERING_QUESTIONS = auto()
    AWAITING_LINKS = auto()
    CONFIRMING = auto()
