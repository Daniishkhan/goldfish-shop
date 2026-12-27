"""The sums in chapter 38. tools/sums.py runs this, with its own helpers and imports already there."""


def history_run(steps, in_one=1, kb=20, most=None):
    """Each activity is given the whole conversation, in KB, and gives back what its steps found.

    Gives (the size in KB, the step at which it went past 50 MB, or None). `most` is where the conversation gets summarised.
    """
    size, talk = 0, kb
    for start in range(0, steps, in_one):
        done = min(in_one, steps - start)
        size += talk + kb * done
        talk += kb * done
        if most:
            talk = min(talk, most)
        if size > 50 * 1024:
            return size, start + done
    return size, None


big, stopped = history_run(120)
SUMS[38] = f"An agent's conversation grows by 20 KB a step, and each step is an activity that's given all of it. After 40 steps the event history is {history_run(40)[0] / 1024:.0f} MB. At step {stopped} it passes 50 MB, where Temporal stops the job, with only about {round(stopped * 8, -1)} of the 51,200 events that it allows."


def step_cost(n):  # 5,000 tokens a step, and what was there before comes from the cache; the model writes 300
    return ((n - 1) * 5_000 * 0.1 + 5_000 * 1.25) * 2e-6 + 300 * 10e-6


claim = sum(map(step_cost, range(1, 41)))
halfway = sum(sum(map(step_cost, range(1, n + 1))) for n in range(40)) / 40  # a worker can stop after any number of steps
at_once = 500 / 10 * 20 / 60  # 500 claims in a ten-hour day, 20 minutes each
wrong_a_day = 500 * 0.02 / 2
tries, now, wait = 0, 0, 1
while now < 600:
    tries, now, wait = tries + 1, now + wait, min(wait * 2, 100)
ALSO[38] = [
    f"about {at_once:.0f} claims are being worked on",
    f"${claim:.2f} a claim",
    f"about ${halfway * at_once:.0f} and a delay of up to 20 minutes",
    f"passes 10 MB at step {next(n for n in range(1, 99) if history_run(n)[0] > 10 * 1024)}",
    f"from step {stopped} to step {history_run(200, most=600)[1]}",
    f"about {120 * 8} events",
    f"{100 - 60} steps are paid for twice",
    f"{wrong_a_day * 22:.0f} payments a month",
    f"{500 * 22:,} payments a month",
    f"{tries} tries in ten minutes",
    f"{tries * 9} calls",
    f"{500 * 3 / 60:.0f} hours of reading a day",
]
