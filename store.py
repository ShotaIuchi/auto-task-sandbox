"""Save notes to a file and load them back. A note is a (title, body) pair."""

import csv
from pathlib import Path


def save(path: Path, notes: list[tuple[str, str]]) -> None:
    """Write `notes` to `path` as CSV, one note per row."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        csv.writer(file).writerows(notes)


def load(path: Path) -> list[tuple[str, str]]:
    """The notes saved in `path`."""
    with open(path, encoding="utf-8", newline="") as file:
        return [(title, body) for title, body in csv.reader(file)]
