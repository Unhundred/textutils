import re


def word_count(text: str) -> int:
    """Return the number of words in text."""
    return len(text.split())


def to_title_case(text: str) -> str:
    """Convert text to title case."""
    return text.title()


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards (case-insensitive)."""
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


def to_slug(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = text.strip("-")
    return text


def strip_whitespace(text: str) -> str:
    """Strip leading/trailing whitespace and collapse internal runs to a single space."""
    return re.sub(r"\s+", " ", text).strip()
