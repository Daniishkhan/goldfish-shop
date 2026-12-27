"""The sums in chapter 56. tools/sums.py runs this, with its own helpers and imports already there."""

a_day, monday = 12_000, 12_000 / 4 / 60  # a quarter of the day's questions come in one hour
a_call, a_year = (10_000 * 2 + 300 * 10) / 1e6, a_day * 250  # at $2 and $10 a million tokens, and 250 working days
at_once = monday * 8 / 60  # queries in the warehouse, at 8 seconds each and one for each question
can_do = 10 * 60 / 8 / 3  # questions a minute, with room for ten queries and three for each question
left = (monday - can_do) * 60
SUMS[56] = f"{a_day:,} questions a day, and a quarter of them come between nine and ten on a Monday. At 8 seconds for each query, that's {at_once:.0f} at once in a warehouse with room for 10. Ask everything in three ways and it's {3 * at_once:.0f}, so the last to come waits for {left / can_do:.0f} minutes. The average for the day would have fitted exactly."
calls_all, calls_careful = 4 + 2 + 3 * 0.25 + 1, 4 + 2 + 3 * 0.25
split = a_year * a_call * (0.7 * 2 + 0.3 * calls_careful)
right = 0.7 * 0.98 + 0.3 * 0.8
low, high = likely(48, 60)  # 30% of 200 questions go the careful way
ALSO[56] = [
    f"{monday:.0f} questions a minute",
    f"{monday * 24 / 60:.0f} questions at once",
    f"${rounded(a_year * a_call * 4, 3)}",
    f"25 seconds, seven queries, ${rounded(a_year * a_call * 4.25, 3)}",
    f"{a_year * a_call * calls_all / 1000:.1f} of 400",
    f"{left:.0f} are waiting, for {left / can_do:.0f} minutes",
    f"${rounded(split, 3)} a year",
    f"The careful way gets {a_day * 0.3:,.0f} questions a day",
    f"for one in ten, that's {a_day * 0.03:.0f}. At 15 minutes each it's {a_day * 0.03 * 15 / 60:.0f} hours of work a day",  # eleven people, at eight hours
    f"Together that's {pct(right)}",
    f"{a_day * 0.3 * 0.2:.0f} wrong numbers a day",
    f"somewhere between {pct(low)} and {pct(high)}",
    f"{(split + 240_000) / (a_year * right) * 100:.0f} cents for every answer that's right",
    f"about ${1e6 * (1_000 * 2 + 200 * 10) / 1e6:,.0f} a day",  # a million calls to sum up
]
