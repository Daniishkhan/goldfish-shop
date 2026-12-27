# Exercise 35.4: Fix the pull request (about 30 minutes)
#
# This is the job from "Read this code". Rewrite it so that it survives a bad day.
#
# The server is below the line. For each signal or update it calls `check_<name>` first,
# if the class has one, with the same arguments. If that raises `Refused("why")`, nothing
# is written, and the sender is told why. Otherwise the message goes in the history, and
# then the method is called. After a deploy, the job is made again and the whole history
# is played to it, without the checks.
#
# What the checks below will send:
#
# - `approve(by, shown)`: `shown` is the list of fees that the person had in front of
#   them. If it isn't what the job proposes now, the yes is refused.
# - `refuse(by)`. Once there's an answer, any other answer is refused.
# - `add_fees(fees)`: may arrive twice. A fee that's there already isn't added again.
# - `time_up()`: silence is a no.
# - `open(who)`: a new signal. The first person to open a case is its reader.
# - `page(who)`: returns `{"fees": ..., "reader": ...}` and changes nothing.
#
# `next_step()` returns `"wait"`, `"close"`, or `("pay", amount, key)`. It pays for what
# was approved, at $60 a fee, even if more fees come in after the yes. The key is
# `refund-` and the case number.


class RefundJob:
    """One refund. Its messages are in the history."""

    def __init__(self, case, fees):
        self.case = case
        self.fees = list(fees)  # their dates, $60 each
        self.answer = None
        self.approved = None  # what was said yes to
        self.reader = None

    def add_fees(self, fees):  # a signal
        for fee in fees:
            if fee not in self.fees:
                self.fees.append(fee)

    def open(self, who):  # a signal
        self.reader = self.reader or who

    def check_approve(self, by, shown):
        self.check_refuse(by)
        if shown != self.fees:
            raise Refused(f"it's ${len(self.fees) * 60} now")

    def approve(self, by, shown):  # an update
        self.answer = "yes"
        self.approved = list(shown)

    def check_refuse(self, by):
        if self.answer:
            raise Refused(f"it's already a {self.answer}")

    def refuse(self, by):  # an update
        self.answer = "no"

    def time_up(self):  # a signal, from a 3-day timer
        self.answer = self.answer or "no"

    def page(self, who):  # a query
        return {"fees": list(self.fees), "reader": self.reader}

    def next_step(self):  # after every message
        if self.answer is None:
            return "wait"
        if self.answer == "no":
            return "close"
        amount = len(self.approved) * 60
        return ("pay", amount, f"refund-{self.case}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json


class Refused(Exception):
    pass


class Server:
    """Keeps the history, and one copy of the job in memory until the next deploy."""

    def __init__(self, case, fees):
        self.start, self.history, self.paid = json.dumps([case, fees]), [], {}
        self.deploy()

    def deploy(self):
        self.job = RefundJob(*json.loads(self.start))
        for row in self.history:
            name, args = json.loads(row)
            self.attempt(name, args)

    def attempt(self, name, args):
        try:
            return getattr(self.job, name)(*args)
        except Refused as error:
            return f"error: {name} raised Refused after it was written: {error}"
        except Exception as error:
            return f"error: {type(error).__name__}: {error}"

    def send(self, name, *args):
        row = json.dumps([name, args])
        try:
            if hasattr(self.job, "check_" + name):
                getattr(self.job, "check_" + name)(*json.loads(row)[1])
        except Refused:
            return "refused"
        except Exception as error:
            return f"error: {type(error).__name__}: {error}"
        self.history.append(row)
        said = self.attempt(name, json.loads(row)[1])
        return said if isinstance(said, str) and said.startswith("error") else "written"

    def ask(self, who="Ines"):
        said = self.attempt("page", [who])
        return json.loads(json.dumps(said))

    def fees(self, who="Ines"):
        said = self.ask(who)
        return said["fees"] if isinstance(said, dict) else said

    def step(self):
        """Carries out the next step. The bank ignores a key that it has seen before."""
        what = self.attempt("next_step", [])
        if isinstance(what, tuple) and what[0] == "pay":
            self.paid.setdefault(what[2], what[1])
            return "pay"
        return what


THREE = ["1 Oct", "1 Nov", "1 Dec"]

s = Server(812, THREE)
check("a new case", s.step(), "wait")
check("the page shows", s.ask(), {"fees": THREE, "reader": None})
check("Ines approves what she read", s.send("approve", "Ines", s.fees()), "written")
check("the job wants to", s.step(), "pay")
check("the bank has paid", s.paid, {"refund-812": 180})
s.deploy()
s.step()
check("a deploy straight after the payment: the bank has paid", s.paid, {"refund-812": 180})

s = Server(813, THREE)
seen = s.fees()
s.send("add_fees", ["1 Sep"])
check("the case changed while Ines was reading, so that yes is", s.send("approve", "Ines", seen), "refused")
check("and the job goes on", s.step(), "wait")
check("a yes that was refused isn't in the history", len(s.history), 1)
s.deploy()
check("nor is it there after a deploy", s.step(), "wait")
check("Ines reads it again, and approves", s.send("approve", "Ines", s.fees()), "written")
s.step()
check("the bank has paid", s.paid, {"refund-813": 240})

s = Server(814, THREE)
seen = s.fees()
s.send("add_fees", ["1 Sep"])
s.deploy()
check("the same with a deploy in between", s.send("approve", "Ines", seen), "refused")

s = Server(815, THREE)
s.send("approve", "Ines", s.fees())
s.send("add_fees", ["1 Aug", "1 Sep"])
s.step()
check("more fees come in just after the yes: the bank has paid", s.paid, {"refund-815": 180})
s.deploy()
s.step()
check("and after a deploy", s.paid, {"refund-815": 180})

s = Server(816, THREE)
s.send("add_fees", ["1 Sep"])
s.send("add_fees", ["1 Sep"])
check("a message that came twice", s.fees(), [*THREE, "1 Sep"])
s.send("add_fees", ["1 Dec", "1 Aug"])
check("one with an old fee and a new one", s.fees(), [*THREE, "1 Sep", "1 Aug"])

s = Server(817, THREE)
s.send("approve", "Ines", s.fees())
check("Omar refuses after Ines's yes", s.send("refuse", "Omar"), "refused")
check("Ines clicks twice", s.send("approve", "Ines", s.fees()), "refused")
check("it's still a yes", s.step(), "pay")

s = Server(818, THREE)
check("Omar refuses", s.send("refuse", "Omar"), "written")
check("Ines approves after Omar's no", s.send("approve", "Ines", s.fees()), "refused")
check("it's still a no", s.step(), "close")

s = Server(819, THREE)
s.send("time_up")
check("three days of silence", s.step(), "close")
check("a yes on day four", s.send("approve", "Ines", s.fees()), "refused")

s = Server(820, THREE)
s.send("approve", "Ines", s.fees())
s.send("time_up")
check("the timer goes off after a yes", s.step(), "pay")

s = Server(821, THREE)
s.ask("Omar")
check("a look at the page gives the case no reader", s.ask("Omar"), {"fees": THREE, "reader": None})
s.send("open", "Ines")
s.send("open", "Omar")
s.deploy()
check("Ines opened it first, and there was a deploy", s.ask("Omar"), {"fees": THREE, "reader": "Ines"})
