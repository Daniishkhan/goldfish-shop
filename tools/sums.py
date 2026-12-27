"""The sum that surprises, one for each chapter, worked out rather than remembered.

    uv run python tools/sums.py        all of them
    uv run python tools/sums.py 17     one of them

CURRICULUM.md quotes these lines word for word, and tools/check.py makes sure that it does.
Where a sum needs an assumption (a price, a speed), the line says so.

Each chapter's sums are in chapter_sums/, in a file of its own. A chapter has more numbers than one. The others are in ALSO, in the words that the chapter uses, and
tools/check.py looks for each of them in the chapter. So if you change an assumption, it tells you
which sentences are now wrong.
"""

import math
import sys
from pathlib import Path

SUMS: dict[int, str] = {}
ALSO: dict[int, list[str]] = {}


def pct(x: float, digits: int = 0) -> str:
    return f"{100 * x:.{digits}f}%"


def rounded(x: float, digits: int = 2) -> str:
    """12,345 to two digits is 12,000."""
    return f"{round(x, digits - 1 - math.floor(math.log10(x))):,.0f}"


def likely(right: int, marked: int) -> tuple[float, float]:
    """Where the real share probably is, after marking a sample (Wilson's interval, 95%)."""
    p, z = right / marked, 1.96
    middle, width = p + z * z / (2 * marked), z * math.sqrt(p * (1 - p) / marked + z * z / (4 * marked**2))
    return (middle - width) / (1 + z * z / marked), (middle + width) / (1 + z * z / marked)


def per_arm(p: float, q: float) -> int:
    """Runs needed on each side to tell p from q: 5% significance, 80% power."""
    return math.ceil((1.96 + 0.8416) ** 2 * (p * (1 - p) + q * (1 - q)) / (p - q) ** 2)


# Each chapter keeps its sums in a file of its own
for file in sorted((Path(__file__).parent / "chapter_sums").glob("[0-9][0-9].py")):
    helpers = {"math": math, "pct": pct, "rounded": rounded, "likely": likely, "per_arm": per_arm, "SUMS": SUMS, "ALSO": ALSO}
    exec(compile(file.read_text(), str(file), "exec"), helpers)


if __name__ == "__main__":
    wanted = [int(a) for a in sys.argv[1:]] or sorted(SUMS)
    for number in wanted:
        print(f"{number:>2}. {SUMS[number]}", *(f"    and: {line}" for line in ALSO.get(number, []) if len(wanted) == 1), sep="\n")
