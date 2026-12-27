# Exercise 18.1: Offload large tool outputs
#
# Ten tool results of 15,000 tokens each are piling up inside the conversation, costing
# 150,000 tokens per turn. Short outputs (like `"3 passed"`, 20 tokens) should stay inline
# so the model sees them at once. Change `OFFLOAD_AT` so the large build logs (2,500+
# tokens) are saved to files while the short outputs (<= 250 tokens) remain inline.

OFFLOAD_AT = 50_000  # <- change this number


def record_outputs(outputs: list[tuple[str, int]]) -> tuple[int, int]:
    """Returns (inline_tokens, offloaded_count), replacing offloaded items with 200-token notes."""
    inline = 0
    offloaded = 0
    for _, tok in outputs:
        if tok > OFFLOAD_AT:
            inline += 200
            offloaded += 1
        else:
            inline += tok
    return inline, offloaded


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


outputs = [
    ("test summary", 120),
    ("file snippet", 250),
    ("build log A", 2_500),
    ("build log B", 15_000),
]
inline_tokens, offloaded = record_outputs(outputs)
print(f"inline={inline_tokens}, offloaded={offloaded}")
check("both large logs offloaded", offloaded, 2)
check("short outputs stay inline and large become 200-token notes", inline_tokens, 120 + 250 + 200 + 200)
