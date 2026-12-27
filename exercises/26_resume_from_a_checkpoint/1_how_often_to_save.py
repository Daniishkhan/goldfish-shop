# Exercise 26.1: How often to save
#
# A 20-step job crashes once during step 15. Every step takes 1 unit of work, and saving a
# checkpoint costs nothing here, so `SAVE_EVERY` controls how many steps are lost on a
# crash. Right now `SAVE_EVERY = 20`, so a crash at step 15 restarts from step 1 and pays
# 34 total steps. Change `SAVE_EVERY` so the total steps paid is at most `22`.

SAVE_EVERY = 20  # <- change this number


def simulate(total_steps=20, crash_during=15, save_every=20):
    saved_step = 0
    paid = 0
    step = 0
    crashed = False
    while step < total_steps:
        step += 1
        paid += 1
        if step == crash_during and not crashed:
            crashed = True
            step = saved_step
            continue
        if step % save_every == 0:
            saved_step = step
    return paid


paid = simulate(save_every=SAVE_EVERY)
print(f"save every {SAVE_EVERY}: paid {paid} steps")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("positive interval", SAVE_EVERY >= 1, True)
check("paid at most 22 steps", paid <= 22, True)
