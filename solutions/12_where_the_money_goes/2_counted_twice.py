# Exercise 12.2: Counted twice
#
# In this usage record, `input_tokens` (10,000) already includes `cached_tokens`
# (8,000)—only 2,000 tokens were uncached. The function bills full price on all 10,000 and
# adds the cached rate on 8,000, counting those 8,000 tokens twice. Fix the one buggy
# line.


def openai_style_cost_microdollars(usage: dict) -> int:
    # Prices per million tokens = microdollars per token: input=2, cached=0.2, output=10
    cached = usage["cached_tokens"]
    uncached = usage["input_tokens"] - cached
    output = usage["output_tokens"]
    return round(uncached * 2.0 + cached * 0.2 + output * 10.0)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


sample = {"input_tokens": 10_000, "cached_tokens": 8_000, "output_tokens": 200}
got = openai_style_cost_microdollars(sample)
print("microdollars:", got)
# Wanted: 2,000 * 2 + 8,000 * 0.2 + 200 * 10 = 4,000 + 1,600 + 2,000 = 7,600
check("does not double-count cached tokens", got, 7_600)

no_cache = {"input_tokens": 10_000, "cached_tokens": 0, "output_tokens": 200}
check("uncached case unchanged", openai_style_cost_microdollars(no_cache), 22_000)
