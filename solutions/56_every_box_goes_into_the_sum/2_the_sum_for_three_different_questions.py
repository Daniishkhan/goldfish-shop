# Exercise 56.2: The sum, for three different questions (about 15 minutes)
#
# Two small functions that you can use in any design round. Write them, and look at what
# they say about three systems.
#
# - `at_once(jobs, hours, steps, seconds)`: `jobs` arrive evenly over `hours` hours, and
#   each has `steps` steps of `seconds` seconds, one after the other. How many are being
#   worked on at any moment? Don't round it.
# - `last_wait(arrive, can_do)`: for one hour, `arrive` jobs come in every minute, and
#   the system gets through `can_do` a minute. How many minutes does the job that arrives
#   at the end of that hour wait before its turn? If the system keeps up, that's 0.


def at_once(jobs, hours, steps, seconds):
    a_second = jobs / (hours * 3600)
    return a_second * steps * seconds


def last_wait(arrive, can_do):
    left_over = max(0, arrive - can_do) * 60
    return left_over / can_do


print("an agent that fixes code, day and night:",
      round(at_once(10_000, 24, steps=40, seconds=6)))
print("the same agent, half of it from 9 to 11:",
      round(at_once(5_000, 2, steps=40, seconds=6)))
print("a chat, 1,200 questions in an hour:",
      round(at_once(1_200, 1, steps=2, seconds=3)))
print("the last one in waits, in minutes:",
      round(last_wait(arrive=50, can_do=25)))


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def near(x):
    return round(float(x), 3)


check("10,000 jobs in 24 hours, 40 steps of 6 seconds", near(at_once(10_000, 24, 40, 6)), 27.778)
check("5,000 of them in two hours", near(at_once(5_000, 2, 40, 6)), 166.667)
check("1,200 in one hour, 2 steps of 3 seconds", near(at_once(1_200, 1, 2, 3)), 2.0)
check("90 in half an hour, one step of 10 seconds", near(at_once(90, 0.5, 1, 10)), 0.5)
check("50 a minute arrive and 25 get done", near(last_wait(50, 25)), 60.0)
check("50 arrive and 40 get done", near(last_wait(50, 40)), 15.0)
check("9 arrive and 4 get done", near(last_wait(9, 4)), 75.0)
check("30 arrive and 30 get done", near(last_wait(30, 30)), 0.0)
check("it can do more than it has to", near(last_wait(10, 75)), 0.0)
