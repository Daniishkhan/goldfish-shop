"""The sums in chapter 16. tools/sums.py runs this, with its own helpers and imports already there."""

per_tool, turns = 350, 40


def tool_bill(shown: int, found: int = 0, in_list: bool = False, turns: int = turns, every: int = 5, per_tool: int = per_tool) -> float:
    """Input for one job, in dollars, at $2 a million: writes at 1.25 of that, and reads at 0.1.

    2,000 tokens of instructions, and 1,000 more of conversation each turn. A search is a request of its own.
    """
    tools, history, cached, total = shown * per_tool, 1_000, 0, 0.0
    for turn in range(turns):
        for step in ["search", "work"] if found and turn % every == 0 else ["work"]:
            request = tools + 2_000 + history
            total += cached * 0.1 + (request - cached) * 1.25
            cached = request
            if step == "work":
                history += 1_000
            elif in_list:
                tools, cached = tools + found * per_tool, 0
            else:
                history += found * per_tool
    return total * 2 / 1e6


always, in_the_list, at_the_end = tool_bill(60), tool_bill(6, 3, in_list=True), tool_bill(7, 3)
SUMS[16] = f"60 tools at {per_tool} tokens each, sent on all of {turns} turns, is {60 * per_tool * turns:,} tokens of descriptions. With a prompt cache the whole job is ${always:.2f} of input. Show 6 and add what a search finds to the tool list, and it's ${in_the_list:.2f}, because the start keeps changing. Add it at the end, and it's ${at_the_end:.2f}."
marked, was_shown, picked = 200, 176, 170
low, high = likely(picked, marked)
ALSO[16] = [
    f"Sixty of them are {60 * per_tool:,} tokens",
    f"which is {60 * per_tool * turns:,} tokens",
    f"or {rounded(55_000 / 58)} each",
    f"It's {pct(9 / 60)} of the tokens",
    f"costs ${1000 * (in_the_list - always):.0f} a day more",
    f"they come to only {60 * per_tool * (1.25 + 0.1 * (turns - 1)) * 2 / 1e6 * 100:.0f} cents of it",
    f"costs {(always - at_the_end) * 100:.0f} cents a job more",
    f"that's {(tool_bill(60, per_tool=950) - tool_bill(7, 3, per_tool=950)) * 100:.0f} cents, so put your own size in",
    f"save about {(tool_bill(45) - at_the_end) * 100:.0f} cents on a job of 40 turns",
    f"four servers are {4 * 2 * 10} minutes a month. Forty servers are {40 * 2 * 10 / 60:.0f} hours",
    f"{was_shown}, which is {pct(was_shown / marked)}",
    f"{picked}, which is {pct(picked / was_shown)} of the {was_shown}",
    f"{picked} of {marked} is {pct(picked / marked)}",
    f"somewhere between {pct(low)} and {pct(high)}",
    f"{1000 * (marked - was_shown) // marked} never see their tool",
    f"That leaves {500 * (marked - was_shown) // marked}",
    f"600 descriptions are {600 * per_tool:,} tokens.",
    f"it's {600 * per_tool * 2 / 1e4:.0f} cents for a request",
]
