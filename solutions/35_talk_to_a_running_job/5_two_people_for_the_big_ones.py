# Exercise 35.5: Two people for the big ones (about 30 minutes)
#
# Refunds of more than $1,000 need a yes from two different people. Build the class, for
# the same kind of server as before: it calls `check_yes` or `check_no` first, and a
# message is only written if they don't raise `Refused`.
#
# A proposal is a dict, like `{"amount": 1860, "to": "account 77"}`.
#
# - `Approval(proposal)` starts with that proposal and no answers.
# - `change(proposal)` replaces it. A yes to the old one doesn't count for the new one,
#   so if anything in it is different, start collecting again. If it's the same, keep the
#   answers. Once the case is decided, a change is ignored.
# - `yes(who, shown)` counts one yes. `check_yes` refuses it if the case is decided, if
#   `shown` isn't the present proposal, or if this person has said yes to it already.
# - `no(who)` ends the case, and one is enough. `check_no` refuses it if the case is
#   decided.
# - `next_step()` returns `"wait"`, `"close"`, or `("pay", proposal)`.
#
# The case is decided once there's a no, or as many yeses as it needs: one up to and
# including $1,000, and two above that.


class Refused(Exception):
    pass


class Approval:
    def __init__(self, proposal):
        self.proposal = proposal
        self.people = []
        self.refused = False

    def next_step(self):
        if self.refused:
            return "close"
        needed = 2 if self.proposal["amount"] > 1000 else 1
        if len(self.people) >= needed:
            return ("pay", self.proposal)
        return "wait"

    def change(self, proposal):
        if self.next_step() != "wait":
            return
        if proposal != self.proposal:
            self.proposal = proposal
            self.people = []

    def check_yes(self, who, shown):
        self.check_no(who)
        if shown != self.proposal:
            raise Refused("it has changed since you read it")
        if who in self.people:
            raise Refused("you've said yes already")

    def yes(self, who, shown):
        self.people.append(who)

    def check_no(self, who):
        if self.next_step() != "wait":
            raise Refused("this case is decided")

    def no(self, who):
        self.refused = True


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json


class Server:
    def __init__(self, proposal):
        self.start, self.history = json.dumps(proposal), []
        self.deploy()

    def deploy(self):
        self.job = Approval(json.loads(self.start))
        for row in self.history:
            name, args = json.loads(row)
            self.attempt(name, args)

    def attempt(self, name, args):
        try:
            return getattr(self.job, name)(*args)
        except Exception as error:
            return f"error: {type(error).__name__}: {error}"

    def send(self, name, *args):
        row = json.dumps([name, args])
        if name in ("yes", "no"):
            said = "error: there's no check_" + name
            try:
                getattr(self.job, "check_" + name)(*json.loads(row)[1])
            except Refused:
                return "refused"
            except Exception as error:
                return f"{said} that works: {type(error).__name__}"
        self.history.append(row)
        said = self.attempt(name, json.loads(row)[1])
        return said if isinstance(said, str) and said.startswith("error") else "written"

    def step(self):
        before = self.attempt("next_step", [])
        self.deploy()  # it has to be the same after a replay
        after = self.attempt("next_step", [])
        return after if before == after else f"{before} before a deploy, and {after} after it"


def money(amount, to="account 77"):
    return {"amount": amount, "to": to}


s = Server(money(180))
check("a small one waits", s.step(), "wait")
check("Ines says yes", s.send("yes", "Ines", money(180)), "written")
check("and one is enough", s.step(), ("pay", money(180)))
check("Omar says yes to a case that's decided", s.send("yes", "Omar", money(180)), "refused")
check("or no", s.send("no", "Omar"), "refused")
s.send("change", money(5000))
check("a change that comes too late", s.step(), ("pay", money(180)))

s = Server(money(1000))
s.send("yes", "Ines", money(1000))
check("exactly $1,000 needs one", s.step(), ("pay", money(1000)))
s = Server(money(1001))
s.send("yes", "Ines", money(1001))
check("$1,001 needs two", s.step(), "wait")

s = Server(money(1860))
s.send("yes", "Ines", money(1860))
check("Ines says yes twice", s.send("yes", "Ines", money(1860)), "refused")
check("which is still one person", s.step(), "wait")
check("Omar says yes", s.send("yes", "Omar", money(1860)), "written")
check("and now it's two", s.step(), ("pay", money(1860)))

s = Server(money(1860))
s.send("yes", "Ines", money(1860))
s.send("change", money(1860, "account 99"))
check("another account, and Omar's page is old", s.send("yes", "Omar", money(1860)), "refused")
check("Omar reads it again and says yes", s.send("yes", "Omar", money(1860, "account 99")), "written")
check("but Ines's yes was to the old account", s.step(), "wait")
check("so Ines is asked again", s.send("yes", "Ines", money(1860, "account 99")), "written")
check("and the money goes to the new one", s.step(), ("pay", money(1860, "account 99")))

s = Server(money(1860))
s.send("yes", "Ines", money(1860))
s.send("change", money(1860))
s.send("yes", "Omar", money(1860))
check("a change that changes nothing keeps the first yes", s.step(), ("pay", money(1860)))

s = Server(money(1860))
s.send("yes", "Ines", money(1860))
s.send("change", money(900))
check("it gets smaller, and the old yes doesn't count for it", s.step(), "wait")
s.send("yes", "Omar", money(900))
check("one new yes is enough", s.step(), ("pay", money(900)))

s = Server(money(1860))
s.send("yes", "Ines", money(1860))
check("one no", s.send("no", "Omar"), "written")
check("ends it", s.step(), "close")
check("a yes after that", s.send("yes", "Omar", money(1860)), "refused")
s.send("change", money(180))
check("and a change doesn't open it again", s.step(), "close")
