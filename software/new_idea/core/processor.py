
import re
from datetime import datetime

from .math_engine import calculate
from .knowledge_engine import answer_question


# 1. AUTOMATIC CATEGORY DETECTION
def detect_category(text):
    text = text.strip().lower()

    math_pattern = r'^[\d\s+\-*/().%×÷]+$'

    if re.fullmatch(math_pattern, text):
        return "Mathematics"

    greetings = ["hello", "hi", "hey", "good morning"]

    if text in greetings:
        return "Greeting"

    return "General Text"


# 2. INTENT DETECTION
def detect_intent(text):
    text = text.strip().lower()

    if re.search(r'\btime\b', text):
        return "Time Request"

    if re.search(r'\b(count words|word count)\b', text):
        return "Word Count"

    if re.search(r'\b(count characters|character count)\b', text):
        return "Character Count"

    if re.search(r'\b(uppercase|capital letters)\b', text):
        return "Uppercase Conversion"

    if re.search(r'\blowercase\b', text):
        return "Lowercase Conversion"

    if re.search(r'\breverse\b', text):
        return "Reverse Text"

    if re.search(r'\bremove spaces\b', text):
        return "Remove Spaces"

    return "General Processing"


# 3. EXTRACT TEXT FROM COMMAND
def extract_content(text, prefixes, suffixes=None):
    content = text.strip()

    for prefix in sorted(prefixes, key=len, reverse=True):
        pattern = r'^' + re.escape(prefix) + r'\s+'

        updated = re.sub(
            pattern,
            '',
            content,
            count=1,
            flags=re.IGNORECASE
        )

        if updated != content:
            content = updated
            break

    if suffixes:
        for suffix in suffixes:
            content = re.sub(
                r'\s+' + re.escape(suffix) + r'$',
                '',
                content,
                flags=re.IGNORECASE
            )

    return content.strip()


# 4. BASIC TEXT PROCESSING
def process_text(text):
    return (
        f"Original text: {text}\n"
        f"Word count: {len(text.split())}\n"
        f"Character count: {len(text)}\n"
        f"Uppercase: {text.upper()}"
    )


# 5. MAIN PROCESSING ENGINE
def process_input(user_input, category="Automatic Detection"):

    text = user_input.strip()

    if not text:
        return "Please enter some input."

    # NORMALIZE CATEGORY
    if category in [
        "Automatic Detection",
        "General Question",
        "Text Processing"
    ]:
        category = detect_category(text)

    # MATHEMATICS
    if category == "Mathematics":
        try:
            result = calculate(text)
            return f"Calculation result: {result}"

        except (ValueError, ZeroDivisionError) as error:
            return f"Math error: {error}"

    # GREETING
    if category == "Greeting":
        return "Hello! EdgeMind is ready to process your input."

    # GENERAL TEXT
    if category == "General Text":

        intent = detect_intent(text)

        # TIME
        if intent == "Time Request":
            current_time = datetime.now().strftime("%I:%M %p")
            return f"Current time: {current_time}"

        # WORD COUNT
        if intent == "Word Count":
            content = extract_content(
                text,
                [
                    "count words in",
                    "count words",
                    "word count of",
                    "word count"
                ]
            )
            return f"Word count: {len(content.split())}"

        # CHARACTER COUNT
        if intent == "Character Count":
            content = extract_content(
                text,
                [
                    "count characters in",
                    "count characters",
                    "character count of",
                    "character count"
                ]
            )
            return f"Character count: {len(content)}"

        # UPPERCASE
        if intent == "Uppercase Conversion":
            content = extract_content(
                text,
                ["convert", "change", "uppercase"],
                ["to uppercase"]
            )
            return f"Uppercase: {content.upper()}"

        # LOWERCASE
        if intent == "Lowercase Conversion":
            content = extract_content(
                text,
                ["convert", "change", "lowercase"],
                ["to lowercase"]
            )
            return f"Lowercase: {content.lower()}"

        # REVERSE TEXT
        if intent == "Reverse Text":
            content = extract_content(
                text,
                ["reverse"]
            )
            return f"Reversed: {content[::-1]}"

        # REMOVE SPACES
        if intent == "Remove Spaces":
            content = extract_content(
                text,
                ["remove spaces from", "remove spaces"]
            )
            return f"Without spaces: {content.replace(' ', '')}"

        # KNOWLEDGE ENGINE
        answer = answer_question(text)

        if answer is not None:
            return f"EdgeMind Answer:\n{answer}"

        # UNKNOWN QUESTION FALLBACK
        if text.lower().startswith(
            ("what is ", "who is ", "explain ", "define ", "how does ")
        ):
            return (
                "EdgeMind: I don't have information about this topic yet. "
                "My knowledge database will be expanded in future updates."
            )

        # DEFAULT TEXT PROCESSING
        return process_text(text)

    return "Unsupported input category."
