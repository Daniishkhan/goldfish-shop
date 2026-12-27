# Exercise 19.5: A store that can forget (about 45 minutes)
#
# Build the whole thing in one class. `LIMITS` says how many days each subject may be used
# without asking.
#
# - `write(customer, about, value, said)` keeps a note and returns `True`. `said` is the
#   day the customer said it. It returns `False` and keeps nothing if the subject isn't in
#   `LIMITS`, or if the customer has asked to be forgotten on that day or later.
# - `find(customer, today)` returns a dict with each subject that has a note: `{"modem":
#   ("hall", "use")}`. The value is the one that was said last, and among notes from the
#   same day, the one that was written last. The second word is `"use"` if it was said at
#   most `LIMITS[about]` days ago, and `"ask"` if it's older. Notes that were said after
#   `today` don't count yet.
# - `history(customer, about)` returns every value, as a list of `(said, value)`, oldest
#   first. It's what you need when a customer asks "why did you send it there?"
# - `forget(customer, today)` removes everything this customer has said, and returns how
#   many notes that was. Nothing said up to and including `today` may ever be written
#   again. It only keeps the customer's number and the day.

from datetime import date

LIMITS = {"language": 730, "modem": 365, "visits": 90}


class Notes:
    def __init__(self):
        self.notes = []
        self.forgotten = {}

    def write(self, customer: int, about: str,
              value: str, said: date) -> bool:
        until = self.forgotten.get(customer, date.min)
        if about not in LIMITS or said <= until:
            return False
        self.notes.append((customer, about, said, value))
        return True

    def find(self, customer: int, today: date) -> dict:
        found = {}
        for about, limit in LIMITS.items():
            told = [(said, value) for said, value
                    in self.history(customer, about)
                    if said <= today]
            if told:
                said, value = told[-1]
                old = (today - said).days > limit
                found[about] = (value, "ask" if old else "use")
        return found

    def history(self, customer: int, about: str) -> list:
        told = [(said, value) for who, what, said, value
                in self.notes
                if who == customer and what == about]
        return sorted(told, key=lambda pair: pair[0])

    def forget(self, customer: int, today: date) -> int:
        kept = [n for n in self.notes if n[0] != customer]
        gone = len(self.notes) - len(kept)
        self.notes = kept
        self.forgotten[customer] = max(
            today, self.forgotten.get(customer, date.min))
        return gone


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from datetime import timedelta

march, may, june = date(2026, 3, 2), date(2026, 5, 11), date(2026, 6, 8)

store = Notes()
check("a note is kept", store.write(4417, "modem", "basement", march), True)
check("and found", store.find(4417, june), {"modem": ("basement", "use")})
check("by its own customer only", store.find(9020, june), {})
check("a subject that isn't ours to note", store.write(4417, "plan", "Basic", march), False)
check("so it isn't there", store.find(4417, june), {"modem": ("basement", "use")})

store.write(4417, "modem", "hall", may)
store.write(4417, "modem", "garage", date(2026, 4, 1))  # an older call, read late
check("what was said last wins", store.find(4417, june), {"modem": ("hall", "use")})
check("the history, oldest first", store.history(4417, "modem"), [(march, "basement"), (date(2026, 4, 1), "garage"), (may, "hall")])
check("on 1 May, the last thing they'd said was", store.find(4417, date(2026, 5, 1)), {"modem": ("garage", "use")})
check("the history of something they never mentioned", store.history(4417, "language"), [])

store.write(9020, "visits", "mornings", march)
store.write(9020, "visits", "after five", march)
store.write(9020, "language", "Arabic", march)
check("two answers on one day: the later one wins", store.find(9020, march), {"visits": ("after five", "use"), "language": ("Arabic", "use")})
check("90 days on", store.find(9020, march + timedelta(days=90))["visits"], ("after five", "use"))
check("91 days on, and each subject has its own limit", store.find(9020, march + timedelta(days=91)), {"visits": ("after five", "ask"), "language": ("Arabic", "use")})

another = Notes()
check("two stores don't share their notes", another.find(4417, june), {})

check("forget 4417: this many notes go", store.forget(4417, june), 3)
check("nothing's found", store.find(4417, june), {})
check("and there's no history", store.history(4417, "modem"), [])
left = repr(vars(store))
check("what they said isn't kept anywhere", [word for word in ("basement", "garage", "hall") if word in left], [])
check("a job reads the call from May again", store.write(4417, "modem", "hall", may), False)
check("and one from today", store.write(4417, "modem", "hall", june), False)
check("so there's still nothing", store.find(4417, june), {})
check("tomorrow they ring again", store.write(4417, "modem", "attic", june + timedelta(days=1)), True)
check("and that's found", store.find(4417, june + timedelta(days=2)), {"modem": ("attic", "use")})
check("the other customer still has theirs", store.find(9020, march), {"visits": ("after five", "use"), "language": ("Arabic", "use")})
check("forget them again: only the new one goes", store.forget(4417, june + timedelta(days=3)), 1)
check("a customer that we know nothing about", store.forget(5555, june), 0)
check("and what they said before is refused too", store.write(5555, "language", "French", may), False)
