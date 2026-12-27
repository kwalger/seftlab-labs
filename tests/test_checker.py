import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from seftlab_labs import Exercise, check_answer, normalize_arabic


class TestChecker(unittest.TestCase):
    def setUp(self):
        self.exercise = Exercise(
            id="python-print-01",
            track="python",
            prompt_ar="اطبع «أهلاً بك في بايثون»",
            expected="أهلاً بك في بايثون",
            hint_ar="النص بين علامتي تنصيص.",
        )

    def test_exact_answer(self):
        self.assertTrue(check_answer(self.exercise, "أهلاً بك في بايثون").correct)

    def test_forgiving_arabic_variants(self):
        # No hamza, no diacritic: visually right, must not be marked wrong.
        self.assertTrue(check_answer(self.exercise, "اهلا بك في بايثون").correct)

    def test_invisible_marks_ignored(self):
        self.assertTrue(check_answer(self.exercise, "‏أهلاً بك في بايثون‎").correct)

    def test_wrong_answer_gets_hint(self):
        result = check_answer(self.exercise, "مرحبا")
        self.assertFalse(result.correct)
        self.assertIn("تنصيص", result.feedback_ar)

    def test_normalize(self):
        self.assertEqual(normalize_arabic("أهلاً"), "اهلا")


if __name__ == "__main__":
    unittest.main()
