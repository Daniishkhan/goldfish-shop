"""The sums in chapter 33. tools/sums.py runs this, with its own helpers and imports already there."""

import heapq
import random

a_report = (1_200_000 * 2 + 60_000 * 10) / 1e6  # dollars, at $2 and $10 a million tokens
workers, healthy, promise, one_try = 60, 30, 120, 45  # minutes
can_do = workers * 60 // healthy  # an hour
gap = 25 / 60  # minutes between two requests, which is 144 an hour
left = workers * gap  # what the next request still has when a worker is stopped
an_hour = round(60 / gap) * a_report * left / healthy
SUMS[33] = f"{workers} agents need {healthy} minutes for a report, so they can write {can_do} an hour, and each is promised within {promise} minutes. Ask for {60 / gap:.0f} an hour, and by the evening every report is begun with {left:.0f} minutes left. Not one is finished, and that costs ${an_hour:.0f} an hour."


def rush(gap: float, hours: float, room: float = 0, takes=lambda: healthy) -> list[tuple[float, float, str]]:
    """When each was asked for, when it was over, and how it ended. A worker needs `room` minutes to begin."""
    free, over, n = [0.0] * workers, [], 0
    while (asked := n * gap) < hours * 60:
        n += 1
        start, needs = max(asked, heapq.heappop(free)), takes()
        if start > asked + promise - room + 1e-9:
            end, how = start, "refused"
        else:
            end = min(start + needs, asked + promise)
            how = "finished" if end - start >= needs - 1e-6 else "stopped"
        heapq.heappush(free, end)
        over.append((asked, end, how))
    return over


def an_hour_later_on(room: float) -> float:
    """Finished reports an hour on the third day of a rush, when a report takes 20 to 40 minutes. The middle of five runs."""
    runs = []
    for seed in range(5):
        dice = random.Random(seed)
        done = rush(gap, 72, room, takes=lambda: dice.uniform(20, 40))
        runs.append(sum(how == "finished" and 48 * 60 < end <= 72 * 60 for _, end, how in done) / 24)
    return sorted(runs)[2]


bad, good = rush(gap, 14), rush(gap, 14, one_try)
due = sum(asked < 12 * 60 for asked, *_ in bad)  # asked for between 8:00 and 20:00
came, came_with_a_limit = (sum(asked < 12 * 60 and how == "finished" for asked, _, how in day) for day in (bad, good))
last = max(x[1] for x in bad if x[2] == "finished"), max(x[0] for x in bad if x[2] == "finished")
wait = [end - asked for asked, end, how in bad if how == "finished" and asked < 12 * 60]
no = [end - asked for asked, end, how in good if how == "refused"]
assert 75 <= min(no) and max(no) <= 80.1, (min(no), max(no))
assert 9.8 * 60 < last[0] < 10 * 60, last  # "just before six", from eight in the morning
assert 7.8 * 60 < last[1] < 8.1 * 60, last  # "after about four o'clock"
assert min(asked for asked, end, how in bad if how == "finished" and end - healthy - asked > 60) < 6 * 60  # a wait of an hour, by the early afternoon
assert abs(an_hour_later_on(0) - 43) < 1.5 and abs(an_hour_later_on(healthy) - 71) < 1.5 and an_hour_later_on(40) > 119
ALSO[33] = [
    f"From when the officer asked, the average was {sum(wait) / len(wait):.0f}.",
    f"that's ${a_report:.0f}, or {a_report / healthy * 100:.0f} cents a step",
    f"after ${a_report * left / healthy:.2f} of its $3",
    f"**${an_hour:.0f} an hour, and not one report.**",
    f"144 an hour at 30 minutes each needs {144 * healthy // 60}",
    f"with {can_do * (promise - one_try) // 60} requests waiting, the next one has to wait for {promise - one_try} minutes",
    f"{promise} − {one_try} = {promise - one_try}",
    f"about {round(an_hour_later_on(0))} an hour still got through",
    f"about {round(an_hour_later_on(healthy))} finished reports an hour",
    f"{due:,} requests had come in by eight in the evening",
    f"{came:,} of them got a report, which is {pct(came / due)}",
    f"it's {came_with_a_limit:,}, or {pct(came_with_a_limit / due)}",
    f"That's {1000 * 5 // 100} reports. At ten minutes each it's {1000 * 0.05 * 10 / 60:.0f} hours",
    f"about {72 * 1.2 / healthy:.1f} million a minute",
]
