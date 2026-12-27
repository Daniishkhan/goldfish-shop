# Exercise 15.2: Silent no-op
#
# The `update_price` tool says `"ok"` even when `sku` isn't in the catalogue, so the agent
# tells the customer the price is updated when nothing changed. Fix the bug so a missing
# SKU returns a clear error naming the unknown SKU and listing the known ones.


def update_price(catalogue: dict[str, int], sku: str, cents: int) -> str:
    if cents <= 0:
        return "error: cents must be positive (for example 1500 for $15.00)"
    if sku in catalogue:
        catalogue[sku] = cents
        return f"updated {sku} to {cents} cents"
    known = ", ".join(sorted(catalogue))
    return f"error: unknown sku {sku!r}; valid skus are: {known}"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


cat = {"mug-blue": 1200, "tea-tin": 1800}
check("valid update works", update_price(cat, "mug-blue", 1400), "updated mug-blue to 1400 cents")
check("price really changed", cat["mug-blue"], 1400)

err = update_price(cat, "mug-red", 1400)
check("missing sku returns error", err.startswith("error:"), True)
check("names missing sku", "mug-red" in err, True)
check("teaches valid skus", "mug-blue" in err and "tea-tin" in err, True)
