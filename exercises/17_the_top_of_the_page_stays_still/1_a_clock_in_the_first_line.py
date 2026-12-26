# Exercise 17.1: A clock in the first line
#
# Every request starts with the time, so none of it's ever read from the cache. Move one
# line, and bring the bill down. (The old time stays where it was, in the history.)

TOOLS = [("read a file", 2_000), ("send a letter", 3_000)]
RULES = [("the rule book", 15_000)]


def request(history, card, time):
    page = []
    page.append((time, 10))  # <- move this line
    page += TOOLS
    page += RULES
    page += history
    page.append(card)
    return page


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


one = ("a sign, please", 500)
two = ("which languages?", 500)
first = request([], one, "09:41")
second = request([one, ("09:41", 10)], two, "09:42")

same = [first[:n] == second[:n] for n in range(1, len(second) + 1)]
reused = sum(size for (_, size), ok in zip(second, same) if ok)
print(f"{reused:,} tokens reused, out of {sum(size for _, size in second):,}")
check("tokens reused", reused, 20_510)
check("nothing sent before has changed", second[: len(first)] == first, True)
check("she still gets the time", ("09:42", 10) in second, True)
