# Exercise 5.1: The alarm that rings when errors vanish (about 5 minutes)
#
# People have marked a sample of a distributor's emails, and about 4% of them don't name a
# delivery date. So on a healthy day about 4% of the model's answers should say `null` for
# it. On two of these days a new version of the prompt told the model to "always fill in
# every field".
#
# The alarm rings when the share of `null` falls below `ALARM_BELOW`. It's set to 0, so it
# never rings. Set it so that it rings on both bad days and stays quiet on all the others.

ALARM_BELOW = 2.6  # percent  <- change this number

null_share = {  # percent of the orders with no delivery date
    "Mon 1": 4.1, "Tue 2": 3.8, "Wed 3": 4.4, "Thu 4": 3.6,
    "Fri 5": 3.1, "Mon 8": 0.9, "Tue 9": 2.2, "Wed 10": 3.9,
}


def rings(share: float) -> bool:
    return share < ALARM_BELOW


for name, share in null_share.items():
    print(f"{name}: {share}%", "ALARM" if rings(share) else "")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


rang = [name for name, share in null_share.items() if rings(share)]
check("the days on which it rang", rang, ["Mon 8", "Tue 9"])
