# Exercise 32.3: Again, and when? (about 15 minutes)
#
# Write the function that decides what happens after the `n`th failed try. It returns how
# many seconds to wait, or `None` if there shouldn't be another try.
#
# - `Refused` is a no. It returns `None`.
# - For everything else, the wait starts at 1 second after the first failed try, doubles
#   each time, and never gets above 100. Then jitter takes it down to somewhere between
#   half of that and all of it: `dice()` gives a number from 0 to 1, where 0 means half
#   and 1 means all.
# - `Busy` may carry a `wait`, which is how many seconds the other side wants you to
#   stay away. All the other callers were told the same number, so wait that long and add
#   your own wait on top. If there was no number, `error.wait` is `None`.
# - `waited` is how many seconds have passed since the first try. If the next try would
#   come more than 20 hours after the first, it returns `None`.

LIMIT = 20 * 3600


class Refused(Exception):
    """The answer is no: the account is closed, for example."""


class Busy(Exception):
    def __init__(self, wait=None):
        self.wait = wait


def next_wait(error, n, waited, dice):
    if isinstance(error, Refused):
        return None
    wait = min(100, 2 ** (n - 1)) * (0.5 + dice() / 2)
    if isinstance(error, Busy) and error.wait is not None:
        wait += error.wait
    return None if waited + wait > LIMIT else wait


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def most():
    return 1.0


def least():
    return 0.0


def middle():
    return 0.5


late = TimeoutError()
check("a no", next_wait(Refused(), 1, 0, most), None)
check("the longest waits", [next_wait(late, n, 0, most) for n in range(1, 10)], [1, 2, 4, 8, 16, 32, 64, 100, 100])
check("the shortest waits", [next_wait(late, n, 0, least) for n in range(1, 10)], [0.5, 1, 2, 4, 8, 16, 32, 50, 50])
check("in the middle", next_wait(late, 3, 0, middle), 3)
check("an error that's new to you", next_wait(RuntimeError(), 2, 0, most), 2)
check("busy, and it didn't say for how long", next_wait(Busy(), 3, 0, most), 4)
check("busy for 60 seconds, with your own wait on top", next_wait(Busy(60), 3, 0, middle), 63)
check("busy for 600 seconds, though your own waits stop at 100", next_wait(Busy(600), 9, 0, least), 650)
check("the last moment that's allowed", next_wait(late, 9, 20 * 3600 - 100, most), 100)
check("a second too late", next_wait(late, 9, 20 * 3600 - 99, most), None)
check("it asks us to stay away past the limit", next_wait(Busy(3600), 1, 19 * 3600 + 1800, least), None)
check("the 5,000th try", next_wait(late, 5000, 3600, most), 100)
