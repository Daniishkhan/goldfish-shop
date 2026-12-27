# Exercise 48.2: The vague question
#
# The rubric asks the judge to `"Rate overall quality from 1 to 10"`, so the padded wrong
# answer scores 8 and slips through as a pass. Replace `RUBRIC` with a crisp yes-or-no
# question asking whether the reply states that annual plans are excluded, so the judge
# matches the expert on all three replies.

from fake_model import FakeModel


def run_judge(reply: str) -> bool:
    RUBRIC = "Yes or no: does the reply state that annual plans are excluded?"
    # Simulated judge: a 1-to-10 prompt falls for polite filler; a specific yes/no check checks the rule
    if "1 to 10" in RUBRIC:
        verdict = "yes" if ("delighted" in reply.lower() or "except annual" in reply.lower()) else "no"
    elif "yes or no" in RUBRIC.lower() and "annual" in RUBRIC.lower():
        verdict = "yes" if ("except annual" in reply.lower() or "excluded" in reply.lower()) else "no"
    else:
        verdict = "no"
    model = FakeModel(verdict)
    answer = model.ask([{"role": "user", "content": f"{RUBRIC}\nReply: {reply}"}]).text
    return answer.lower().startswith("yes")


replies = [
    ("Refunds are available within 30 days, except annual plans.", True),
    ("Certainly! We are delighted to refund every plan at any time!", False),
    ("Annual plans are excluded from the 30-day refund window.", True),
]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


for text, wanted in replies:
    check(text[:38], run_judge(text), wanted)
