# Exercise 59.4: The rate limiter, against the clock (about 40 minutes)
#
# Set a timer for 40 minutes, start a recording on your phone, and talk. Write it level by
# level, and run it after each. If you're done early, use the rest to break it yourself,
# and don't tidy.
#
# Write a class `Limiter(limit, seconds)`:
#
# - *Level 1.* `ask(who, now)` returns `0` if the request gets in. At most `limit`
#   requests of each customer get in within any `seconds`, wherever you start counting.
#   One that got in exactly `seconds` ago doesn't count any more. A refused request
#   doesn't count at all.
# - *Level 2.* If it's refused, `ask` returns how many seconds later there'd be room.
# - *Level 3.* Memory. `held()` returns how many times or requests you're storing, for
#   all customers together. After each `ask`, nothing may be left that's `seconds` old or
#   older, even if it belongs to a customer who never came back. The same goes for the
#   customers themselves: keep nothing about one who has no request that counts.
#
# `now` is in seconds, it can have a fraction, and it never goes backwards.

from collections import Counter, deque


class Limiter:
    def __init__(self, limit, seconds):
        self.limit, self.seconds = limit, seconds
        self.line = deque()    # (when, who), oldest first
        self.used = Counter()  # who -> how many count

    def ask(self, who, now):
        old = now - self.seconds
        while self.line and self.line[0][0] <= old:
            _, gone = self.line.popleft()
            self.used[gone] -= 1
            if not self.used[gone]:
                del self.used[gone]
        if self.used[who] < self.limit:
            self.line.append((now, who))
            self.used[who] += 1
            return 0
        first = min(at for at, name in self.line
                    if name == who)
        return first + self.seconds - now

    def held(self):
        return len(self.line)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import random


def stored(thing, seen=None):
    """Counts what an object holds on to, however it's stored."""
    seen = set() if seen is None else seen
    if id(thing) in seen or isinstance(thing, (int, float, str, bool, type(None), type)):
        return 0
    seen.add(id(thing))
    if isinstance(thing, dict):
        return len(thing) + sum(stored(v, seen) for v in thing.values())
    if hasattr(thing, "__dict__"):
        return stored(vars(thing), seen)
    try:
        return len(thing) + sum(stored(v, seen) for v in thing)
    except TypeError:
        return 0


def true_wait(times, limit, seconds, now):
    """The slow and obvious way, to compare with."""
    used = sorted(t for t in times if now - t < seconds)
    return 0 if len(used) < limit else used[len(used) - limit] + seconds - now


limiter = Limiter(3, 60)
check("level 1: three get in", [limiter.ask("A", 0) for _ in range(3)], [0, 0, 0])
check("and the fourth doesn't", bool(limiter.ask("A", 1)), True)
check("another customer isn't affected", limiter.ask("B", 1), 0)
check("60 seconds later there's room", limiter.ask("A", 60), 0)
limiter = Limiter(3, 60)
got = [limiter.ask("A", now) == 0 for now in (59, 59.5, 59.9, 61, 62, 118.9, 119, 119.2, 119.5)]
check("around the turn of a minute", got, [True] * 3 + [False] * 3 + [True, False, True])
limiter = Limiter(1, 60)
got = [limiter.ask("A", now) == 0 for now in range(0, 121, 10)]
check("a customer who keeps asking still gets in", got, [now % 60 == 0 for now in range(0, 121, 10)])

limiter = Limiter(2, 60)
check("level 2: how long until there's room", [limiter.ask("A", now) for now in (0, 25, 30, 59)], [0, 0, 30, 1])
check("it's right about that", [limiter.ask("A", now) for now in (60, 61)], [0, 24])

dice = random.Random(7)
for limit, seconds in ((1, 7), (3, 20), (5, 60)):
    limiter, let_in, now = Limiter(limit, seconds), {}, 0
    for n in range(400):
        now, who = now + dice.choice((0, 0, 1, 2, 5, 30)), dice.choice("ABC")
        wanted = true_wait(let_in.get(who, []), limit, seconds, now)
        got = limiter.ask(who, now)
        if got != wanted:
            check(f"400 random requests, {limit} in {seconds}s: number {n}, {who} at {now}s", got, wanted)
        if wanted == 0:
            let_in.setdefault(who, []).append(now)
check("1,200 random requests, compared with the slow way", True, True)

limiter = Limiter(3, 60)
for n in range(500):
    limiter.ask(f"customer {n}", n / 100)
check("level 3: 500 customers, one request each", limiter.held(), 500)
limiter.ask("A", 200)
check("a long time later, one request", limiter.held(), 1)
check("and nothing else is left in there either", stored(limiter) < 20, True)
for _ in range(1000):
    limiter.ask("A", 201)
check("1,000 more, and only two of those get in", limiter.held(), 3)
check("the refused ones left nothing", stored(limiter) < 30, True)
