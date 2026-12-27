"""The sums in chapter 32. tools/sums.py runs this, with its own helpers and imports already there."""

customers, each, closed, remembers = 1_500, 240, 63, 24  # the books are closed for 63 hours, from Friday 6 pm to Monday 9 am
times = 1 + (closed - 1) // remembers  # at the start, after 24 hours, and after 48
owed, went_out = customers * each, customers * each * times
SUMS[32] = f"The books are closed for {closed} hours, the payment API remembers a key for {remembers}, and the engine never stops trying. So each of {customers:,} customers is paid {times} times. At ${each} each, that's ${went_out:,} where ${owed:,} was owed."
now, tries = 0, 1  # Temporal's default waits: 1 second, doubling, up to 100
while now < closed * 3600:
    now, tries = now + min(100, 2 ** (tries - 1)), tries + 1
a_call = (70_000 * 2 + 1_000 * 10) / 1e6  # at $2 and $10 a million tokens
to_a_person = customers * 4 // 100
ALSO[32] = [
    f"this loop pays {10_000 // 100} customers twice, every day. At ${each} each, that's ${10_000 // 100 * each:,} a day",
    f"so ${went_out - owed:,} is in the wrong hands",
    f"tried {tries:,} times that weekend, which makes {tries * customers / 1e6:.1f} million requests",
    f"that's {to_a_person}, and at three minutes each it's {['no', 'one', 'two', 'three'][to_a_person * 3 // 60]} hours of work",
    f"together they're {3 * 5 * 4} calls for one payment",
    f"which is up to {24 * 3600 // 100} times a day",
    f"each one costs {a_call * 100:.0f} cents before your code rejects the answer, that's about ${rounded(24 * 36 * a_call, 2)} a day",
    f"about {rounded(10_000 / 24 / 60 * 40)} payments are waiting by then",
    f"At 4% that's {10_000 * 4 // 100} claims a day, or {10_000 * 4 // 100 * 3 // 60} hours of work",
]
