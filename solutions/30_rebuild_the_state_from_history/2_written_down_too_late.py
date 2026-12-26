# Exercise 30.2: Written down too late
#
# The server dies just after the refund is sent. When the job is picked up, its history is
# empty, so nothing knows that a refund was under way. Record the decision first.


def refund(history: list[str], sent: list[str], dies: bool) -> None:
    history.append("scheduled: refund")
    sent.append("$40")
    if dies:
        return  # everything after this is lost
    history.append("completed: refund")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Payments(list):
    def append(self, amount):  # also notes what the history said
        super().append((amount, list(history)))


history, sent = [], Payments()
refund(history, sent, dies=True)
check("refunds sent", len(sent), 1)
check("the history, as the money went", sent[0][1], ["scheduled: refund"])
check("the history, after the crash", history, ["scheduled: refund"])
history = []
refund(history, sent, dies=False)
check("on a good day", history, ["scheduled: refund", "completed: refund"])
