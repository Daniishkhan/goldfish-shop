# Exercise 14.3: Verify and return only the first failure
#
# Write `verify_loop(attempt, checks, tries)`, where `attempt(feedback)` is a callable
# returning candidate code (receiving `None` on try 1, or the previous failure message on
# later tries), `checks` is an ordered list of `(name, fn)` pairs returning `""` on pass
# or an error string on failure, and `tries` is the maximum attempts. Stop as soon as all
# checks pass and return `("passed", attempt_number, code)`. Otherwise, pass ONLY the
# first failing check formatted as `f"{name}: {err}"` into the next `attempt(...)`. If all
# `tries` fail, return `("failed", tries, last_error)`.


def verify_loop(attempt, checks, tries: int):
    feedback = None
    last_error = ""
    for n in range(1, tries + 1):
        code = attempt(feedback)
        last_error = ""
        for name, fn in checks:
            err = fn(code)
            if err:
                last_error = f"{name}: {err}"
                break
        if not last_error:
            return ("passed", n, code)
        feedback = last_error
    return ("failed", tries, last_error)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


seen_feedback = []


def make_attempt(replies):
    it = iter(replies)

    def attempt(feedback):
        seen_feedback.append(feedback)
        return next(it)

    return attempt


checks = [
    ("parse", lambda s: "" if "def " in s else "missing def"),
    ("types", lambda s: "" if "-> int" in s else "missing -> int"),
    ("tests", lambda s: "" if "return 1" in s else "expected 1"),
]

res1 = verify_loop(make_attempt(["bad", "def f(): pass", "def f() -> int: return 1"]), checks, 3)
check("passes on try 3", res1, ("passed", 3, "def f() -> int: return 1"))
check("only first failure sent", seen_feedback, [None, "parse: missing def", "types: missing -> int"])

seen_feedback.clear()
res2 = verify_loop(make_attempt(["bad", "still bad"]), checks, 2)
check("fails after max tries", res2, ("failed", 2, "parse: missing def"))
