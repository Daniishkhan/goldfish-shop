"""Checks that the plan hangs together.

    uv run python tools/check.py

60 chapters in 9 parts, every field filled in, every sum the one that tools/sums.py works
out, at most one paper to a chapter and all of them on the shelf, every word in the glossary
under the chapter that explains it, and no dead links. In a chapter that's written, the other
numbers have to be the ones that tools/sums.py works out as well.
"""

import re
import sys
from pathlib import Path

from sums import ALSO, SUMS

ROOT = Path(__file__).resolve().parent.parent
PARTS = {1: 6, 2: 6, 3: 10, 4: 7, 5: 9, 6: 7, 7: 7, 8: 2, 9: 6}
FIELDS = ["Opener", "Primitive", "Sum", "Exercises", "Out loud", "In the wild"]

problems: list[str] = []


def want(ok: bool, problem: str) -> None:
    if not ok:
        problems.append(problem)


def slug(heading: str) -> str:
    """The anchor that GitHub makes for a heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def chapters(text: str) -> None:
    body, _, after = text.partition("\n## The shelf")
    want(bool(after), "CURRICULUM.md has no shelf")
    numbers, titles, papers = [], [], set()
    for part in re.split(r"\n(?=## Part \d)", body)[1:]:
        number = int(re.match(r"## Part (\d)", part)[1])
        found = re.split(r"\n(?=### \d)", part)[1:]
        want(len(found) == PARTS.get(number), f"part {number} has {len(found)} chapters, not {PARTS.get(number)}")
        for chapter in found:
            n, title = re.match(r"### (\d+)\. (.+)", chapter).groups()
            n = int(n)
            numbers.append(n)
            titles.append(title)
            fields = dict(re.findall(r"^- \*\*(.+?):\*\* (.+)$", chapter, re.M))
            for name in FIELDS:
                want(bool(fields.get(name)), f"chapter {n} has no '{name}'")
            want(fields.get("Sum") == SUMS.get(n), f"chapter {n}: the sum isn't the one in tools/sums.py")
            steps = [int(x) for x in re.findall(r"(?:^| )(\d)\. ", fields.get("Exercises", ""))]
            want(3 <= len(steps) <= 6 and steps == list(range(1, len(steps) + 1)), f"chapter {n} needs three to six exercises, numbered in order")
            questions = fields.get("Out loud", "")
            want(len(re.findall(r"[.?](?= |$)", questions)) >= 2, f"chapter {n} needs two questions")
            want(chapter.count("- **Paper:**") <= 1, f"chapter {n} has more than one paper")
            if "Paper" in fields:
                paper = re.search(r"\*(.+?)\*", fields["Paper"])[1]
                papers.add(paper)
                row = next((line for line in after.splitlines() if paper in line), "")
                want(bool(re.search(rf"\b{n}\b", row.split("|")[1] if row else "")), f"chapter {n}: '{paper}' isn't on the shelf for it")
    want(numbers == list(range(1, 61)), "the chapters aren't numbered 1 to 60 in order")
    want(len(set(titles)) == len(titles), "two chapters have the same title")
    for row in re.findall(r"^\| [\d, ]+ \| \*(.+?)\*", after, re.M):
        want(row in papers, f"'{row}' is on the shelf, but no chapter uses it")


def links() -> None:
    skip = {".git", ".venv", "node_modules"}
    for page in ROOT.rglob("*.md"):
        if skip & set(page.relative_to(ROOT).parts):
            continue
        text = re.sub(r"(?s)```.*?```|<!--.*?-->", "", page.read_text())
        for target in re.findall(r"\]\((?!https?:|mailto:|ch:)([^)\s]+)\)", text):
            path, _, anchor = target.partition("#")
            other = (page.parent / path).resolve() if path else page
            where = f"{page.relative_to(ROOT)}: dead link to {target}"
            want(other.exists(), where)
            if anchor and other.is_file():
                want(anchor in map(slug, re.findall(r"^#+ (.+)$", other.read_text(), re.M)), where)


def words(text: str) -> None:
    table = text.partition("\n## The words")[2]
    home = {word: int(n) for n, row in re.findall(r"^\| (\d+) \| (.+) \|$", table, re.M) for word in row.split(", ")}
    want(bool(home), "CURRICULUM.md has no table of words")
    for line in (ROOT / "book/glossary.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            n, name = line.split("|")[:2]
            want(home.get(name) == int(n), f"glossary: '{name}' is under chapter {n}, and CURRICULUM.md has it under {home.get(name, 'no chapter')}")


def numbers_in_the_text() -> None:
    for n, lines in ALSO.items():
        chapter = " ".join((ROOT / f"book/chapters/{n:02}.md").read_text().split())
        for line in lines:
            want(line in chapter, f"chapter {n} doesn't say '{line}', which is what tools/sums.py works out")


plan = (ROOT / "CURRICULUM.md").read_text()
chapters(plan)
words(plan)
links()
numbers_in_the_text()
for problem in problems:
    print("not yet ", problem)
if problems:
    sys.exit(1)
print("ok       60 chapters, every field, every sum, every paper, every word, every link")
