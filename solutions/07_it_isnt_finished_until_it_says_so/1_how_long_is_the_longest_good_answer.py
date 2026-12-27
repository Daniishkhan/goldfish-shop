# Exercise 7.1: How long is the longest good answer? (about 5 minutes)
#
# These four summaries are all good, and the limit cuts three of them off. The limit
# counts everything that the model writes, and that includes the thinking that you don't
# see.
#
# Set `MAX_TOKENS` so that all four fit. But a model can also get stuck and repeat itself
# until it hits the limit, and such an answer mustn't cost more than 5 cents. The example
# price is $10 for a million output tokens.

MAX_TOKENS = 4_000  # <- change this number

summaries = {  # the thinking, and then the text
    "supply contract": (0, 800),
    "framework agreement": (0, 1_400),
    "lease with side letters": (600, 1_500),
    "bad scan of a lease": (1_900, 1_650),
}


def stop_reason(thinking, text):
    fits = thinking + text <= MAX_TOKENS
    return "end_turn" if fits else "max_tokens"


for name, (thinking, text) in summaries.items():
    left = min(text, max(0, MAX_TOKENS - thinking))
    print(f"{name}: {left} of {text} tokens of text,",
          stop_reason(thinking, text))
print(f"stuck: {MAX_TOKENS * 10 / 10_000:.1f} cents")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


cut = [name for name, parts in summaries.items()
       if stop_reason(*parts) != "end_turn"]
check("good summaries that are cut off", cut, [])
check("a stuck one costs 5 cents or less", MAX_TOKENS * 10 / 10_000 <= 5, True)
