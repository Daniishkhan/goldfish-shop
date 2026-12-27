"""The sums in chapter 7. tools/sums.py runs this, with its own helpers and imports already there."""

tokens, speed, first = 800, 50, 0.6  # an ordinary summary, tokens a second, seconds until the first token
whole = first + tokens / speed
SUMS[7] = f"An 800-token answer, with the first token after {first} seconds and {speed} tokens a second from then on. Streaming cuts the wait from {whole:.1f} seconds to {first}. The stop reason still arrives at the end, so for {pct(1 - first / whole)} of the time the reader is looking at words that nothing has checked."
summaries, long_ones, cut = 5_000, 250, 200  # a day. The long contracts are 65 pages, at 600 tokens a page
again, more = cut * (40_000 * 2 + 1_000 * 10) / 1e6, cut * 400 * 10 / 1e6  # at $2 and $10 a million tokens
broken, refused, flagged = summaries // 100, 10, summaries // 100
ALSO[7] = [
    f"{cut // 25} of the {cut} look finished",  # a sentence is about 25 tokens
    f"about ${again:.0f} a day",
    f"another {more * 100:.0f} cents a day",
    f"costs {4_000 * 10 / 1e4:.0f} cents at most",
    f"nearly {whole / first:.0f} times shorter",
    f"that's {broken} a day",
    f"{flagged} summaries a day, and at three minutes each that's {flagged * 3 / 60:.1f} hours",
    f"| `end_turn` | {summaries - cut - broken - refused:,} |",
    f"{pct((summaries - cut - broken - refused) / summaries, 1)} of them finished",
    f"{cut} of the {long_ones} long contracts, or {pct(cut / long_ones)}",
    f"{1_400 / speed + first:.1f} seconds",
]
