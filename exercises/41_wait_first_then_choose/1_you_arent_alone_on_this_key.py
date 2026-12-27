# Exercise 41.1: You aren't alone on this key (about 5 minutes)
#
# Your service shares its account with another team, and the provider's limit is for the
# two of you together: 1,000,000 tokens a minute. The other team uses 300,000, in small
# calls all through the minute. Your bucket is set to the whole million, so the provider
# refuses some of your calls.
#
# Set `OUR_LIMIT` so that nothing is refused, and your 100 contracts are still all sent
# within seven minutes.

OUR_LIMIT = 1_000_000  # tokens a minute  <- change this number


class Bucket:
    def __init__(self, per_minute, size):
        self.rate = per_minute / 60
        self.size = self.level = size
        self.at = 0

    def take(self, tokens, now):
        gained = (now - self.at) * self.rate
        self.level = min(self.size, self.level + gained)
        self.at = now
        self.level -= tokens
        return max(0, -self.level / self.rate)


def morning(contracts):
    """Sends them all. Gives the refusals, and the minutes."""
    ours = Bucket(OUR_LIMIT, size=40_000)
    theirs = Bucket(1_000_000, size=200_000)  # the provider
    now = refused = 0
    for n in range(contracts):
        now += ours.take(40_000, now)
        others = 300_000 / 60 * (now - theirs.at)  # so far
        theirs.take(others, now)
        if theirs.level < 40_000:
            refused += 1  # and it takes nothing out
        else:
            theirs.take(40_000, now)
    return refused, now / 60


refused, minutes = morning(contracts=100)
print(f"{refused} refused, and it took {minutes:.1f} minutes")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("calls that the provider refused", refused, 0)
check("all sent within seven minutes", minutes <= 7, True)
check("and it holds for a line that's ten times as long", morning(contracts=1_000)[0], 0)
