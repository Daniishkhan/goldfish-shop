"""The sums in chapter 43. tools/sums.py runs this, with its own helpers and imports already there.

2,000 customs declarations a day, 200 of them mixed. Three tries, and then a clerk, for 15 minutes at $30 an hour.
The old model costs 15 cents a run and gets 95% of its tries accepted. The new one costs 10, and gets 95% of the
simple ones and 10% of the mixed ones.
"""


def day_43(jobs, chance, tries=3):
    """Runs, and what's left for a clerk."""
    runs = 0
    for _ in range(tries):
        runs += jobs
        jobs -= jobs * chance
    return runs, jobs


clerk = 750
simple, mixed_old, mixed_new = day_43(1_800, 0.95), day_43(200, 0.95), day_43(200, 0.10)
old, new = (simple[0] + mixed_old[0]) * 15 / 100, (int(simple[0]) + mixed_new[0]) * 10 / 100
left = round(simple[1] + mixed_new[1])
all_old, all_new = old + (simple[1] + mixed_old[1]) * clerk / 100, new + left * clerk / 100
SUMS[43] = f"A new model costs 10 cents a run and not 15, and on one job in ten, nine tries in ten fail. Per job that worked, that's {new * 100 / (2_000 - left):.0f} cents against {old * 100 / 2_000:.0f}. Pay the clerks who finish the rest, at $7.50 each, and it's {all_new * 100 / 2_000:.0f} against {old * 100 / 2_000:.0f}. The cheap one costs {all_new / old:.0f} times as much."
SUMS[43] = SUMS[43].replace(" 4 times", " four times")
more = all_new - old
runs_a_month = 400_000 / 0.15
runs_a_day = runs_a_month / 30
low_43, _ = likely(100, 100)
ALSO[43] = [
    f"the bill for the model falls by {pct(1 - new / old)}",
    f"a finished declaration is only {pct(1 - (new / (2_000 - left)) / (old / 2_000))} cheaper",
    f"accepted {2_000 - left:,}. What happened to the other {left}?",
    f"got ${old - new:.0f} a day cheaper and the customs desk ${left * clerk / 100:,.0f} a day dearer",
    f"about ${rounded(more, 1)} a day more, or more than ${math.floor(more * 250 / 10_000) * 10_000:,} in a year of 250 working days",
    f"{left} quarters of an hour are {left // 4} and a half hours of work a day",
    f"{pct(1 - 0.95**20)} of jobs meet at least one slow step",
    f"That's ${(1_894 * 10 + 211 * 15) / 100:.0f} a day, {pct(1 - (1_894 * 10 + 211 * 15) / 100 / old)} less",
    f"{pct(1 - 0.99**100)} of requests are slow",
    f"fewer than about {math.ceil((1 - low_43) * 100)} in 100 *of those* are wrong",
    f"On a day with the new model, {104 + 20} declarations are accepted on the second or third try",
    f"about {runs_a_month / 1e6:.1f} million runs a month, or {rounded(runs_a_day)} a day",
    f"about a million rows a day, {runs_a_day * 12 / 86_400:.0f} a second",
    f"that's about {50_000 * 4 // 1000} KB, so {runs_a_day * 0.2 / 1000:.0f} GB a day",
    f"which is about {rounded(runs_a_day * 0.2 / 1000 * 30)} GB",
]
