"""The sums in chapter 47. tools/sums.py runs this, with its own helpers and imports already there."""


def margin(p: float, n: int) -> float:
    return 1.96 * math.sqrt(p * (1 - p) / n)


def gap_margin(p: float, q: float, n: int) -> float:
    return 1.96 * math.sqrt((p * (1 - p) + q * (1 - q)) / n)


def coins(fixed: int, broke: int) -> float:
    n, most = fixed + broke, max(fixed, broke)
    return min(1.0, 2 * sum(math.comb(n, k) for k in range(most, n + 1)) / 2**n)


def false_winner(tries: int, tasks: int = 100) -> float:
    """Two prompts that are equally good, and tries counted as if each were a task. Of the tasks, 13% go from 1 in 10 to
    9 in 10 or back, and 25% are right 7 times in 10 with both. How often is the difference outside the margin?"""
    really = 0.13 * 0.8**2 / tasks
    unsteady = (0.25 * 2 * 0.7 * 0.3 + 0.13 * 2 * 0.1 * 0.9) / (tasks * tries)
    share = 0.58 + 0.25 * 0.7 + 0.13 * 0.5
    ratio = gap_margin(share, share, tasks * tries) / math.sqrt(really + unsteady)
    return math.erfc(ratio / math.sqrt(2))


def needed(spread: float, gain: float) -> float:
    return ((1.96 + 0.8416) * spread / gain) ** 2


run = (30_000 * 2 + 4_000 * 10) / 1e6  # at $2 and $10 a million tokens
once = math.sqrt(0.22 - 0.04**2)  # 13 tasks at +1 and 9 at -1
ten = math.sqrt(0.13 * 0.8**2 - 0.04**2)  # 9 tasks at +0.8 and 4 at -0.8
assert round(run, 2) == 0.10 and round(ten, 3) == 0.286
assert 0.25 < false_winner(10) < 0.29 and 0.68 < false_winner(100) < 0.73, (false_winner(10), false_winner(100))

SUMS[47] = f"80 out of 100 means \"somewhere from {80 - 100 * margin(0.8, 100):.0f} to {80 + 100 * margin(0.8, 100):.0f}\". Two prompts are equally good, and each gets ten tries at 100 tasks. Count that as 1,000 tasks, and the eval finds a winner about one time in four. With a hundred tries each, it's {10 * false_winner(100):.0f} times in 10, and that wrong answer costs ${2 * 100 * 100 * run:,.0f}. Count tasks, and it's 1 in 20."

low, high = likely(45, 50)
ALSO[47] = [
    f"or {100 * margin(0.8, 100):.0f} points",
    f"and the new one from {100 * (0.84 - margin(0.84, 100)):.0f} to {100 * (0.84 + margin(0.84, 100)):.0f}",
    f"({100 * (0.8 - margin(0.8, 150)):.0f} to {100 * (0.8 + margin(0.8, 150)):.0f}, and {100 * (0.9 - margin(0.9, 150)):.0f} to {100 * (0.9 + margin(0.9, 150)):.0f})",
    f"Four points, give or take {100 * gap_margin(0.8, 0.84, 100):.1f}, is",
    f"80% against 90%: {per_arm(0.8, 0.9)} tasks for each",
    f"80% against 84%: {per_arm(0.8, 0.84):,} tasks for each",
    f"the {per_arm(0.8, 0.84) - 100:,} that they don't have come to {round((per_arm(0.8, 0.84) - 100) / 2, -1):.0f} hours",
    f"coins do that {pct(coins(13, 9), 1)} of the time",
    f"It's {196 * once / 10:.1f} now instead of {100 * gap_margin(0.8, 0.84, 100):.1f}",
    f"it would take about {round(needed(once, 0.04), -1):,.0f} tasks",
    f"That's 2,000 runs, it costs ${2_000 * run:.0f}",
    f"The margin is down to {100 * gap_margin(0.8, 0.84, 1_000):.1f}, so the range runs from {4 - 100 * gap_margin(0.8, 0.84, 1_000):.1f} to {4 + 100 * gap_margin(0.8, 0.84, 1_000):.1f}",
    f"It comes to {196 * ten / 10:.1f}",
    f"which is about {round(needed(ten, 0.04), -1):.0f}",
    f"it's {400 // 2} hours, where one try each and no pairs would have taken {round(per_arm(0.8, 0.84) / 2, -1):.0f}",
    f"about one time in {['', '', '', '', '', '', '', '', 'eight'][round(1 / 0.95**40)]}",
    f"which is {math.sqrt(22) / 2:.1f}",
    f"1.96 × √22 is {1.96 * math.sqrt(22):.0f}",
    f"The runs cost ${400 * 10 * 2 * run:.0f}",
    f"you'd need about {round(needed(ten, 0.02), -2):,.0f} tasks. That's {1_600 // 2} hours",
    f"up to about {100 * (1 - likely(200, 200)[0]):.0f} in 100 still could",
    f"about {10 * coins(20, 14):.0f} times in 10",
    f"about {1.96 * math.sqrt(34):.0f} tasks, and 11 in 300 is just under {math.ceil(100 * 1.96 * math.sqrt(34) / 300)} points",
    f"around {round(needed(0.3, 0.02), -2):,.0f}",
    f"about {round(needed(0.3, 0.04), -1):.0f}",
    f"which says {100 * low:.0f} to {100 * high:.0f}",
    f"about {100 * margin(0.9, 50):.0f} points, so 82 to 98",
]
