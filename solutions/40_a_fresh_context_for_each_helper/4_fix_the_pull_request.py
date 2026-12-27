# Exercise 40.4: Fix the pull request (about 30 minutes)
#
# This is the summary from "Read this code". Five small borrowers never showed what's
# wrong with it. The checks below are twenty large ones.
#
# Don't write sentences any more. Return a dict:
#
# - `behind`: what `exposure` gives you. It's ready, below the line: `exposure(facts,
#   loans)`, where `facts` has the customers that each borrower names, as `{"Alder":
#   {"Halden Motors": 14}, …}`, and `loans` is `job["loans"]`.
# - `unread`: the borrowers whose helper didn't finish, in the order of `files`
#
# `model.ask(messages, most)` starts a helper. Everything that it knows is in `messages`.
# The brief may have a key `"rules"` for the job's rules, and `"only_above": 0` makes it
# name every customer.
#
# What you get back has `stop`, `customers` and `cents`. A `stop` other than `"finished"`
# means that it was cut off, and what it found by then doesn't count. `ask` can also raise
# an error, and then that borrower is unread. Don't try again.
#
# `most` is how many cents a helper may spend. All of them together may not spend more
# than `job["cents"]`, and a helper that uses up its own part mustn't take the others'. So
# give each the same part, in whole cents. Any order will do, and so will one after
# another.


def committee(job, files, model):
    facts, unread = {}, []
    each = job["cents"] // len(files)
    for name, file in files.items():
        brief = {
            "read": file,
            "find": "customers",
            "only_above": 0,
            "rules": job["rules"],
        }
        try:
            reply = model.ask([brief], most=each)
        except Exception:
            unread.append(name)
            continue
        if reply.stop == "finished":
            facts[name] = reply.customers
        else:
            unread.append(name)
    return {"behind": exposure(facts, job["loans"]),
            "unread": unread}


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from types import SimpleNamespace


def exposure(facts, loans):
    """The loans behind each customer, in millions."""
    behind = {}
    for borrower, customers in facts.items():
        for customer in customers:
            behind[customer] = behind.get(customer, 0) + loans[borrower]
    return behind


class Model:
    """A stand-in for helpers. Each reads one file, and does what its brief says and nothing else."""

    def __init__(self, files):
        self.files, self.asked, self.spent, self.crowded, self.untold = files, [], 0, 0, 0

    def ask(self, messages, most):
        briefs = [m for m in messages if isinstance(m, dict) and "read" in m]
        if not briefs:  # somebody wants a text
            return SimpleNamespace(stop="finished", text="No borrower depends on one customer.", customers={}, cents=1)
        brief = briefs[-1]
        self.crowded += len(messages) > 1
        self.asked.append(brief["read"])
        file = self.files[brief["read"]]
        if file.get("error"):
            raise file["error"]
        cost = min(file.get("cents", 4), most)
        self.spent += cost
        if file.get("cents", 4) > most:
            return SimpleNamespace(stop="out of money", text="I'll open the file first.", customers=dict(list(file["audited"].items())[:1]), cents=cost)
        if file.get("stop"):
            return SimpleNamespace(stop=file["stop"], text="", customers=dict(list(file["audited"].items())[:1]), cents=cost)
        rules = brief.get("rules") or []
        told = all(rule in rules for rule in RULES)
        self.untold += not told
        page = file["audited"] if told else file.get("forecast", file["audited"])
        found = {customer: share for customer, share in page.items() if share > brief.get("only_above", 0)}
        return SimpleNamespace(stop="finished", text=", ".join(found), customers=found, cents=cost)


RULES = ["Use the audited figures, never the forecast.", "Amounts are in dollars."]
LOANS = {"Alder": 42, "Brightwell": 18, "Corvo": 35, "Dunmore": 22, "Elstree": 28, "Fenwick": 15, "Garrow": 31, "Hallam": 20, "Ironbridge": 26, "Juniper": 38,
         "Kestrel": 24, "Lomond": 30, "Marlow": 12, "Norland": 24, "Oakham": 21, "Pembury": 25, "Quarry": 33, "Redcar": 19, "Selby": 14, "Thorne": 23}
HALDEN = {"Alder": 14, "Corvo": 17, "Elstree": 12, "Garrow": 19, "Ironbridge": 15, "Kestrel": 11, "Norland": 16}


def run(cents=200, **special):
    files, pages = {name: f"credit/{name.lower()}.txt" for name in LOANS}, {}
    for name, path in files.items():
        audited = {"Halden Motors": HALDEN[name]} if name in HALDEN else {}
        pages[path] = {"audited": audited, **special.get(name, {})}
    model = Model(pages)
    job = {"cents": cents, "rules": list(RULES), "loans": dict(LOANS)}
    got = committee(job, files, model)
    return (got if isinstance(got, dict) else {"behind": got, "unread": got}), model


got, model = run()
check("the loans behind each customer", got.get("behind"), {"Halden Motors": 210})
check("and everybody was read", got.get("unread"), [])
check("each file was read once", len(model.asked), 20)
check("helpers that had more than their own brief in front of them", model.crowded, 0)

got, model = run(Hallam={"audited": {"Tern Books": 1}, "forecast": {"Tern Books": 30, "Crossley Stores": 25}})
check("a file with a forecast in it, that isn't to be used", got.get("behind"), {"Halden Motors": 210, "Tern Books": 20})
check("helpers that weren't told all the rules", model.untold, 0)

got, model = run(Garrow={"stop": "usage limit"})
check("a helper that was cut off: unread", got.get("unread"), ["Garrow"])
check("and what it had by then doesn't count", got.get("behind"), {"Halden Motors": 179})

got, model = run(Dunmore={"error": ConnectionError("no answer")}, Thorne={"error": RuntimeError("an error that's new to you")})
check("two helpers that crashed: unread", got.get("unread"), ["Dunmore", "Thorne"])
check("and the others weren't affected", got.get("behind"), {"Halden Motors": 210})

got, model = run(cents=130, Alder={"cents": 5000})
check("a helper that never stops spending: unread", got.get("unread"), ["Alder"])
check("it didn't take the others' money", got.get("behind"), {"Halden Motors": 168})
check(f"the whole job stays within 130 cents: it spent {model.spent}", model.spent <= 130, True)

got, model = run(cents=130, **{name: {"cents": 5000} for name in LOANS})
check("none of them ever stops: the job's budget still holds", model.spent <= 130, True)
check("and all 20 are unread", got.get("unread"), list(LOANS))
