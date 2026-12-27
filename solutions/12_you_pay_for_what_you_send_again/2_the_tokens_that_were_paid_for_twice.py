# Exercise 12.2: The tokens that were paid for twice (about 10 minutes)
#
# Two providers send you their counts, and `four_counts` turns them into the same four:
# `input`, `read`, `write` and `output`. No token may be in two of them. It treats both
# providers alike, so one of them comes out far too dear.
#
# - Claude's `input_tokens` holds only what the cache had no part in. The cached tokens
#   are beside it.
# - OpenAI's `input_tokens` holds everything. The cached tokens are inside it, and
#   `input_tokens_details` says how many. Older models leave out `cache_write_tokens`, and
#   then it's 0.


def four_counts(provider: str, usage: dict) -> dict:
    if provider == "claude":
        return {
            "input": usage["input_tokens"],
            "read": usage["cache_read_input_tokens"],
            "write": usage["cache_creation_input_tokens"],
            "output": usage["output_tokens"],
        }
    inside = usage["input_tokens_details"]
    read = inside["cached_tokens"]
    write = inside.get("cache_write_tokens", 0)
    return {
        "input": usage["input_tokens"] - read - write,
        "read": read,
        "write": write,
        "output": usage["output_tokens"],
    }


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def claude(plain, read, write, output):
    return four_counts("claude", {"input_tokens": plain, "cache_read_input_tokens": read, "cache_creation_input_tokens": write, "output_tokens": output})


def openai(everything, output, **inside):
    return four_counts("openai", {"input_tokens": everything, "input_tokens_details": inside, "output_tokens": output})


same = {"input": 40, "read": 58_000, "write": 960, "output": 300}
check("step 50, from OpenAI", openai(59_000, 300, cached_tokens=58_000, cache_write_tokens=960), same)
check("step 50, from Claude", claude(40, 58_000, 960, 300), same)
check("OpenAI, and nothing in the cache", openai(700, 20, cached_tokens=0, cache_write_tokens=0), {"input": 700, "read": 0, "write": 0, "output": 20})
check("OpenAI, the first step", openai(10_050, 280, cached_tokens=0, cache_write_tokens=10_000), {"input": 50, "read": 0, "write": 10_000, "output": 280})
check("an older model, without cache_write_tokens", openai(5_000, 90, cached_tokens=4_096), {"input": 904, "read": 4_096, "write": 0, "output": 90})
check("Claude, with more plain tokens than cached ones", claude(9_000, 2_000, 500, 10), {"input": 9_000, "read": 2_000, "write": 500, "output": 10})
