# Exercise 34.2: Twice when the clocks change
#
# This scheduler stores due times as local `"HH:MM"` strings. When Daylight Saving Time
# sets local clocks back at 02:00, `"01:30"` happens twice—at UTC `05:30` and again at UTC
# `06:30`—sending the reminder twice. Fix the marked line so it compares monotonic UTC
# epoch seconds (`due_utc`) and removes/marks fired timers.


def run_ticks(timers_utc, clock_ticks):
    fired = []
    for tick_utc, local_hhmm in clock_ticks:
        for t in list(timers_utc):
            if not t["fired"] and t["due_utc"] <= tick_utc:  # <- fixed: UTC + once
                fired.append((t["id"], tick_utc))
                t["fired"] = True
    return fired


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


# Clocks fall back: 01:30 local occurs at UTC 100 and again at UTC 3700
timers = [{"id": "rem-1", "due_utc": 100, "local_hhmm": "01:30", "fired": False}]
ticks = [(50, "00:40"), (100, "01:30"), (3700, "01:30")]

sent = run_ticks(timers, ticks)
print("reminders sent:", sent)
check("fires exactly once", len(sent), 1)
check("fires at UTC 100", sent[0], ("rem-1", 100))
