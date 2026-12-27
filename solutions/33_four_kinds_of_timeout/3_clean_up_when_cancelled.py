# Exercise 33.3: Clean up when cancelled
#
# Write `index_docs(docs, cancel_at, cleanup)`. It iterates over `docs` (keeping a count
# `done` starting at 0). Before processing doc index `i` (0-based), if `i == cancel_at`,
# call `cleanup(done)` and return `("cancelled", done)`. Otherwise process the doc (`done
# += 1`). If all docs finish without cancelling, return `("finished", done)`.


def index_docs(docs: list[str], cancel_at: int | None, cleanup) -> tuple[str, int]:
    done = 0
    for i, _doc in enumerate(docs):
        if cancel_at is not None and i == cancel_at:
            cleanup(done)
            return ("cancelled", done)
        done += 1
    return ("finished", done)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


cleaned = []
docs = ["a.pdf", "b.pdf", "c.pdf", "d.pdf"]

check("cancels mid-way", index_docs(docs, 2, cleaned.append), ("cancelled", 2))
check("ran cleanup with progress", cleaned, [2])

cleaned.clear()
check("finishes without cancel", index_docs(docs, None, cleaned.append), ("finished", 4))
check("no cleanup needed on finish", cleaned, [])
