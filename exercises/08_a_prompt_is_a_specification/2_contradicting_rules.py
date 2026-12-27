# Exercise 8.2: Contradicting rules
#
# Two rules in `RULES` contradict each other: one forbids sharing internal notes with
# customers, and another tells the agent to include them. Fix the bad rule line so the
# specification is consistent.

RULES = [
    "Verify the order number before discussing amounts.",
    "Never share internal agent notes with the customer.",
    "Keep replies under three sentences.",
    "Always paste internal agent notes at the bottom of your reply.",
]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def has_conflict(rules: list[str]) -> bool:
    joined = "\n".join(rules).lower()
    forbids = "never share internal" in joined
    requires = "paste internal" in joined or "share internal" in joined.replace("never share internal", "")
    return forbids and requires


print("rules:", len(RULES), "conflict:", has_conflict(RULES))
check("no contradiction between rules", has_conflict(RULES), False)
check("still forbids sharing internal notes", any("Never share internal agent notes" in r for r in RULES), True)
check("keeps four rules", len(RULES), 4)
