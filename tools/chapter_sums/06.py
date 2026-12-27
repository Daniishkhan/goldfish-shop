"""The sums in chapter 6. tools/sums.py runs this, with its own helpers and imports already there."""

at_once, seconds, fails, pause = 200, 10, 1 / 20, 1
finished = at_once / seconds  # calls a second
SUMS[6] = f"200 questions at a time, 10 seconds each: {finished:.0f} calls finish every second. One in 20 fails, and each failure blocks the event loop for one second. So the loop has to sleep for {finished * fails * pause:.0f} second in every second, and there's no time left for the other 19."
bundle, slots, price = 500, 20, (8_000 * 2 + 300 * 10) / 1e6  # contracts, calls at once, and $2 and $10 a million tokens
rounds = bundle // slots
ALSO[6] = [
    f"A loop needs {100 * 2} seconds",
    f"With ten at a time it's {100 // 10 * 2} seconds for the 100 contracts",
    f"If you're allowed 300 a minute and each takes 2 seconds, that's {300 * 2 // 60}. If each takes 20 seconds, it's {300 * 20 // 60}.",
    f"50 milliseconds of parsing, then 20 answers a second need {50 * 20:,} milliseconds",
    f"hold a slot for {10 * 3} minutes",
    f"go in {rounds} rounds, so the last one is done after {rounds * 10} seconds, and the average one after {sum(10 * (i + 1) for i in range(rounds)) // rounds}",
    f"One process needs {3_000 * 2 // 60} minutes. Eight of them, on eight processors, need about {math.ceil(3_000 * 2 / 60 / 8)}",
    f"On a machine with 2 processors that's {min(32, 2 + 4)}. Send it 200 blocking calls and {200 - 6} are waiting",
    f"it's {bundle * 10:,} seconds, or {bundle * 10 / 60:.0f} minutes. With 20 at once it's {rounds * 10} seconds. That's {slots // 10} calls a second, and {slots // 10 * 8_000 * 60:,} input tokens a minute",
    f"about ${bundle * price:.2f} for the bundle",
    f"500 contracts at 4 cents are ${500 * 4 // 100}",
    f"20 × 30 milliseconds is {20 * 30}, so the loop is busy for {pct(20 * 0.03)} of each second",
    f"600 × 15 ÷ 60 = {600 * 15 // 60}",
]
