"""The sums in chapter 1. tools/sums.py runs this, with its own helpers and imports already there."""


def finished_right(steps: int, right: float = 0.99, caught: float = 0.0) -> float:
    """A job is right if every step is: at once, or caught by a check and right the second time."""
    return (right + (1 - right) * caught * right) ** steps


now, day = finished_right(30), 40
SUMS[1] = f"An agent that gets 99% of its steps right finishes {pct(now)} of its 30-step jobs. At {day} jobs a day, that's {day * (1 - now):.0f} failed jobs, every day."
low, high = likely(37, 50)
enough = 0.95 ** (1 / 30)  # what the model alone would need, for 95% of the jobs
ALSO[1] = [
    f"it's {pct(now)}. At {day} jobs a day, that's {day * (1 - now):.0f} customers",
    f"1,000 steps are only about {1000 / 30:.0f} jobs",
    f"spoil about {['', '', '', '', '', '', '', '', 'eight', 'nine'][round(1000 / 30 * (1 - now))]} of them",
    f"it's still {day * (1 - finished_right(30, right=0.995)):.1f} wrong a day",
    f"you'd need {pct(enough, 2)} of the steps right",
    f"about {['', '', '', '', '', 'five', 'six', 'seven'][round(0.01 / (1 - enough))]} times fewer mistakes",
    f"from {pct(now)} to about {pct(finished_right(30, right=0.995))}",
    f"If ten are left, that's about {pct(finished_right(10))}",
    f"get only {pct(1 - 0.3 / 10)} of them right, and 0.97 to the power of 10 is {pct(0.97**10)}",  # 0.3 mistakes a job, all in ten steps
    f"we're at about {pct(finished_right(10, caught=0.9))} on paper",
    f"somewhere between {pct(low)} and {pct(high)}",
    f"you'd want about {rounded(per_arm(0.74, 0.90), 1)} complaints before the change",
    f"0.98 to the power of 20 is {pct(0.98**20)}",
]
