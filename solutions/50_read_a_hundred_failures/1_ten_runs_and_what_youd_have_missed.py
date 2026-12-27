# Exercise 50.1: Ten runs, and what you'd have missed (about 5 minutes)
#
# These are the seven ways that a different agent fails, and how many of every 100
# failures each one is behind. Reading ten runs would find the big ones.
#
# Set `READ` so that each type that makes up at least 3 in 100 has a 95% chance of turning
# up. At five minutes a run, you have nine hours.

READ = 100  # <- change this number

in_100 = {
    "didn't ask which order": 41,
    "used last year's price": 27,
    "wrong currency": 15,
    "gave up too early": 9,
    "refunded it twice": 4,
    "wrong customer": 3,
    "answered in the wrong language": 1,
}

chance = {name: 1 - (1 - n / 100) ** READ
          for name, n in in_100.items()}
for name, seen in chance.items():
    print(f"{seen:4.0%}  {name}")
print(f"that's {READ * 5 / 60:.1f} hours of reading")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


missed = [name for name, n in in_100.items() if n >= 3 and chance[name] < 0.95]
check("types of 3 in 100 or more that you might well miss", missed, [])
check("it fits in nine hours", READ * 5 <= 9 * 60, True)
