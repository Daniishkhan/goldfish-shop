# Exercise 11.1: Under ten seconds
#
# The support widget must reply within 10 seconds at 80 tokens a second (at most 800 total
# tokens for thinking plus the 150-token answer). Currently `EFFORT` is set to `"high"`,
# which writes 1,200 thinking tokens and takes 16.9 seconds. Change `EFFORT` so every
# reply arrives in 10 seconds or less.

EFFORT = "high"  # <- change this line ("low", "medium", or "high")
THINKING = {"low": 200, "medium": 800, "high": 1_200}
ANSWER_TOKENS = 150
SPEED = 80  # tokens a second


def latency_seconds(effort: str) -> float:
    return (THINKING[effort] + ANSWER_TOKENS) / SPEED


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


wait = latency_seconds(EFFORT)
print(f"effort={EFFORT}: {wait:.2f} seconds")
check("valid effort level", EFFORT in THINKING, True)
check("arrives within 10 seconds", wait <= 10.0, True)
