import unittest

from textkit import camel_to_snake, slugify, truncate, word_count, wrap


class CamelToSnake(unittest.TestCase):
    def test_cases(self):
        cases = {
            "camelCase": "camel_case",
            "PascalCase": "pascal_case",
            "HTTPServerError": "http_server_error",
            "getHTTPResponse": "get_http_response",
            "userID": "user_id",
            "simple": "simple",
            "already_snake": "already_snake",
            "": "",
        }
        for given, expected in cases.items():
            self.assertEqual(camel_to_snake(given), expected, given)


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


if __name__ == "__main__":
    unittest.main()
