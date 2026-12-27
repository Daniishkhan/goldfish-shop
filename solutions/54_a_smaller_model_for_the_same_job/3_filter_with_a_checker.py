# Exercise 54.3: Filter with a checker
#
# Write `distil_filter(examples, check_fn)` for synthetic teacher outputs. Each item in
# `examples` is `(prompt, answer)`. Keep an example only if `check_fn(prompt, answer)` is
# true and the normalised prompt (`prompt.strip().lower()`) hasn't been kept before.
# Return `(kept, dropped_count)` where `kept` preserves the original order.


def distil_filter(examples: list[tuple[str, str]], check_fn) -> tuple[list[tuple[str, str]], int]:
    kept = []
    seen = set()
    dropped = 0
    for prompt, answer in examples:
        key = prompt.strip().lower()
        if key in seen or not check_fn(prompt, answer):
            dropped += 1
            continue
        seen.add(key)
        kept.append((prompt, answer))
    return kept, dropped


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


VALID = {"billing", "refunds", "bugs"}
batch = [
    ("Double charge", "billing"),
    ("  double charge ", "billing"),
    ("App crashes on save", "bugs"),
    ("Mystery query", "vip_desk"),
    ("Empty reply", ""),
]
kept, dropped = distil_filter(batch, lambda p, a: a in VALID)
check("kept verified unique examples", kept, [("Double charge", "billing"), ("App crashes on save", "bugs")])
check("dropped count", dropped, 3)
