"""Python exercise template: print a welcome message.

Run: python3 examples/python_print_exercise.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from seftlab_labs import Exercise, check_answer

exercise = Exercise(
    id="python-print-01",
    track="python",
    prompt_ar="اطبع رسالة الترحيب «أهلاً بك في بايثون» باستخدام أمر print()",
    expected="أهلاً بك في بايثون",
    hint_ar="تذكّر: النص بين علامتي تنصيص داخل print().",
)

if __name__ == "__main__":
    print(exercise.prompt_ar)
    # Simulated learner output (what print() produced).
    learner_output = "اهلا بك في بايثون"  # no hamza/diacritic: still accepted
    result = check_answer(exercise, learner_output)
    print(result.feedback_ar)
    assert result.correct
