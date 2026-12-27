# Exercise 20.1: Overlap until no sentence breaks
#
# A fixed-word splitter cuts a document into overlapping windows of `size = 10` words,
# stepping forward by `size - OVERLAP` words each time. Right now `OVERLAP = 0`, so the
# 6-word clause `"within thirty calendar days here except"` (words 5 to 10) gets split
# across the 10-word boundary. Change `OVERLAP` to the smallest integer so that the entire
# 6-word clause appears intact inside at least one chunk.

OVERLAP = 0  # <- change this number


def split_words(words: list[str], size: int = 10, overlap: int = 0) -> list[str]:
    step = size - overlap
    return [" ".join(words[i : i + size]) for i in range(0, len(words), step)]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


doc = (
    "Customers can request full refunds within thirty calendar days here "  # 0..9
    "except for annual plans today because yearly billing is locked "       # 10..19
    "please check your invoice before opening a support ticket"
).split()
clause = "within thirty calendar days here except"  # words 5..10 across the boundary
chunks = split_words(doc, size=10, overlap=OVERLAP)
print("chunks:", len(chunks))
check("clause intact in a chunk", any(clause in c for c in chunks), True)
prev = split_words(doc, size=10, overlap=OVERLAP - 1)
check("smallest overlap that keeps it intact", any(clause in c for c in prev), False)
