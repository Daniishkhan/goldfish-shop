"""Brings one finished chapter from a writer's copy of the repo into this one.

    uv run python tools/take_chapter.py 48 /path/to/copy

It takes the chapter's own files, its entry, its row of words and its rows on the shelf in CURRICULUM.md, and its
rows in the glossary. Anything else that the writer changed is listed and left where it is, because it's shared.
"""

import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SKIP = {".git", ".venv", "dist", "dist-sample", "dist-look", "node_modules", "__pycache__", "exercises", "solutions", ".DS_Store", "uv.lock"}


def own(n: int) -> list[str]:
    return [f"book/chapters/{n:02}.md", f"book/exercises/{n:02}.txt", f"book/exercises/{n:02}_tries.py",
            f"book/build/figures/ch{n:02}.mjs", f"book/web/play/{n:02}.js", f"tools/chapter_sums/{n:02}.py"]


def entry(text: str, n: int) -> re.Match[str]:
    found = re.search(rf"(?ms)^### {n}\. .*?(?=^###? |\Z)", text)
    if not found:
        sys.exit(f"CURRICULUM.md has no chapter {n}")
    return found


def curriculum(mine: str, theirs: str, n: int) -> str:
    old, new = entry(mine, n), entry(theirs, n)
    mine = mine[: old.start()] + new[0] + mine[old.end():]
    row = rf"(?m)^\| {n} \| (?!\*).+\|$"
    words = re.search(row, theirs.partition("\n## The words")[2])
    body, mark, table = mine.partition("\n## The words")
    if words:
        if re.search(row, table):
            table = re.sub(row, lambda _: words[0], table)
        else:
            rows = list(re.finditer(r"(?m)^\| (\d+) \|.*\n", table))
            at = next((r.start() for r in rows if int(r[1]) > n), rows[-1].end())
            table = table[:at] + words[0] + "\n" + table[at:]
    paper = rf"(?m)^\| {n} \| \*.+\|\n"  # a paper that two chapters share stays as it is
    shelf = re.findall(paper, theirs)
    if re.search(paper, body):
        done = iter(["".join(shelf)])
        body = re.sub(paper, lambda _: next(done, ""), body)
    elif shelf:
        rows = list(re.finditer(r"(?m)^\| (\d+)[\d, ]* \| \*.*\n", body))
        at = next((r.start() for r in rows if int(r[1]) > n), rows[-1].end())
        body = body[:at] + "".join(shelf) + body[at:]
    return body + mark + table


def glossary(mine: str, theirs: str, n: int) -> str:
    lines = [row for row in mine.splitlines() if not row.startswith(f"{n}|")]
    new = [row for row in theirs.splitlines() if row.startswith(f"{n}|")]
    at = next((i for i, row in enumerate(lines) if row[:1].isdigit() and int(row.split("|")[0]) > n), len(lines))
    return "\n".join(lines[:at] + new + lines[at:]) + "\n"


def main(n: int, copy: Path) -> None:
    for name in own(n):
        if (copy / name).exists():
            (HERE / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(copy / name, HERE / name)
        else:
            print("missing  ", name)
    for name, join in [("CURRICULUM.md", curriculum), ("book/glossary.txt", glossary)]:
        (HERE / name).write_text(join((HERE / name).read_text(), (copy / name).read_text(), n))
    base = copy.parent / "base"  # the repo as it was when the writers got their copies
    if base.exists():
        for file in sorted(p for p in copy.rglob("*") if p.is_file()):
            name = file.relative_to(copy)
            if SKIP & set(name.parts[:1]) or "__pycache__" in name.parts or str(name) in {*own(n), "CURRICULUM.md", "book/glossary.txt", "runner/list.json"}:
                continue
            if not (base / name).exists() or (base / name).read_bytes() != file.read_bytes():
                print("not taken", name)
    print(f"ok        chapter {n} is in. Now build")


main(int(sys.argv[1]), Path(sys.argv[2]).resolve())
