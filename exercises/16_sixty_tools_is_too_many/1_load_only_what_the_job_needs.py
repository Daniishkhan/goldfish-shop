# Exercise 16.1: Load only what the job needs
#
# A 40-turn run has 60 tools (350 tokens each) in its catalogue, and each turn has a
# schema budget of 80,000 tokens total across the whole run (2,000 tokens per turn). The
# right tool sits at rank 4 in search results. Change `TOP_K` so the right tool is loaded
# while total schema tokens stay within 80,000.

TOP_K = 2  # <- change this number

TURNS = 40
TOKENS_PER_TOOL = 350
RIGHT_TOOL_RANK = 4

loaded_tokens = TOP_K * TOKENS_PER_TOOL * TURNS
found_right_tool = TOP_K >= RIGHT_TOOL_RANK
print(f"top {TOP_K}: {loaded_tokens:,} tokens, found={found_right_tool}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


check("right tool is included", found_right_tool, True)
check("stays under 80,000 token budget", loaded_tokens <= 80_000, True)
check("well below all 60 tools", loaded_tokens < 60 * TOKENS_PER_TOOL * TURNS, True)
