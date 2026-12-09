import unittest

from text import word_count


class WordCountTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(word_count(""), 0)

    def test_single_spaces(self):
        self.assertEqual(word_count("one two three"), 3)
