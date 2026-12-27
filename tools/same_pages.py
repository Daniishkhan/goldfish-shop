"""Which pages read differently from before? Compares what a reader sees, not the markup.

    cp -r dist /tmp/dist-before
    (change something, and build)
    uv run python tools/same_pages.py /tmp/dist-before dist
    uv run python tools/same_pages.py --show /tmp/dist-before dist      and what changed on each

All the chapters share one build, so a change for one of them can reach the others.
"""

import difflib
import html
import re
import sys
from pathlib import Path


def words(page: Path) -> list[str]:
    """What a reader sees, one paragraph, cell or line of a list at a time."""
    text = page.read_text()
    # Only the page itself. The menu has every chapter's title in it, so one new title is on every page
    text = text[text.find("<main") : text.find("</main>")] if "<main" in text else text
    text = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", text)
    pieces = re.split(r"(?=<(?:p|div|li|h\d|tr|dt|dd|section|details|summary)\b)", text)
    plain = [" ".join(html.unescape(re.sub(r"<[^>]+>", " ", piece)).split()) for piece in pieces]
    return [piece for piece in plain if piece]


def main() -> None:
    show, folders = "--show" in sys.argv, [a for a in sys.argv[1:] if a != "--show"]
    if len(folders) != 2:
        sys.exit(__doc__)
    old, new = map(Path, folders)
    names = sorted({str(p.relative_to(site)) for site in (old, new) for p in site.rglob("*.html")})
    changed = []
    for name in names:
        before, after = old / name, new / name
        if not before.exists():
            changed.append(f"{name}  (new)")
        elif not after.exists():
            changed.append(f"{name}  (gone)")
        elif " ".join(words(before)) != " ".join(words(after)):
            lines = difflib.unified_diff(words(before), words(after), lineterm="", n=0) if show else []
            changed.append("\n        ".join([name, *(line[:240] for line in lines if re.match(r"[+-](?![+-]{2})", line))]))
    print(f"{len(names) - len(changed)} pages read the same, and {len(changed)} don't")
    for name in changed:
        print("  ", name)


if __name__ == "__main__":
    main()
