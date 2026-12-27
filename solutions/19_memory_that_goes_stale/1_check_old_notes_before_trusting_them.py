# Exercise 19.1: Check old notes before trusting them
#
# Stored notes are flagged for re-verification once their age exceeds `MAX_AGE_DAYS`. A
# fresh note from 12 days ago should be trusted directly; a note from 45 days ago should
# be flagged stale so the harness checks the live billing API. Change `MAX_AGE_DAYS` so
# that 12-day notes are trusted and 45-day notes are flagged stale.

MAX_AGE_DAYS = 30  # <- change this number


def load_notes(notes: list[dict], today: int) -> list[tuple[str, bool]]:
    return [(n["text"], (today - n["day"]) > MAX_AGE_DAYS) for n in notes]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


notes = [
    {"text": "Prefers PDF receipts", "day": 88},  # 12 days old on day 100
    {"text": "On Basic plan", "day": 55},         # 45 days old on day 100
]
loaded = load_notes(notes, today=100)
print(loaded)
check("12-day note is fresh", loaded[0], ("Prefers PDF receipts", False))
check("45-day note is flagged stale", loaded[1], ("On Basic plan", True))
