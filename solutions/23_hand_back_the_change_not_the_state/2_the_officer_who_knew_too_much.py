# Exercise 23.2: The officer who knew too much (about 10 minutes)
#
# `add_finding` makes a copy of the state before it changes anything, and still the copy
# that was kept at two o'clock gets findings from five past two.
#
# Fix it, so that it returns a new state with the finding in it, and the old one stays
# exactly as it was. That goes for a source that's already in there, too.


def add_finding(state, source, page, text):
    new = dict(state)
    pages = {**state["findings"].get(source, {}), page: text}
    new["findings"] = {**state["findings"], source: pages}
    return new


two = {"company": 4471,
       "findings": {"court": {"case 17": "nothing"}}}
five_past = add_finding(two, "news", "page 3", "sued in March")
print("at 14:00:", two["findings"])
print("at 14:05:", five_past["findings"])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


two = {"company": 4471, "findings": {"court": {"case 17": "nothing"}}}
later = add_finding(two, "news", "page 3", "sued in March")
check("a new source: the new state has it", later, {"company": 4471, "findings": {"court": {"case 17": "nothing"}, "news": {"page 3": "sued in March"}}})
check("and the old one doesn't", two, {"company": 4471, "findings": {"court": {"case 17": "nothing"}}})
last = add_finding(later, "court", "case 22", "fined")
check("one more page from the court: the new state has both", last["findings"]["court"], {"case 17": "nothing", "case 22": "fined"})
check("and the news is still there", last["findings"].get("news"), {"page 3": "sued in March"})
check("the state before it has one", later["findings"]["court"], {"case 17": "nothing"})
check("and so has the one at two o'clock", two["findings"], {"court": {"case 17": "nothing"}})
again = add_finding(last, "court", "case 17", "settled")
check("the same page again: the new text", again["findings"]["court"]["case 17"], "settled")
check("and the old state has the old text", last["findings"]["court"]["case 17"], "nothing")
