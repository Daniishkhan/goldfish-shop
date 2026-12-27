# Exercise 44.3: The switch with three states (about 20 minutes)
#
# Write the breaker from memory, with one thing added. `allow(now)` says whether a request
# may go through. `report(now, ok)` tells the breaker how one went.
#
# - It starts closed, and everything goes through. The fifth failure in a row opens it.
#   A success sets the count back to 0.
# - While it's open nothing goes through, for 30 seconds from the failure that opened
#   it. Reports that come in while it's open are late ones from before, so ignore them.
# - After that, one request goes to look, and the others are still refused. If it works,
#   the breaker closes and the count starts again at 0. If it fails, the breaker is open
#   for another 30 seconds, from that failure.
# - New: the one that went to look may never report back, because its call was
#   cancelled. If 30 seconds have passed since it was sent, let another one go to look.


class Breaker:
    def __init__(self):
        self.state = "closed"  # or "open", or "half-open"
        self.failed, self.until = 0, 0

    def allow(self, now: float) -> bool:
        if self.state == "closed":
            return True
        if now < self.until:
            return False
        self.state, self.until = "half-open", now + 30
        return True

    def report(self, now: float, ok: bool) -> None:
        if self.state == "open":
            return
        if ok:
            self.state, self.failed = "closed", 0
            return
        self.failed += 1
        if self.failed >= 5 or self.state == "half-open":
            self.state, self.until = "open", now + 30


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def opened(at):
    """A breaker that has just seen its fifth failure."""
    b = Breaker()
    for early in (4, 3, 2, 1, 0):
        b.allow(at - early)
        b.report(at - early, ok=False)
    return b


b = Breaker()
for now in range(4):
    b.report(now, ok=False)
check("four failures: still closed", b.allow(4), True)
b.report(4, ok=True)
for now in range(5, 9):
    b.report(now, ok=False)
check("a success in between, and four more: still closed", b.allow(9), True)
b.report(9, ok=False)
check("the fifth in a row opens it", b.allow(9), False)
other = Breaker()
check("another provider's breaker knows nothing about that", other.allow(9), True)

b = opened(at=100)
check("open: at 129s", b.allow(129), False)
check("at 130s one goes to look", b.allow(130), True)
check("and the others don't", [b.allow(130), b.allow(131), b.allow(139)], [False, False, False])
b.report(140, ok=True)
check("it worked, so everything goes through", [b.allow(140), b.allow(140), b.allow(141)], [True, True, True])
for now in range(141, 145):
    b.report(now, ok=False)
check("the count began again at 0", b.allow(145), True)
b.report(145, ok=False)
check("and it can open again", b.allow(146), False)

b = opened(at=100)
b.allow(133)
b.report(143, ok=False)
check("the one that went to look failed at 143s: at 172s", b.allow(172), False)
check("at 173s the next one looks", [b.allow(173), b.allow(173)], [True, False])
b.report(183, ok=True)
check("and that one worked", [b.allow(183), b.allow(183)], [True, True])

b = opened(at=100)
b.report(105, ok=False)
b.report(108, ok=False)
check("late failures don't make it longer", b.allow(130), True)
b = opened(at=100)
b.report(105, ok=True)
check("a late success doesn't close it", b.allow(106), False)

b = opened(at=100)
b.allow(150)
check("the one that went to look at 150s got lost: at 179s", b.allow(179), False)
check("at 180s another one goes, and only one", [b.allow(180), b.allow(181), b.allow(209)], [True, False, False])
check("that one got lost too, so at 210s", [b.allow(210), b.allow(210)], [True, False])


def bad_hour(b):
    waited, waiting = 0, []
    for i in range(3000):
        now = i * 1.2
        while waiting and waiting[0] <= now:
            b.report(waiting.pop(0), ok=False)
        if b.allow(now):
            waited += 1
            waiting.append(now + 10)
    return waited


check("the bad hour: this many wait, out of 3,000", bad_hour(Breaker()), 101)
