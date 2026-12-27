"""The sums in chapter 59. tools/sums.py runs this, with its own helpers and imports already there."""

clients, spread, a_problem = 1000, 10, 6  # six minutes to find a problem, talk about it and mend it
lost, other = 40 - (2 + 19 + 8 + 6), 40 - (5 + 8 + 3)
SUMS[59] = f"1,000 clients are rate-limited in the same second, and all wait exactly 10 seconds: 1,000 come back at once. Spread at random over those 10: {clients // spread} a second."
ALSO[59] = [
    f"The first round had {['none', 'one', 'two', 'three', 'four', 'five'][lost]} minutes left, so it got through {['none', 'one'][lost // a_problem]} of the five problems",
    f"5 minutes of questions, 8 of typing and 3 of running it leave {other}. That's {['none', 'one', 'two', 'three', 'four'][other // a_problem]} problems",
    f"it's about minute {40 - other}",
    "then 600 lines are an hour of your two",  # 60 lines in six minutes
    f"The average is then {clients // spread} a second",
]
