"""The sums in chapter 36. tools/sums.py runs this, with its own helpers and imports already there."""

trips, works = 1_000, 0.98  # a day, and how often one booking is fine
fails = 1 - works**5
undone = trips * 30 * fails  # in a month of 30 days
late = round(undone / 10)  # one failure in ten is a slow booking that goes through after our cancel: an assumption
SUMS[36] = f"Five bookings, each fine 98% of the time: {pct(fails, 1)} of trips need something undone. At 1,000 trips a day that's {trips * fails:.0f} a day, and {undone:,.0f} a month. If one in ten of them failed because a booking was slow, and it goes through after the cancel, that's {late} bookings a month for trips that don't exist: ${late * 200:,} at $200 each."
# When booking k fails, there are k cancels: the k - 1 before it, and the one that failed
cancels = trips * sum(k * works ** (k - 1) * (1 - works) for k in range(1, 6))
ALSO[36] = [
    f"all {undone:,.0f} failed trips were undone",
    f"{late} bookings",
    f"about {rounded(cancels)} cancels a day",
    f"about {cancels / 50:.0f} a day",  # one in 50 never works by itself
    f"{trips * fails:.0f} failed trips a day leave {4 * round(trips * fails)} bookings to take back",  # if it's always the last of five
    f"{trips * fails / 10:.0f} a day",  # the slow ones
]
