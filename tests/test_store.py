import tempfile
import unittest
from pathlib import Path

from store import load, save


class StoreTest(unittest.TestCase):
    def test_round_trip(self):
        notes = [("買い物", "牛乳, 卵"), ("todo", "line 1\nline 2")]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.csv"
            save(path, notes)
            self.assertEqual(load(path), notes)
