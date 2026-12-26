# Exercise 17.1: A timestamp on line 1
#
# Every request starts with the time, so none of it's ever read from the cache. Move one
# line, so that the time is the very last thing in the request. (The old time stays where
# it was, in the history.)

TOOLS = [("read_file", 2_000), ("send_email", 3_000)]
SYSTEM = [("the system prompt", 15_000)]


def request(history, message, time):
    parts = []
    parts.append((time, 10))  # <- move this line
    parts += TOOLS
    parts += SYSTEM
    parts += history
    parts.append(message)
    return parts


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


one = ("refund order 812", 500)
two = ("why was it late?", 500)
first = request([], one, "09:41:07")
second = request([one, ("09:41:07", 10)], two, "09:42:07")

same = [first[:n] == second[:n] for n in range(1, len(second) + 1)]
reused = sum(size for (_, size), ok in zip(second, same) if ok)
print(f"{reused:,} tokens reused, out of {sum(size for _, size in second):,}")
check("tokens reused", reused, 20_510)
check("nothing sent before has changed", second[: len(first)] == first, True)
check("the model still gets the time", ("09:42:07", 10) in second, True)
