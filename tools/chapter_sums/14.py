"""The sums in chapter 14. tools/sums.py runs this, with its own helpers and imports already there."""


def ticks(tries: int, miss: float = 0.2) -> tuple[list[tuple[int, int]], int, int]:
    """What each round adds, right and wrong, then the jobs that are still red, and the number of attempts."""
    can, cannot, rounds, attempts = 750, 250, [], 0
    for _ in range(tries):
        attempts += can + cannot
        good = round(can * 0.9)
        slip, hopeless = round((can - good) * miss), round(cannot * miss)
        can, cannot = can - good - slip, cannot - hopeless
        rounds.append((good, slip + hopeless))
    return rounds, can + cannot, attempts


rounds, red, attempts = ticks(3)
good, bad = (sum(r[i] for r in rounds) for i in (0, 1))
ten, past_exam = ticks(10)[0], round(bad / 4 + 0.01)  # the exam catches three in four of what got past the tests
SUMS[14] = f"Of 1,000 jobs, the model can do 750 and gets each of those right 90% of the time. The check misses one wrong job in five. After three tries {good + bad} have a green tick, and {bad} of them are wrong. The third try adds {rounds[2][0]} right ones and {rounds[2][1]} wrong ones."
late = sum(map(sum, rounds[1:]))
ALSO[14] = [
    f"{good} right and {bad} wrong, and all {good + bad} have the same tick",
    f"Of the {sum(rounds[2])} jobs that turned green on the third try, {rounds[2][1]} are wrong",
    f"added {rounds[1][0] + rounds[2][0]} right jobs to the first {rounds[0][0]}. They also added {rounds[1][1] + rounds[2][1]} wrong ones",
    f"climbs from {pct((good + bad) / 1000)} to {pct(sum(map(sum, ten)) / 1000)}. One more job is right, and {sum(w for _, w in ten)} are wrong",
    f"That's {late} jobs. At a quarter of an hour each it's {late * 15 / 60:.0f} hours of reading, and it finds {rounds[1][1] + rounds[2][1]} of the {bad}",
    f"But {rounds[0][1]} wrong ones are left",
    f"about {past_exam} of the {bad} get through, and the other {bad - past_exam} go to a person",
    f"about ${attempts * (60_000 * 2 + 4_000 * 10) / 1e6:.0f} for the whole weekend ({attempts:,} tries",
    f"they'd have found about {['', '', '', '', '', '', '', 'seven', 'eight', 'nine'][round(50 * bad / (good + bad))]}",
    f"{sum(rounds[0])} passed the first time, {sum(rounds[1])} the second and {sum(rounds[2])} the third. {red} are with a person",
    f"turns red {pct(1 - 0.99**20)} of the time",
    f"{attempts:,} tries are {attempts * 20 / 60:.0f} hours of testing",
    f"we read 50 of them, and {50 - round(50 * bad / (good + bad))} were right",
]
