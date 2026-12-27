# Exercise 55.2: Thirty-two good jobs, thrown away (about 15 minutes)
#
# An engineer needs a visa, and would like help with moving. Their script reads what each
# posting says, and sorts it. Most postings mention neither, and it rules out every one of
# those, because it takes silence for a no. It also takes "where applicable" for a yes.
#
# Fix `reply(needs, said)`. `needs` says how much each thing matters: `"must"` or
# `"nice"`. `said` has what the company wrote: `"yes"`, `"no"`, something vaguer like
# `"where applicable"`, or `None` if it wrote nothing. A thing can also be missing from
# `said`, and that's silence too.
#
# Return two lists of names:
#
# - `ask`: everything that isn't a clear `"yes"` or `"no"`. The musts come first, and
#   after that the order is the one in `needs`.
# - `stop`: the musts that got a clear `"no"`. A `"no"` to something that's only nice
#   goes in neither list.


def reply(needs, said):
    ask, stop = [], []
    for need in sorted(needs, key=lambda n: needs[n] != "must"):
        answer = said.get(need)
        if answer == "no" and needs[need] == "must":
            stop.append(need)
        elif answer not in ("yes", "no"):
            ask.append(need)
    return ask, stop


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


needs = {"moving costs": "nice", "visa": "must", "a second monitor": "nice", "two days at home": "must"}
nothing = dict.fromkeys(needs)
order = ["visa", "two days at home", "moving costs", "a second monitor"]
check("the posting says nothing: ask, and the musts come first", reply(needs, nothing), (order, []))
check("a thing that's missing is silence too", reply(needs, {}), (order, []))
check("a clear yes needs no question", reply(needs, {**nothing, "visa": "yes"}), (order[1:], []))
check("a clear no to a must", reply(needs, {**nothing, "visa": "no"}), (order[1:], ["visa"]))
check("a clear no to something nice", reply(needs, {**nothing, "moving costs": "no"}), (["visa", "two days at home", "a second monitor"], []))
check("'where applicable' isn't a yes", reply(needs, {**nothing, "visa": "where applicable", "moving costs": "yes"}), (["visa", "two days at home", "a second monitor"], []))
check("two musts, and both are a no", reply(needs, {"visa": "no", "two days at home": "no", "moving costs": "yes", "a second monitor": "yes"}), ([], ["visa", "two days at home"]))
check("everything is a yes", reply(needs, dict.fromkeys(needs, "yes")), ([], []))
postings = [{"visa": "yes"}] * 2 + [{"moving costs": "yes"}] * 3 + [{"moving costs": "where applicable"}] + [{}] * 32
check("38 postings: how many are ruled out", sum(bool(reply({"visa": "must", "moving costs": "nice"}, p)[1]) for p in postings), 0)
check("and how many need the question about a visa", sum("visa" in reply({"visa": "must", "moving costs": "nice"}, p)[0] for p in postings), 36)
