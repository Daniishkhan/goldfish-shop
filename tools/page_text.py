"""Prints a chapter the way a reader meets it: no markup, no hidden code, and a note wherever
something stays closed until it's clicked.

    uv run python tools/page_text.py 39
    uv run python tools/page_text.py 39 --answers    with the hints and answers to the exercises

It reads the built page, so build first. It's for reviewers, who would otherwise read the source
and miss what a reader can't see. The exercises come without their hints and answers, so that
whoever solves them does it cold.
"""

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# What each part of a page is called in the printout
BOXES = [
    (r'<section class="recall"', "[WORDS YOU NEED FIRST]"),
    (r'<aside class="ask"', "[QUESTION TO THE READER]"),
    (r'<section class="pattern"', "[PATTERN CARD]"),
    (r'<section class="pick"', "[CHOOSE ONE, for each situation]"),
    (r'<section class="review"', "[CODE TO REVIEW: the reader clicks the lines they'd comment on]"),
    (r'<section class="interview"', "[INTERVIEW: each follow-up opens when it's clicked]"),
    (r'<aside class="wild"', "[IN THE WILD]"),
    (r'<section class="ex"', "[EXERCISE]"),
]


def page(number: int) -> Path:
    found = sorted((ROOT / "dist" / "chapters").glob(f"{number}-*.html"))
    if not found:
        sys.exit(f"There's no page for chapter {number} in dist/. Build first: node book/build.mjs")
    return found[0]


def text(source: str, answers: bool = False) -> str:
    body = source[source.index("<article") : source.index("</article>")]
    if not answers:
        body = re.sub(r'(?s)<details class="hint"[^>]*>\s*<summary>(.*?)</summary>.*?</details>', r"<p>[LEFT OUT HERE: \1]</p>", body)
    body = re.sub(r"(?s)<(script|style|noscript)\b.*?</\1>", "", body)
    # A drawing is its description and its caption. A thing to play with is only its name
    body = re.sub(r'(?s)<svg[^>]*aria-label="([^"]*)"[^>]*>.*?</svg>', r"<p>[DRAWING: \1]</p>", body)
    body = re.sub(r'<div class="play" data-play="(\w+)">', r"<p>[SLIDERS TO PLAY WITH: \1]</p><div>", body)
    # Programs keep their lines
    body = re.sub(r'(?s)<pre[^>]*>(.*?)</pre>', lambda m: "\n```\n" + re.sub(r"<[^>]+>", "", m[1]).strip("\n").replace("\n", "\x00") + "\n```\n", body)
    for start, name in BOXES:
        body = re.sub(start, f"<p>{name}</p>" + start, body)
    body = re.sub(r"<summary>(.*?)</summary>", r"<p>[CLOSED UNTIL CLICKED: \1]</p>", body)
    body = re.sub(r"<button[^>]*>(?:Copy|Run|Reset)</button>", "", body)
    body = re.sub(r'<a [^>]*href="(https?:[^"]+)"[^>]*>(.*?)</a>', r"\2 <\1>".replace("<", "&lt;", 1).replace(">", "&gt;"), body)
    body = re.sub(r"<h([1-3])[^>]*>(.*?)</h\1>", lambda m: f"\n\n{'#' * int(m[1])} {m[2]}\n\n", body)
    body = re.sub(r"<li\b[^>]*>", "\n- ", body)
    body = re.sub(r"</t[dh]>\s*<t[dh][^>]*>", " | ", body)
    body = re.sub(r"</(p|div|tr|dt|dd|li|ul|ol|pre|figcaption|blockquote|table|section|aside|details)>", "\n", body)
    body = html.unescape(re.sub(r"<[^>]+>", "", body)).replace("\x00", "\n")
    return re.sub(r"\n\s*\n+", "\n\n", body).strip()


if __name__ == "__main__":
    answers = "--answers" in sys.argv
    wanted = [a for a in sys.argv[1:] if a != "--answers"]
    if len(wanted) != 1 or not wanted[0].isdigit():
        sys.exit(__doc__)
    print(text(page(int(wanted[0])).read_text(), answers))
