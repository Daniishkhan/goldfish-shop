# Exercise 17.1: A clock in the first line
#
# Every request starts with the time, so none of it's ever read from the cache. Move one
# line, and bring the bill down.

TOOLS = [("read a file", 2_000), ("send a letter", 3_000)]
RULES = [("the rule book", 15_000)]


def request(history, time):
    page = []
    page += TOOLS
    page += RULES
    page += history
    page.append((time, 10))  # <- move this line
    return page


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from os.path import commonprefix

one = ("a sign, please", 500)
two = ("which languages?", 500)
first = request([one], "09:41")
second = request([one, two], "09:42")

reused = sum(size for _, size in commonprefix([first, second]))
paid_again = sum(size for _, size in second) - reused
print(f"{reused:,} tokens reused, {paid_again:,} paid for again")
check("tokens reused", reused, 20_500)
check("she still gets the time", ("09:42", 10) in second, True)
