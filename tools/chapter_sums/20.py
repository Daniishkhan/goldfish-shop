"""The sums in chapter 20. tools/sums.py runs this, with its own helpers and imports already there."""

pages, page = 8_000 * 12, 600  # tokens on a page, which is about 450 words
pieces = pages * 450 // 200
in_sentence, in_paragraph = 12_000, 4_000  # exceptions, one for every eight pages, and a third as many again (assumed)


def parted(span: int, overlap: int = 0, size: int = 200) -> float:
    """How often something this long is in no piece as a whole, wherever it starts."""
    step = size - overlap
    return sum(start + span > size for start in range(step)) / step


blind = [round(in_sentence * parted(20)), round(in_paragraph * parted(90))]
SUMS[20] = f"Cut documents every 200 words without looking, and a 20-word sentence is cut in two {pct(parted(20), 1)} of the time: {blind[0]:,} of {in_sentence:,} exceptions. Another {in_paragraph:,} have a paragraph of their own, 90 words from the start of the rule to the end of the exception, and the blind cut parts {blind[1]:,} of those. Cut at paragraphs, and none of the first kind are parted and all of the second: {in_paragraph:,} instead of {sum(blind):,}."

questions, section, paragraph, best = 30_000, 900, 60, 3
more = best * (section - paragraph)
flagged = questions * 40 // 100
again = (1_200 * 2 + 100 * 10) / 1e6  # dollars, at $2 and $10 a million tokens
rare = lambda n, all_: math.log(1 + (all_ - n + 0.5) / (n + 0.5))
ALSO[20] = [
    f"{pages * page / 1e6:.1f} million tokens. That's ${pages * page * 2 / 1e6:.0f} a question",
    f"{3 * 12 * page:,} tokens, or {3 * 12 * page * 2 / 1e6 * 100:.1f} cents a question",
    f"{pct(parted(20), 1)} of them is {blind[0]:,} rules",
    f"| Cut every 200 words | {blind[0]:,} | {blind[1]:,} | {sum(blind):,} |",
    f"to go through {pieces:,} pieces of 200 words",
    f"if you cut the {pages:,} pages every 200 words",
    f"a word that's in 100 of them is worth {rare(100, pieces):.1f}, and one that's in half of them {rare(pieces // 2, pieces):.1f}",
    f"{more:,} tokens more, which is half a cent",
    f"that's ${more * 2 / 1e6 * questions:.0f} a day",
    f"about ${rounded(more * 2 / 1e6 * questions * 30)} a month",
    f"at $240 for an annual plan, are ${412 * 240:,}",
    f"{flagged:,} a day at two minutes each is {flagged * 2 // 60} hours. That's {flagged * 2 // 60 // 8} people",
    f"or ${flagged * again:.0f} a day",
    f"It's {2 * page:,} tokens, a quarter of a cent",
    f"{60 * page:,} tokens, or {60 * page * 2 / 1e6 * 100:.0f} cents",
    f"With 19,000 pieces, a word that's in only one of them is worth {math.log(18_999.5 / 1.5):.1f}",
]
