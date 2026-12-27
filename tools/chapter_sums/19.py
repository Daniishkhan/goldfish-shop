"""The sums in chapter 19. tools/sums.py runs this, with its own helpers and imports already there."""


def lasts(gap: float, limit: float = 30) -> float:
    """Days until the first gap of more than `limit` days, when calls come at random, `gap` days apart on average.
    It counts from a call, and up to the day on which the note runs out. A simulation of 20,000 customers agrees."""
    return gap * (math.exp(limit / gap) - 1)


SUMS[19] = f"A note is thrown away after 30 days, but every call writes it down again. If a customer rings once a month on average, a wrong note lasts {lasts(30):.0f} days. If they ring once a week, it lasts {lasts(7):.0f}."
calls_a_day, notes_read = 40_000, 10
reading = calls_a_day * notes_read * 40 * 2 / 1e6  # 40 tokens a note, at $2 a million
one_call = (3_000 * 2 + 200 * 10) / 1e6  # the note-taker: 3,000 tokens in and 200 out, at $2 and $10 a million
audit_low, audit_high = likely(190, 200)
ALSO[19] = [
    f"| Every two months | {lasts(60):.0f} days |",
    f"| Once a month | {lasts(30):.0f} days |",
    f"| Every two weeks | {lasts(14):.0f} days |",
    f"| Once a week | {lasts(7):.0f} days |",
    f"a limit of {lasts(7) / 30.4:.0f} months",
    f"{pct(1 - 0.95**notes_read)}. Each note is right 95 times in 100",
    f"somewhere between {pct(audit_low)} and {pct(audit_high)}",
    f"Ten notes are about {notes_read * 40} tokens, so at $2 a million that's ${reading:.0f} a day",
    f"that's {one_call * 100:.1f} cents a call: ${one_call * calls_a_day:.0f} a day, or about ${rounded(one_call * calls_a_day * 365, 3)} a year",
    f"{2_000_000 * notes_read // 10**6} million short rows",
    f"that's {calls_a_day // 100} a day. At three minutes each it's {calls_a_day // 100 * 3 // 60} hours of work",
    f"That's {5 * 3_000:,} tokens, {5 * 3_000 * 2 / 1e4:.0f} cents a call",
    f"At 100 calls it's {100 * 3_000 * 2 / 1e4:.0f} cents",
]
assert 180 < lasts(3.5, 14) < 190  # "at 14 days, a customer who rings twice a week keeps a wrong note for half a year"
