"""The sums in chapter 13. tools/sums.py runs this, with its own helpers and imports already there."""

step = (24_000 * 2 + 200 * 10) / 1e6  # dollars, at $2 and $10 a million tokens
night, hopeless = 12 * 3600 // 4, 20  # a step every 4 seconds for 12 hours; jobs a night that can't be solved
limit, tries, loops = 2, 3, 5  # dollars for a run, tries from the queue, and the agent with its four helpers
worst, good = limit * tries * loops, 380 * 12 * step  # a good job takes 12 steps on average
SUMS[13] = f"An agent may spend ${limit} a run. The queue gives a job three tries, and each run may start four helpers with ${limit} of their own, so a job that can't be solved can cost ${worst}. If that's {hopeless} of the 400 jobs in a night, it's ${hopeless * worst} and {pct(hopeless * worst / (hopeless * worst + good))} of the bill."
steps = {5: 57, 8: 98, 11: 97, 14: 51, 18: 42, 24: 25, 33: 8, 45: 2}  # how many good jobs took how many steps, as in exercise 1
assert sum(steps.values()) == 380 and sum(n * k for n, k in steps.items()) == 380 * 12
asked, finished = 400, 353 + 19
right = 353 * 0.88
low, high = likely(88, 100)
one_call = (30_000 * 2 + 500 * 10) / 1e6
to_people = asked - 353
ALSO[13] = [
    f"{night:,} steps and ${night * step:.0f} later",
    f"or {12 * step * 100:.0f} cents",
    f"cuts off a {['', '', 'half', 'third', 'quarter'][round(380 / sum(k for n, k in steps.items() if n > 12))]} of the good ones",
    f"They cost ${hopeless * worst}. The 380 good ones cost ${good:.0f} together. So **5% of the jobs are {pct(hopeless * worst / (hopeless * worst + good))} of the bill**",
    f"the $30 job is down to ${limit * loops}",
    f"at most ${hopeless * limit} a night together",
    f"finished {pct(finished / asked)} of last night's jobs",
    f"explained about {right:.0f} of the 400, or **{pct(right / asked)}**",
    f"somewhere between {pct(low)} and {pct(high)}",
    f"That's {to_people} jobs, and at ten minutes each it's nearly {math.ceil(to_people * 10 / 60)} hours",
    f"{one_call * 100:.1f} cents, or ${one_call * 400:.0f} for all 400",
    f"called the model 5,004 times before it gave up. At 5 cents each that's ${5004 * step:.0f}",
    f"40 loses {sum(k for n, k in steps.items() if n > 40) and 'two'} in 380",
]
