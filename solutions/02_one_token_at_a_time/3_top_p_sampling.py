# Exercise 2.3: Top-p sampling
#
# Write `top_p_tokens(probs, p)`. Given a dict mapping token strings to probabilities
# (summing to 1.0), sort them from highest probability to lowest and keep adding tokens
# until the running total is at least `p`. Return the kept tokens as a list in that sorted
# order, with at least one token kept.


def top_p_tokens(probs: dict[str, float], p: float) -> list[str]:
    ranked = sorted(probs.items(), key=lambda item: (-item[1], item[0]))
    kept = []
    total = 0.0
    for token, weight in ranked:
        kept.append(token)
        total += weight
        if total >= p:
            break
    return kept


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


dist = {"card": 0.65, "bank": 0.25, "cash": 0.08, "dog": 0.02}
check("p=0.90 drops the tail", top_p_tokens(dist, 0.90), ["card", "bank"])
check("p=0.95 includes cash", top_p_tokens(dist, 0.95), ["card", "bank", "cash"])
check("p=0.50 still keeps the top one", top_p_tokens(dist, 0.50), ["card"])
check("p=1.0 keeps all", top_p_tokens(dist, 1.0), ["card", "bank", "cash", "dog"])
