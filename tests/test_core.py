import unittest

from textkit import slugify, truncate, word_count, wrap


class Slugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")


class Truncate(unittest.TestCase):
    def test_short_text_unchanged(self):
        self.assertEqual(truncate("abc", 5), "abc")


class WordCount(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(word_count("one two three"), 3)


class Wrap(unittest.TestCase):
    def test_wraps(self):
        self.assertEqual(wrap("aa bb cc", 5), ["aa bb", "cc"])

    def test_overlong_word_has_no_empty_line(self):
        self.assertEqual(wrap("superlongword x", 5), ["superlongword", "x"])
        self.assertEqual(wrap("abcdefghij", 5), ["abcdefghij"])


if __name__ == "__main__":
    unittest.main()
