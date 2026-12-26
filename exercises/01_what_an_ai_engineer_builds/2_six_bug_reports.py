# Exercise 1.2: Six bug reports
#
# Six reports came in on the same morning. For each one, write which piece to look at
# first: `"model"`, `"harness"`, `"runtime"` or `"eval"`.

look_at = {
    "Says it sent the email. It didn't.": "",
    "Doesn't know a word of Faroese.": "",
    "We deployed. Three jobs vanished.": "",
    "New prompt. Is it any better?": "",
    "Forty jobs at once. All stuck.": "",
    "Read one file 90 times. No limit.": "",
}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


pieces = {"model", "harness", "runtime", "eval"}
check("each is one of the four", set(look_at.values()) <= pieces, True)
for (report, piece), first in zip(look_at.items(), "hmrerh"):
    check(report, "right" if piece[0] == first else "another piece", "right")
