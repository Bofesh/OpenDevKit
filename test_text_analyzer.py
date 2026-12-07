import unittest
from text_analyzer import analyze


class TestTextAnalyzer(unittest.TestCase):

    def test_word_count(self):
        self.assertEqual(analyze("Hello world")["Words"], 2)

    def test_character_count(self):
        self.assertEqual(analyze("Hello")["Characters"], 5)

    def test_empty_text(self):
        self.assertEqual(analyze("")["Words"], 0)

    def test_unique_words(self):
        self.assertEqual(
            analyze("hello hello world")["Unique words"], 2
        )

    def test_line_count(self):
        self.assertEqual(analyze("Hello\nWorld")["Lines"], 2)

    def test_reading_time(self):
        text = "word " * 200
        self.assertEqual(
            analyze(text)["Reading time (minutes)"], 1.0
        )


if __name__ == "__main__":
    unittest.main()
