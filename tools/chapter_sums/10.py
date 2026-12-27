"""The sums in chapter 10. tools/sums.py runs this, with its own helpers and imports already there."""


def visits(takes: int, limit: int, tries: int, same_key: bool, gap: int = 0) -> tuple[int, bool]:
    """How many surveyors come, and does the agent find out? The model asks again until it hears of a booking."""
    booked = 0
    for i in range(tries):
        now = i * (limit + gap)
        if not (same_key and booked):
            booked, ready = booked + 1, now + takes
        if ready - now <= limit:
            return booked, True
    return booked, False


roofs, price = 200, 150
each, _ = visits(takes=40, limit=30, tries=3, same_key=False)
extra = roofs * (each - 1)
SUMS[10] = f"A booking takes 40 seconds, the tool gives up after 30 and says that it failed, and the model asks {each} times. For {roofs} roofs that's {roofs * each} visits, and {extra} of them were for nothing. At ${price} a visit, that's ${extra * price:,}."
assert visits(40, 30, 3, True) == (1, True) and visits(40, 120, 3, False) == (1, True)
calls, errors = 2_000 * 6, roofs * each
ALSO[10] = [
    f"{roofs} roofs with three visits each are {roofs * each} visits, and {extra} of them were for nothing. At ${price} a visit, that's ${extra * price:,}",
    f"from start to finish {pct(0.97**20)} of the time",
    f"{pct(1 - errors / calls)} of the tool calls succeeded: {calls:,} calls, and {errors} errors",
    f"if 1% of 2,000 letters disagree, that's {2_000 // 100} letters, and at three minutes each it's {['', 'an hour'][2_000 // 100 * 3 // 60]}'s work",
    f"each call is about {['', 'a cent'][round((4_000 * 2 + 200 * 10) / 1e4)]}, at our example prices of $2 and $10 a million",
    f"take {4 + 2 + 3} in a row, and {max(4, 2, 3)} side by side",
]
