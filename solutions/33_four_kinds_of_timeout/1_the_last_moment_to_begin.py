# Exercise 33.1: The last moment to begin (about 5 minutes)
#
# Another team promises its reports within three hours, and gives one try at most an hour.
# Here's how long healthy reports have taken. The limit on the queue is wrong, so some
# requests are begun when they can't be finished.
#
# Set `QUEUE` so that a request which is begun always has time for one whole try. Don't
# refuse any request that still has that much time.

PROMISE = 180  # minutes, from the request to the report
TRY = 60       # the most that one try may take
QUEUE = 120    # <- change this number

healthy = [22, 31, 38, 52]


def ends_at(waited, takes):
    """When a report is done, or None if it's refused."""
    if waited > QUEUE:
        return None
    return waited + takes


for takes in healthy:
    print(f"begun at the last moment, takes {takes}:",
          f"ends at {ends_at(QUEUE, takes)}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


last = max(waited for waited in range(500) if ends_at(waited, TRY) is not None)
check("begun as late as it may be, and using its whole try, it ends by", ends_at(last, TRY) <= PROMISE, True)
check("a request with 60 minutes left is still begun", ends_at(PROMISE - 60, TRY), PROMISE)
check("a request with 59 minutes left is refused", ends_at(PROMISE - 59, TRY), None)
