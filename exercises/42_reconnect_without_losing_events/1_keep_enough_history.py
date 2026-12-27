# Exercise 42.1: Keep enough history
#
# A slow connection drops for up to 35 events while a tool emits progress updates.
# Currently the stream ring-buffer only keeps `KEEP_LAST = 10` events, so reconnecting
# clients lose their place and have to reload from scratch. Set `KEEP_LAST` to the
# smallest multiple of 10 that keeps all 35 missed events available.

KEEP_LAST = 10  # <- change this number

stream = list(range(1, 101))  # events 1..100
buffer = stream[-KEEP_LAST:]
last_seen = 65  # missed 35 events: 66..100
can_resume = buffer[0] <= last_seen + 1
print(f"keeping {KEEP_LAST}: oldest={buffer[0]}, can_resume={can_resume}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("multiple of 10", KEEP_LAST % 10, 0)
check("covers 35 missed events", can_resume, True)
smaller = stream[-(KEEP_LAST - 10):] if KEEP_LAST > 10 else stream
check("smallest multiple of 10", KEEP_LAST == 10 or smaller[0] > last_seen + 1, True)
