# Exercise 15.1: Cap the tool output before it floods the context
#
# A search tool dumps 25 lines of build logs by default, blowing past the 300-character
# budget for tool output. Change `MAX_LINES` to the largest integer that fits inside 300
# characters, including the truncation banner.

MAX_LINES = 20  # <- change this number


def run_log_tool(lines: list[str]) -> str:
    if len(lines) <= MAX_LINES:
        return "\n".join(lines)
    shown = "\n".join(lines[:MAX_LINES])
    return f"{shown}\n... [{len(lines) - MAX_LINES} more lines truncated]"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


logs = [f"2026-12-26T10:{i:02d}:00Z INFO step {i:02d} finished cleanly" for i in range(25)]
out = run_log_tool(logs)
print("chars:", len(out))
check("includes truncation note", "more lines truncated" in out, True)
check("fits within 300 chars", len(out) <= 300, True)
check("one more line would exceed 300 chars", len("\n".join(logs[: MAX_LINES + 1])) + 30 > 300, True)
