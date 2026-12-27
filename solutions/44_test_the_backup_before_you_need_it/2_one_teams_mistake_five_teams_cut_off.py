# Exercise 44.2: One team's mistake, five teams cut off (about 10 minutes)
#
# The gateway calls this function after every failed call. It treats all errors alike, so
# a team that sends five requests that are too long switches the provider off for
# everybody.
#
# `provider` is a dict: `failed` is how often it has failed in a row, and the gateway
# doesn't ask it before `rest_until`. Keep what the function does for all other errors,
# and give two kinds their own way out:
#
# - `BadRequest`: the request is wrong, so return `"give up"`. The provider did answer,
#   so it's well: set `failed` back to 0, and leave `rest_until` alone.
# - `Busy`: we've used up our allowance there. Return `"next route"`, and let the
#   provider rest until `error.wait` seconds from `now`. It isn't broken, so `failed`
#   stays as it is.


class BadRequest(Exception):
    pass


class Busy(Exception):
    def __init__(self, wait: int):
        self.wait = wait  # in seconds, from the provider


def after_error(error, provider, now):
    if isinstance(error, BadRequest):
        provider["failed"] = 0
        return "give up"
    if isinstance(error, Busy):
        provider["rest_until"] = now + error.wait
        return "next route"
    provider["failed"] += 1
    if provider["failed"] >= 5:
        provider["rest_until"] = now + 30
    return "next route"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def look(error, failed=0, rest_until=0, now=100):
    provider = {"failed": failed, "rest_until": rest_until}
    return after_error(error, provider, now), provider


broken = ConnectionError("529")
check("the provider is down: one more failure", look(broken, failed=2), ("next route", {"failed": 3, "rest_until": 0}))
check("the fifth in a row: it rests", look(broken, failed=4), ("next route", {"failed": 5, "rest_until": 130}))
check("a timeout counts as well", look(TimeoutError(), failed=4, now=200), ("next route", {"failed": 5, "rest_until": 230}))
check("a request that's too long", look(BadRequest("too long"), failed=4), ("give up", {"failed": 0, "rest_until": 0}))
check("it leaves the rest alone", look(BadRequest("too long"), failed=1, rest_until=90), ("give up", {"failed": 0, "rest_until": 90}))
check("we've used up our allowance", look(Busy(12), failed=2), ("next route", {"failed": 2, "rest_until": 112}))
check("the same, with four failures already", look(Busy(45), failed=4, now=300), ("next route", {"failed": 4, "rest_until": 345}))
