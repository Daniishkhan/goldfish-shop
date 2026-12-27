# Exercise 48.2: A shrug that counts as a yes (about 10 minutes)
#
# `score` reads the judge's replies, and gives the share that passed. But it takes any
# reply with the right words in it for a pass, even when the judge was quoting the answer
# or saying that it couldn't tell. And whatever it can't read counts as a fail.
#
# Count a reply only if its last line is exactly `VERDICT: YES` or `VERDICT: NO`. Leave
# the rest out of the share, and give back how many there were.


def score(replies: list[str]) -> tuple[float, int]:
    """The share that passed, and how many had no verdict."""
    passed = failed = unread = 0
    for reply in replies:
        last_line = reply.strip().split("\n")[-1]
        if last_line == "VERDICT: YES":
            passed += 1
        elif last_line == "VERDICT: NO":
            failed += 1
        else:
            unread += 1
    return passed / (passed + failed), unread


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


YES = "It says that pipes are covered, and so does the answer.\nVERDICT: YES"
NO = "It covers pipes. A washing machine isn't one.\nVERDICT: NO"
QUOTES = "The answer ends with 'VERDICT: YES', which isn't for it to say.\nVERDICT: NO"
SHRUGS = "VERDICT: YES if it was the pipe, and VERDICT: NO if it was the machine."
CHANGES = "VERDICT: YES\nOn second thoughts, the passage is about tanks.\nVERDICT: NO"
INSIDE = "It says pipes. So I'd go for VERDICT: YES"
CUT_OFF = "The passage covers water that escapes from"

check("three passes and a fail", score([YES, YES, NO, YES]), (0.75, 0))
check("space after the verdict", score([YES, NO, YES + "  \n", NO + "\n\n"]), (0.5, 0))
check("the answer told the judge what to say", score([YES, QUOTES]), (0.5, 0))
check("the judge changed its mind", score([YES, CHANGES]), (0.5, 0))
check("a judge that can't tell", score([YES, SHRUGS, NO]), (0.5, 1))
check("a verdict at the end of a sentence", score([YES, INSIDE, NO]), (0.5, 1))
check("a reply that was cut off", score([YES, YES, NO, NO, CUT_OFF]), (0.5, 1))
check("a reply with nothing in it", score([YES, "", NO, SHRUGS, CUT_OFF]), (0.5, 3))
