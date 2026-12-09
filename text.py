"""Small helpers for plain text."""


def word_count(text: str) -> int:
    """The number of words in `text`.

    Words are separated by runs of whitespace of any kind (spaces, tabs,
    newlines, and other Unicode whitespace). Leading and trailing whitespace
    is not counted, so an empty or whitespace-only `text` has no words.
    """
    return len(text.split())
