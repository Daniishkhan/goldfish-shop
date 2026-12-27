# Exercise 52.2: The shadow that sends real emails (about 10 minutes)
#
# `ShadowTools` stands between a new version and the real tools, so that a shadow run can
# look things up and change nothing. Its author made a list of the tools that write. Since
# then, three more have been added to the assistant, and some customers have been getting
# the same email twice.
#
# Mend it so that the next new tool can't do any harm either. `READS` is the list of tools
# that only look. Everything else has to be kept from the real tools. Write it down in
# `wanted`, in order, as `(name, inputs)`, and answer `"done"`.

READS = {"find_customer", "read_meter", "find_tariff"}


class ShadowTools:
    def __init__(self, tools):
        self.tools = tools
        self.wanted = []  # what it would have done

    def call(self, name, **inputs):
        if name in READS:
            return self.tools.call(name, **inputs)
        self.wanted.append((name, inputs))
        return "done"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Tools:
    """The real ones. They remember what was asked of them."""

    def __init__(self):
        self.called = []

    def call(self, name, **inputs):
        self.called.append(name)
        return f"the real answer from {name}"


real = Tools()
shadow = ShadowTools(real)
check("a read gets the real answer", shadow.call("read_meter", customer=7), "the real answer from read_meter")
check("so does another", shadow.call("find_tariff", tariff="Fixed 24"), "the real answer from find_tariff")
check("reads aren't written down", shadow.wanted, [])
check("a credit is answered", shadow.call("add_credit", customer=7, amount=60), "done")
check("a tool that was added last week is answered", shadow.call("send_email", to="customer 7"), "done")
check("and one that nobody has thought of yet", shadow.call("book_engineer", customer=7, day="Monday"), "done")
check("the real tools only saw the reads", real.called, ["read_meter", "find_tariff"])
wanted = [("add_credit", {"customer": 7, "amount": 60}), ("send_email", {"to": "customer 7"}), ("book_engineer", {"customer": 7, "day": "Monday"})]
check("and the rest is written down, in order", shadow.wanted, wanted)
second = ShadowTools(real)
second.call("send_letter", customer=8)
check("each run has a list of its own", (len(second.wanted), len(shadow.wanted)), (1, 3))
