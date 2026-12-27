# Exercise 23.1: The rule that loses nothing (about 5 minutes)
#
# Four rules for joining a source's findings to the ones that are already there. The
# updates arrive in any order, and on a bad night one of them comes twice.
#
# Set `JOIN` to the rule with which all five sources end up in the state, once each.


def replace(old, new):
    return new


def append(old, new):
    both = {**old, **new}
    return {s: old.get(s, []) + new.get(s, []) for s in both}


def by_key(old, new):
    return {**old, **new}


def fullest(old, new):
    return new if len(new) >= len(old) else old


JOIN = by_key  # <- change this one

arrived = [
    {"accounts": ["owes $41 million"]}, {"owners": []},
    {"news": ["sued in March"]}, {"news": ["sued in March"]},
    {"contracts": ["rent is late"]}, {"court": ["case 17"]},
]
findings = {}
for update in arrived:
    findings = JOIN(findings, update)
for source, found in findings.items():
    print(f"{source}: {found}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from itertools import permutations

right = {"accounts": ["owes $41 million"], "owners": [], "news": ["sued in March"], "contracts": ["rent is late"], "court": ["case 17"]}
check("the sources that are in the state", sorted(findings), sorted(right))
check("what the news says", findings.get("news"), ["sued in March"])
ends = []
for order in permutations(arrived):
    end = {}
    for update in order:
        end = JOIN(end, update)
    if end != right:
        ends.append(end)
check("orders that end in something else, out of 720", len(ends), 0)
