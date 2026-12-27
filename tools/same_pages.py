"""Which pages read differently from before? Compares what a reader sees, not the markup.

    cp -r dist /tmp/dist-before
    (change something, and build)
    uv run python tools/same_pages.py /tmp/dist-before dist

Sixty chapters share one build, so a change for one of them can reach the others.
"""

import html
import re
import sys
from pathlib import Path


def words(page: Path) -> str:
    text = page.read_text()
    # Only the page itself. The menu has every chapter's title in it, so one new title is on every page
    text = text[text.find("<main") : text.find("</main>")] if "<main" in text else text
    text = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    old, new = Path(sys.argv[1]), Path(sys.argv[2])
    names = sorted({str(p.relative_to(site)) for site in (old, new) for p in site.rglob("*.html")})
    changed = []
    for name in names:
        before, after = old / name, new / name
        if not before.exists():
            changed.append(f"{name}  (new)")
        elif not after.exists():
            changed.append(f"{name}  (gone)")
        elif words(before) != words(after):
            changed.append(name)
    print(f"{len(names) - len(changed)} pages read the same, and {len(changed)} don't")
    for name in changed:
        print("  ", name)


if __name__ == "__main__":
    main()
