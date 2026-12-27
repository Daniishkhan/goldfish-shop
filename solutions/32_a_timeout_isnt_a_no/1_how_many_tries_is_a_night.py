# Exercise 32.1: How many tries is a night? (about 5 minutes)
#
# The bank's system goes down for maintenance, and that can take ten hours. Your payments
# have to outlast it. But the bank only remembers a key for 24 hours, so no try may go out
# later than 23 hours after the first.
#
# The waits double from one second and stop growing at an hour. Set `TRIES` so that the
# last try falls between those two limits.

TRIES = 30  # <- change this number


def wait_before_retry(n: int) -> int:
    return min(3600, 2 ** (n - 1))  # seconds


waits = [wait_before_retry(n) for n in range(1, TRIES)]
print("the first waits, in seconds:", waits[:6])
print(f"{TRIES} tries take {sum(waits) / 3600:.1f} hours")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


hours = sum(wait_before_retry(n) for n in range(1, TRIES)) / 3600
check("the last try comes after the maintenance", hours >= 10, True)
check("and before the bank forgets the key", hours <= 23, True)
