# Exercise 16.3: Build find_tool
#
# Write `find_tool(query, catalog, limit=3)`. Each entry in `catalog` is `(name,
# description)`. Split `query` into lowercase words. For each tool, count how many
# distinct query words appear in `f"{name} {description}".lower()` (treating `_` in `name`
# as a space too). Return the top `limit` matching tool names (skipping tools with 0
# matches), sorted by highest match count first and alphabetically by `name` to break
# ties.


def find_tool(query: str, catalog: list[tuple[str, str]], limit: int = 3) -> list[str]:
    words = set(query.lower().split())
    scored = []
    for name, desc in catalog:
        text = f"{name.replace('_', ' ')} {desc}".lower()
        hits = sum(w in text for w in words)
        if hits > 0:
            scored.append((-hits, name))
    scored.sort()
    return [name for _, name in scored[:limit]]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


catalog = [
    ("billing__refund_order", "Issue a refund for an order"),
    ("billing__list_invoices", "List customer invoices"),
    ("docs__search_policy", "Search refund and return policy"),
    ("git__diff", "Show git changes"),
]

check("refund query ranks refund tools", find_tool("refund order", catalog, 2), [
    "billing__refund_order",
    "docs__search_policy",
])
check("tie breaks alphabetically", find_tool("policy invoices", catalog, 2), [
    "billing__list_invoices",
    "docs__search_policy",
])
check("no matches returns empty", find_tool("kubernetes", catalog, 3), [])
