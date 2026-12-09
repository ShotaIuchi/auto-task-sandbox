import unittest

from text import word_count


class WordCountTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(word_count(""), 0)

    def test_single_spaces(self):
        self.assertEqual(word_count("one two three"), 3)

    def test_consecutive_spaces(self):
        self.assertEqual(word_count("a  b"), 2)

    def test_tabs_and_newlines(self):
        self.assertEqual(word_count("a\tb\nc"), 3)

    def test_leading_and_trailing_whitespace(self):
        self.assertEqual(word_count("  a "), 1)

    def test_leading_tab_and_trailing_newline(self):
        self.assertEqual(word_count("\tone two\n"), 2)

    def test_whitespace_only(self):
        self.assertEqual(word_count(" \t\n"), 0)

    def test_mixed_whitespace_run(self):
        self.assertEqual(word_count("a \t\n b"), 2)

    def test_crlf_blank_line(self):
        self.assertEqual(word_count("a\r\n\r\nb"), 2)

    def test_full_width_space(self):
        self.assertEqual(word_count("a\u3000b"), 2)
