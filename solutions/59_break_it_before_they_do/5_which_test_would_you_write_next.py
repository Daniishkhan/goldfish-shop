# Exercise 59.5: Which test would you write next? (about 25 minutes)
#
# An assistant has written ten limiters, and all of them look good. Three are right, and
# seven have a bug. Write `fine(Limiter)`, which returns `True` for a limiter that's right
# and `False` for one that isn't.
#
# `Limiter(limit, seconds)` has one method: `allow(who, now)` returns `True` or `False`.
# The rules are the ones in this chapter: at most `limit` requests of each customer in any
# `seconds`, one that's exactly `seconds` old doesn't count any more, and refused ones
# don't count at all.
#
# It already has the three tests that most people write first. They catch two of the
# seven. You can write more tests by hand, or compare with a slow version over random
# requests, or both. (Make a new `Limiter` for each test. `now` never goes backwards.)


def fine(Limiter):
    a = Limiter(3, 60)
    said = [a.allow("A", now) for now in range(4)]
    if said != [True, True, True, False]:
        return False  # three get in, and the fourth doesn't
    if not a.allow("B", 4):
        return False  # another customer isn't affected
    if not a.allow("A", 300):
        return False  # much later there's room again
    dice = random.Random(3)
    for _ in range(300):
        limit, seconds = dice.randint(1, 4), dice.randint(5, 90)
        a, let_in, now = Limiter(limit, seconds), [], 0
        for _ in range(30):
            now += dice.choice((0, 1, 4, seconds // 2, seconds))
            who = dice.choice("AB")
            used = sum(name == who and now - at < seconds
                       for at, name in let_in)
            if a.allow(who, now) != (used < limit):
                return False
            if used < limit:
                let_in.append((now, who))
    return True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import random
from collections import defaultdict, deque


def make(allow):
    class Limiter:
        def __init__(self, limit, seconds):
            self.limit, self.seconds, self.times, self.all, self.count = limit, seconds, defaultdict(list), deque(), defaultdict(int)

        def allow(self, who, now):
            return allow(self, who, now)
    return Limiter


def usual(me, who, now, *, age=lambda me, t, now: now - t < me.seconds, limit=lambda me: me.limit, refused=False):
    me.times[who] = [t for t in me.times[who] if age(me, t, now)]
    ok = len(me.times[who]) < limit(me)
    if ok or refused:
        me.times[who].append(now)
    return ok


def one_line(me, who, now):
    while me.all and now - me.all[0][0] >= me.seconds:
        me.all.popleft()
    ok = sum(name == who for _, name in me.all) < me.limit
    if ok:
        me.all.append((now, who))
    return ok


def last_few(me, who, now):
    times = me.times[who]
    ok = len(times) < me.limit or now - times[-me.limit] >= me.seconds
    if ok:
        times.append(now)
    return ok


def by_the_minute(me, who, now):
    me.count[who, now // me.seconds] += 1
    return me.count[who, now // me.seconds] <= me.limit


def everyone(me, who, now):
    return usual(me, "all of them", now)


def for_ever(me, who, now):
    me.count[who] += 1
    return me.count[who] <= me.limit


def starts_again(me, who, now):
    """The window starts with a request, and the count goes back to nothing when it's over."""
    if not me.times[who] or now - me.times[who][0] >= me.seconds:
        me.times[who] = []
    ok = len(me.times[who]) < me.limit
    if ok:
        me.times[who].append(now)
    return ok


good = {"it keeps a list for each customer": usual, "it keeps one line for everyone": one_line, "it looks at the last few times": last_few}
bad = {
    "it starts again at every full minute": by_the_minute,
    "all customers share one limit": everyone,
    "it never forgets": for_ever,
    "it counts refused requests": lambda me, who, now: usual(me, who, now, refused=True),
    "a request that's exactly 60 seconds old still counts": lambda me, who, now: usual(me, who, now, age=lambda me, t, now: now - t <= me.seconds),
    "it's always 60 seconds, whatever you ask for": lambda me, who, now: usual(me, who, now, age=lambda me, t, now: now - t < 60),
    "it starts again when the first request is old": starts_again,
}
for n, (what, allow) in enumerate(good.items(), 1):
    check(f"right one {n}, {what}", fine(make(allow)), True)
got = {what: fine(make(allow)) for what, allow in bad.items()}
missed = [n for n, passed in enumerate(got.values(), 1) if passed]
print(f"         you caught {7 - len(missed)} of the 7 wrong ones")
check("the wrong ones that got past you", missed, [])
