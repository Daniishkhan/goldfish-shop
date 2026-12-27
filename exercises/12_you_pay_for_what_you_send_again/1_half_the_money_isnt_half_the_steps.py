# Exercise 12.1: Half the money isn't half the steps (about 5 minutes)
#
# There's no cache here. The agent starts with 10,000 tokens, each step adds 1,000, and 50
# steps cost $3.60. The team is told to get a claim down to $1.80 by stopping the agent
# earlier. "So it gets 25 steps", says the first person to answer.
#
# Set `STEPS` to the most steps that you can have for $1.80.

STEPS = 50  # <- change this number


def dollars(steps: int) -> float:
    sent = sum(10_000 + 1_000 * step for step in range(steps))
    return (sent * 2 + steps * 300 * 10) / 1_000_000


print(f"{STEPS} steps cost ${dollars(STEPS):.2f}")
last = dollars(STEPS) - dollars(STEPS - 1)
print(f"the last one cost ${last:.3f}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("it costs no more than $1.80", dollars(STEPS) <= 1.80, True)
check("and one more step wouldn't fit", dollars(STEPS + 1) > 1.80, True)
