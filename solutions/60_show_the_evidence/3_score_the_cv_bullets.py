# Exercise 60.3: Score the CV bullets
#
# Write `score_bullets(bullets)` to audit a list of CV bullet strings. A bullet passes
# (`True`) only if: - It contains at least one digit (`0`–`9`), showing a concrete scale,
# latency, count or delta. - It contains none of these empty adjectives
# (case-insensitive): `"robust"`, `"seamless"`, `"cutting-edge"`, `"leveraged"`,
# `"ai-powered"`. Return `(passed_count, flagged)` where `flagged` is a list of the
# failing bullet strings in their original order.


def score_bullets(bullets: list[str]) -> tuple[int, list[str]]:
    fluff = ("robust", "seamless", "cutting-edge", "leveraged", "ai-powered")
    passed = 0
    flagged = []
    for b in bullets:
        low = b.lower()
        has_digit = any(ch.isdigit() for ch in b)
        has_fluff = any(w in low for w in fluff)
        if has_digit and not has_fluff:
            passed += 1
        else:
            flagged.append(b)
    return passed, flagged


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


lines = [
    "Built a robust AI-powered customer support bot.",
    "Cut P95 refund latency from 4.2s to 0.9s using prefix caching across 5,000 tickets/day.",
    "Designed a multi-agent workflow for research.",
    "Leveraged LangGraph for seamless 20-step orchestration.",
    "Raised 50-task support eval pass rate from 74% to 94% with deterministic tool guards.",
]
passed, flagged = score_bullets(lines)
check("passed count", passed, 2)
check("flagged bullets", flagged, [
    "Built a robust AI-powered customer support bot.",
    "Designed a multi-agent workflow for research.",
    "Leveraged LangGraph for seamless 20-step orchestration.",
])
