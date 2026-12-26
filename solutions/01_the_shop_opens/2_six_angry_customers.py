# Exercise 1.2: Six angry customers
#
# Six complaints came in on the same morning. For each one, write which piece to look at
# first: `"model"`, `"harness"`, `"runtime"` or `"eval"`.

look_at = {
    "Says she's posted it. She hasn't.": "harness",
    "Doesn't know a word of Faroese.": "model",
    "Power cut. Three jobs vanished.": "runtime",
    "New instructions. Any better?": "eval",
    "Forty jobs at once. All stopped.": "runtime",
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
