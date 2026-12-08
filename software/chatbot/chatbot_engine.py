"""Small rule-based response engine used by the EdgeMind demo UI.

This is a deterministic prototype, not a generative AI model.
"""
from datetime import datetime
import re


def chatbot_response(text: str) -> str:
    """Return a local demo response for a supported command."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    normalized = text.lower().strip()
    words = set(re.findall(r"\b[\w']+\b", normalized))

    if words.intersection({"hello", "hi", "hey"}):
        return "Hello! I am EdgeMind. How can I help you?"

    if "your name" in normalized:
        return "I am the EdgeMind local demo."

    if "time" in words:
        return "Current time: " + datetime.now().strftime("%H:%M:%S")

    if "date" in words:
        return "Today's date: " + datetime.now().strftime("%d-%m-%Y")

    if "help" in words:
        return (
            "Here are some commands you can try:\n"
            "- Hello\n"
            "- What is your name?\n"
            "- What is the time?\n"
            "- What is the date?\n"
            "- Help\n"
            "- Bye"
        )

    if "bye" in words:
        return "Goodbye! Thank you for using EdgeMind."

    if "thank" in words:
        return "You're welcome! Happy to help."

    return (
        "That command is not supported by this rule-based demo yet. "
        "Generative AI and TinyML are not integrated."
    )
