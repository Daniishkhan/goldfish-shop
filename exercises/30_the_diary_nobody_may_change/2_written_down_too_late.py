# Exercise 30.2: Written down too late
#
# The power goes just after the ticket is bought. When it comes back, the diary is empty,
# so nobody knows that anything was going on. Write the decision down first.


def buy(diary: list[str], tickets: list[str], power_fails: bool) -> None:
    tickets.append("ferry")
    if power_fails:
        return  # everything after this is lost
    diary.append("decided: buy ticket")
    diary.append("done: buy ticket")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


diary, tickets = [], []
buy(diary, tickets, power_fails=True)
check("tickets bought", len(tickets), 1)
check("what the diary says", diary, ["decided: buy ticket"])
diary = []
buy(diary, tickets, power_fails=False)
check("on a good day", diary, ["decided: buy ticket", "done: buy ticket"])
