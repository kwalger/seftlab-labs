"""A tiny, dependency-free answer checker for interactive exercises.

The Arabic normalizer ignores diacritics (tashkeel), tatweel, and invisible
direction marks so a visually correct Arabic answer is not marked wrong
because of a hidden character or a hamza/diacritic difference.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

_INVISIBLE = dict.fromkeys(map(ord, "‎‏‪‫‬‭‮﻿"), None)
_DIACRITICS = re.compile(r"[ً-ٰٟ]")
_TATWEEL = "ـ"


def normalize_arabic(text: str) -> str:
    """Normalize Arabic text for forgiving comparison."""
    text = unicodedata.normalize("NFKC", text or "")
    text = text.translate(_INVISIBLE)
    text = _DIACRITICS.sub("", text)
    text = text.replace(_TATWEEL, "")
    # Unify common letter variants learners mix up.
    text = (
        text.replace("إ", "ا")
        .replace("أ", "ا")
        .replace("آ", "ا")
        .replace("ى", "ي")
        .replace("ة", "ه")
    )
    return " ".join(text.split()).strip()


@dataclass(frozen=True)
class Exercise:
    id: str
    track: str  # "python" | "sql" | "accounting"
    prompt_ar: str
    expected: str
    hint_ar: str = ""


@dataclass(frozen=True)
class Result:
    correct: bool
    feedback_ar: str
    expected: str
    received: str


def check_answer(exercise: Exercise, received: str) -> Result:
    """Compare a learner answer with the expected one, forgivingly."""
    if normalize_arabic(received).lower() == normalize_arabic(exercise.expected).lower():
        return Result(True, "أحسنت! إجابتك صحيحة.", exercise.expected, received)
    feedback = "ليست الإجابة المتوقعة بعد. "
    if exercise.hint_ar:
        feedback += exercise.hint_ar
    return Result(False, feedback.strip(), exercise.expected, received)
