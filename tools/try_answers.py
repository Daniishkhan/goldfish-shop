"""Tries wrong answers on a chapter's exercises. A check that lets one through is a bug in the exercise.

    uv run python tools/try_answers.py 39
    uv run python tools/try_answers.py 39 --show     and what the checks said to each of them
    uv run python tools/try_answers.py 39 mine.py    a list of your own

The answers are in book/exercises/39_tries.py. It's Python, with four more words to use:

    wrong(2, "no wait", ("now + error.wait", "now"))        exercise 2's own answer with a piece changed. It has to be refused
    right(2, "looks for a wait", ("isinstance(", "has("))   another way to be right. It has to pass
    wrong(3, "from scratch", whole="def claim(db, now): …") a whole answer, in place of a change
    answer(3), unsolved(3)                                  what the book has, to cut pieces from

A wrong one that ends in a traceback, or never ends, is refused as well. But the reader learns less from that than from
a "not yet", so those are listed too.
"""

import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK = (ROOT / "book/code/check.py").read_text()
SECONDS = 25


def halves(n: int) -> dict[int, dict[str, tuple[str, str]]]:
    """For each exercise, its unsolved program and its answer, cut in two where the checks begin."""
    all_of_them = {}
    for i, part in enumerate(re.split(r"(?m)^@ ", (ROOT / f"book/exercises/{n:02}.txt").read_text())[1:], 1):
        code = re.search(r"(?ms)^```\n(.*?)^```$", part)[1].split("\n")
        both = {}
        for which, keep, drop in (("unsolved", "-|", "+|"), ("answer", "+|", "-|")):
            lines = [line[2:] if line.startswith(keep) else line for line in code if not line.startswith(drop)]
            both[which] = tuple("\n".join(lines).split("//////"))
        all_of_them[i] = both
    return all_of_them


def attempt(top: str, checks: str) -> tuple[bool, str]:
    """Did it pass, and if it didn't, what was the first thing that went wrong?"""
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "attempt.py"
        file.write_text(f"{top}\n\n{CHECK}\n\n{checks}")
        env = {**os.environ, "PYTHONPATH": str(ROOT / "book/code")}
        try:
            r = subprocess.run([sys.executable, str(file)], cwd=folder, env=env, capture_output=True, text=True, timeout=SECONDS)
        except subprocess.TimeoutExpired:
            return False, f"it never ends (I stopped it after {SECONDS} seconds)"
    if r.returncode == 0 and "not yet" not in r.stdout:
        return True, ""
    said = re.search(r"(?m)^not yet .*(\n +got:.*)?(\n +wanted:.*)?", r.stdout)
    return False, re.sub(r"\n +", " | ", said[0]) if said else "traceback: " + (r.stderr.strip().split("\n") or [""])[-1]


def main() -> int:
    show, given = "--show" in sys.argv, [a for a in sys.argv[1:] if a != "--show"]
    if not given or not given[0].isdigit() or len(given) > 2:
        sys.exit(__doc__)
    n = int(given[0])
    tries = Path(given[1]) if len(given) == 2 else ROOT / f"book/exercises/{n:02}_tries.py"
    if not tries.exists():
        sys.exit(f"There's no {tries}. The top of {Path(__file__).name} says how to write one.")
    book, cases = halves(n), []

    def add(should_pass: bool, i: int, name: str, *edits: tuple[str, str], whole: str | None = None) -> None:
        top = book[i]["answer"][0] if whole is None else whole
        for old, new in edits:
            if old not in top:
                sys.exit(f"{n}.{i}, {name}: the answer doesn't have this in it any more:\n{old}")
            top = top.replace(old, new)
        cases.append((should_pass, i, name, top))

    words = {
        "wrong": lambda *a, **k: add(False, *a, **k),
        "right": lambda *a, **k: add(True, *a, **k),
        "answer": lambda i: book[i]["answer"][0],
        "unsolved": lambda i: book[i]["unsolved"][0],
    }
    exec(compile(tries.read_text(), str(tries), "exec"), words)
    for i in book:  # what the book itself has
        add(True, i, "the book's answer")
        add(False, i, "unsolved", whole=book[i]["unsolved"][0])

    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(lambda c: attempt(c[3], book[c[1]]["answer"][1]), cases))
    surprises = 0
    for (should_pass, i, name, _), (passed, said) in zip(cases, results):
        if passed != should_pass:
            surprises += 1
            print(f"not yet  {n}.{i}, {name}: " + ("it's wrong, and it passes" if passed else f"it's right, and it's refused\n           {said}"))
        elif show and said or said.startswith(("traceback", "it never ends")):
            print(f"         {n}.{i}, {name}: {said}")
    right = sum(c[0] for c in cases)
    print(f"{'not yet' if surprises else 'ok     '}  {len(cases)} answers to {len(book)} exercises: {len(cases) - right} wrong ones, {right} right ones, and {surprises or 'no'} surprises")
    return 1 if surprises else 0


if __name__ == "__main__":
    sys.exit(main())
