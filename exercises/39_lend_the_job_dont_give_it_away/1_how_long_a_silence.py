# Exercise 39.1: How long a silence? (about 5 minutes)
#
# A worker renews its lease each time a piece of the answer arrives. Here are three
# healthy files, with the second at which each piece arrived. The lease is 10 seconds, so
# two of them are taken away from workers that are doing fine.
#
# Set `LEASE_SECONDS` so that every healthy worker keeps its file, and a crash is still
# noticed within 30 seconds.

LEASE_SECONDS = 10  # <- change this number

pieces = {
    "3 pages": [4, 6, 8, 9],
    "a bad scan": [14, 15, 19, 26],
    "120 pages": [22, 25, 29, 31, 36, 45],
}


def longest_silence(times: list[int]) -> int:
    starts = [0, *times]
    return max(end - start for start, end in zip(starts, times))


for name, times in pieces.items():
    print(f"{name}: done after {times[-1]}s,",
          f"longest silence {longest_silence(times)}s")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


lost = [name for name, times in pieces.items()
        if longest_silence(times) >= LEASE_SECONDS]
check("healthy files that are taken away", lost, [])
check("a crash is noticed within 30 seconds", LEASE_SECONDS <= 30, True)
