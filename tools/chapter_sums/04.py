"""The sums in chapter 4. tools/sums.py runs this, with its own helpers and imports already there."""

note = 2 * 32 * 8 * 128 * 2  # bytes for one token: key and value, 32 layers, 8 heads, 128 numbers, 2 bytes
contract = 100_000 * note  # bytes, for 160 pages
model_bytes, card_room = 8_000_000_000 * 2, 80e9 - 16e9 - 8e9  # 8 GB is left free
fits = int(card_room / contract)


def readings(lawyers: int, questions: int = 10) -> int:
    """How many contracts one card reads, if the lawyers take turns and it keeps the last few that were used."""
    kept, read = [], 0
    for n in range(lawyers * questions):
        who = n % lawyers
        if who in kept:
            kept.remove(who)
        else:
            read += 1
            kept = kept[-(fits - 1):]
        kept.append(who)
    return read


def work(n: int) -> float:
    """Sums to read n tokens: 2 for each of the model's numbers, and 4 * 4,096 for each pair of tokens, in 32 layers."""
    return 2 * 8e9 * n + 32 * 4 * 4096 * n * (n + 1) / 2


few, many = readings(4), readings(7)
SUMS[4] = f"A model of 8 billion numbers takes {model_bytes / 1e9:.0f} GB, and its notes on one contract of 100,000 tokens take {contract / 1e9:.0f} GB. An 80 GB card has room for {fits} contracts like that. Four lawyers with ten questions each cost {few} readings. Seven who take turns cost {many}: three more people, and more than {int(many / few)} times the work."
sell = 128_000 * note  # for one of the 40 people, and it all has to be on one card
ALSO[4] = [
    f"{note:,} bytes",
    f"{contract / 1e9:.1f} GB",
    f"{1000 * 1001 // 2:,} scores",
    f"{100_000 * 100_001 // 2 / 1e9:.0f} billion",
    f"about {rounded(work(100_000) / work(1_000))} times the work",
    f"about {work(10_000) / work(1_000):.0f} times",
    f"about {work(100_000) / work(10_000):.0f} times",
    f"{100_000 * 300 / 1e6:.0f} million tokens",
    f"{100_000 // 10_000} seconds",
    f"{many * 10} seconds of reading",
    f"{few * 10} seconds",
    f"at most {rounded(3.35e12 / model_bytes)} tokens a second",
    f"at most {rounded(3.35e12 / (model_bytes + contract), 3)}",
    f"{6_000 * note / 1e9:.1f} GB",
    f"room for {int(card_room / (6_000 * note))} of those",
    f"{sell / 1e9:.1f} GB",
    f"{math.ceil(40 / (card_room // sell))} cards",
    f"would take {4 * contract / 1e9:.0f} GB",
    f"about {300 * 625 // 1000 * 1000:,} tokens",
    f"${100_000 * 2 / 1e6:.2f}",
    f"${100_000 * 2 * 1.25 / 1e6:.2f}",
    f"${100_000 * 2 * 0.1 / 1e6:.2f}",
]
