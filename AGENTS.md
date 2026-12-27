# Agent Runtimes from Scratch

A book for software engineers who want a senior AI engineer's job, most likely at a large company with a lot of data. It's a website with exercises: sixty chapters, in Python, made from the sources in `book/`.

## Where things are

| | |
| --- | --- |
| [STYLE.md](STYLE.md) | How it's written: voice, flow, definitions, the shape of a chapter. Read it before you change a word |
| [book/chapters/39.md](book/chapters/39.md) | The model for every chapter |
| [CURRICULUM.md](CURRICULUM.md) | What each chapter covers. The site takes its titles from here |
| [book/README.md](book/README.md) | The markup, and what the build checks |
| [.claude/skills/write-chapter/SKILL.md](.claude/skills/write-chapter/SKILL.md) | How to write a chapter, step by step. Any tool or person can follow it |
| [.claude/skills/review-chapter/SKILL.md](.claude/skills/review-chapter/SKILL.md) | How to have one read by four fresh readers |
| [research/](research/) | What postings, interviews and current docs say |

## Things to type

| | |
| --- | --- |
| `node book/build.mjs` | Builds the book, runs every program, and says what's wrong |
| `node book/build.mjs serve` | The same, and shows it at <http://localhost:4180>. If that's already running, leave it: it serves each new build by itself |
| `node book/build.mjs browser` | Runs every program and slider in Chrome |
| `uv run python tools/check.py` | Does the curriculum hang together? |
| `uv run python tools/check_runner.py` | Every exercise, solved and unsolved |
| `uv run python tools/page_text.py 39` | A chapter as a reader sees it, without the answers to its exercises |

## Rules

1. **Change only the chapters that you were asked to change.** The ones that may be rewritten now: **39**, and no others. It's been waiting for Dan's OK since 27 December 2026. When Dan gives it, write here which chapters come next.
2. **Nothing gets pushed or published** unless Dan asks for that. Commit when Dan asks.
3. **Never edit what the build makes:** `exercises/`, `solutions/`, `dist/` and `runner/list.json`.
4. **A claim about a real product, company or incident needs a source** that you opened that day, and a link beside it. "I read it somewhere" isn't one, and neither is another agent's report.
5. **No story.** No characters, no made-up world. Plain engineering, with real names for things.
6. **A chapter is finished when** the build passes, the browser run passes, you've looked at the page on a phone and in the dark, and fresh readers have read it. Not before.
