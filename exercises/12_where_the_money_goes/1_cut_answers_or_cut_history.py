# Exercise 12.1: Cut answers or cut history?
#
# Halving `ANSWER_TOKENS` from 300 to 150 only cut the 50-step bill from $3.60 to $3.53.
# Leave `ANSWER_TOKENS` at 150, and lower `STEP_GROWTH` (how many tokens are added to the
# history at each step) until the total 50-step bill drops below $1.50.

ANSWER_TOKENS = 150
STEP_GROWTH = 1_000  # <- change this number


def fifty_step_bill(answer_tokens: int, step_growth: int) -> float:
    tokens_in = sum(10_000 + step_growth * i for i in range(50))
    tokens_out = 50 * answer_tokens
    return (tokens_in * 2 + tokens_out * 10) / 1_000_000


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


bill = fifty_step_bill(ANSWER_TOKENS, STEP_GROWTH)
print(f"growth={STEP_GROWTH}: ${bill:.2f}")
check("non-negative growth", STEP_GROWTH >= 0, True)
check("50-step bill is under $1.50", bill < 1.50, True)
