# Exercise 22.1: Put five tools in the right tier
#
# Tools sit in three risk tiers: `1` = read-only (`allow`), `2` = reversible (`allow` +
# log), `3` = irreversible (`ask` human approval). Four tools are already in the right
# tier, while `"send_email"` is wrongly marked `1` (`read-only`), letting prompt
# injections send mail with no approval. Change that one number so all five tools sit in
# the right tier.

TIERS = {
    "read_inbox": 1,
    "search_docs": 1,
    "draft_reply": 2,
    "refund_card": 3,
    "send_email": 3,  # <- change this number
}


def requires_approval(tool: str) -> bool:
    return TIERS[tool] == 3


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("read_inbox stays tier 1", TIERS["read_inbox"], 1)
check("search_docs stays tier 1", TIERS["search_docs"], 1)
check("draft_reply stays tier 2 (reversible)", TIERS["draft_reply"], 2)
check("refund_card requires approval", requires_approval("refund_card"), True)
check("send_email requires approval", requires_approval("send_email"), True)
