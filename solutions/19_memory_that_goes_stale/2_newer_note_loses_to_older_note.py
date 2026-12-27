# Exercise 19.2: Newer note loses to older note
#
# A customer upgraded from Basic (day 10) to Pro (day 80). Both notes match `"plan"`, yet
# `latest_note` returns `"Basic"` because it sorts timestamps in the wrong order. Fix
# `latest_note` so the newest note wins.


def latest_note(notes: list[dict], query: str) -> str | None:
    matches = [n for n in notes if query in n["text"].lower()]
    if not matches:
        return None
    matches.sort(key=lambda n: -n["updated_at"])
    return matches[0]["text"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


notes = [
    {"text": "Plan: Basic", "updated_at": 10},
    {"text": "Plan: Pro", "updated_at": 80},
    {"text": "Plan: Starter", "updated_at": 5},
]
check("newest note wins", latest_note(notes, "plan"), "Plan: Pro")
check("missing query returns None", latest_note(notes, "timezone"), None)
