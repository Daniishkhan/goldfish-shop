"""The sums in chapter 58. tools/sums.py runs this, with its own helpers and imports already there."""

week, awake = 7 * 24 * 60, 400 * 8 / 60  # minutes. 400 steps of 8 seconds
tickets, day = 800, 8 * 60  # a working day, in minutes
work, tests, people, room = 40, 10, 300, 200  # minutes for each ticket, and sandboxes


def at_once(jobs, minutes, period):
    return jobs * minutes / period


def monday(tickets, room, keep):
    """Minutes until the last change is out, and how many are out after eight hours. The chapter's own program."""
    queue, ready, done, writing, testing = tickets, 0, 0, [], []
    for now in range(481):
        ready, done = ready + writing.count(now), done + testing.count(now)
        writing, testing = [t for t in writing if t > now], [t for t in testing if t > now]
        if done == tickets:
            return now, done
        while (used := len(writing) + len(testing) + keep * (ready + len(testing))) < room:
            if ready:
                ready -= 1
                testing.append(now + 10)
            elif queue:
                queue -= 1
                writing.append(now + 30 + queue % 21)
            else:
                break
    return None, done


held, let_go = at_once(tickets, work + tests + people, day), at_once(tickets, work + tests, day)
model = (6_480_000 * 0.2 + 720_000 * 2.5 + 60_000 * 10) / 1e6  # 7.2 million tokens in, nine in ten from the cache
box, review = 50 / 60 * 0.20, 15.0  # a sandbox at 20 cents an hour, a quarter of an hour of a developer at $60
assert monday(200, 200, True) == (None, 0) and monday(400, 200, True) == (None, 0) and monday(600, 600, True) == (None, 0)
SUMS[58] = f"800 tickets a day need {let_go:.0f} sandboxes at once if a job gives its sandbox back while it waits for people, and {held:.0f} if it holds on. In a room for {room}, {room - 1} tickets that hold one sandbox and ask for a second are done in {monday(199, 200, True)[0]} minutes. {room} of them never finish."
ALSO[58] = [
    f"works for {awake:.0f} minutes",
    f"{1 - awake / week:.1%} of the week",
    f"{at_once(300, awake, week):.1f} programs",
    f"That's {held:.0f} sandboxes",
    f"{let_go:.0f}, and {1.5 * let_go:.0f} in the busiest hour",
    f"the busiest hour needs {1.5 * at_once(tickets, work + 2 * tests, day):.0f}",
    f"about {tickets * 7.2 / day:.0f} million a minute",
    f"With 800 it's {at_once(tickets, people / 2, day):.0f}",
    f"about {at_once(30, people / 2, day):.0f} sandboxes, and it goes unnoticed",
    f"are about ${400 * (30_000 * 2 + 400 * 10) / 1e6:.0f} without a cache",
    f"about {room * day / (work + tests + people):.0f} tickets a day",
    f"${model:.2f} for each ticket",
    f"${rounded(tickets * model, 3)}",
    f"finish after {monday(199, 200, True)[0]} minutes",
    f"the last one is out after {monday(400, 200, False)[0]} minutes",
    f"{(1 / 6) * 100:.0f} cents",
    f"about ${tickets * 5 * 0.2:,.0f} a day",
    f"about {tickets * 6 // 10 * 5 // 8} other changes",
    f"{tickets * 15 // 60} hours a day",
    f"${(model + box + review) / 0.6:.0f} for each change that was merged",
    f"{review / (model + box + review):.0%} of it",
    f"{int(day / 10)} changes a day",
    f"{tickets * 6 // 10 // 20} rounds, or {tickets * 6 // 10 // 20 * 10} minutes",
    f"{60_000 * 2.5 / 1e6 * 100:.0f} cents instead of {60_000 * 0.2 / 1e6 * 100:.1f}",
]
