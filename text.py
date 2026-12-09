"""Small helpers for plain text."""


def word_count(text: str) -> int:
    """The number of words in `text`."""
    if not text:
        return 0
    return len(text.split(" "))
