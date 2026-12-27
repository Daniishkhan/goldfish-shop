# Exercise 31.1: Safe clock in the replay
#
# The workflow checks `real_clock()` directly. It runs at 10:00, crashes, and replays at
# 15:00—taking the wrong branch and failing. Swap the one marked line so the clock comes
# from `do("clock")` instead.


def make_runner(history, clock_hour):
    pos = 0

    def do(what):
        nonlocal pos
        if pos < len(history):
            recorded, result = history[pos]
            if recorded != what:
                raise RuntimeError(f"mismatch: history has {recorded!r}, asked {what!r}")
            pos += 1
            return result
        val = clock_hour if what == "clock" else f"ok:{what}"
        history.append((what, val))
        pos += 1
        return val

    return do


def workflow(do, real_clock):
    hour = real_clock()  # <- change this line
    if hour < 12:
        return do("check_stock")
    return do("email_only")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


history = []
try:
    first = workflow(make_runner(history, 10), lambda: 10)
    replayed = workflow(make_runner(history[:1], 15), lambda: 15)
except RuntimeError as err:
    print("not yet  replay diverged:", err)
    raise SystemExit(1)

check("morning run", first, "ok:check_stock")
check("afternoon replay matches morning", replayed, "ok:check_stock")
