"""Check rating decisions offline. The example supplies the voice agent's verdict."""
import json
from pathlib import Path

RATINGS = {"easy": 4, "medium": 3, "hard": 2}


def rating(grade, difficulty, practice=False):
    """Return an Anki button number, or None to leave the schedule alone."""
    if practice:
        return None
    if grade == "unknown" and difficulty == "none":
        return 1
    if grade not in ("right", "wrong") or difficulty not in RATINGS:
        return None
    return RATINGS[difficulty] if grade == "right" else 1


if __name__ == "__main__":
    cases = json.loads(Path(__file__).with_name("reviews.json").read_text(encoding="utf-8"))
    for number, case in enumerate(cases, 1):
        result = rating(case["grade"], case["difficulty"], case.get("practice", False))
        if result != case["expected"]:
            raise SystemExit(f"Case {number} failed. Expected {case['expected']}, got {result}")
    print(f"Passed {len(cases)} rating cases. No connection to Anki.")
