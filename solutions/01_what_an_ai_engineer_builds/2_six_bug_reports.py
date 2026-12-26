# Exercise 1.2: Six bug reports
#
# Six reports came in on the same morning. For each one, write which piece to look at
# first: `"model"`, `"harness"`, `"runtime"` or `"eval"`.

look_at = {
    "Says it sent the email. It didn't.": "harness",
    "Doesn't know a word of Faroese.": "model",
    "We deployed. Three jobs vanished.": "runtime",
    "New prompt. Is it any better?": "eval",
    "Forty jobs at once. All stuck.": "runtime",
    "Read the same file ninety times.": "harness",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


letters = "".join(piece[:1] for piece in look_at.values())
check("all six have an answer", len(letters), 6)
check("the first three", letters[:3] == "hmr", True)
check("the last three", letters[3:] == "erh", True)
