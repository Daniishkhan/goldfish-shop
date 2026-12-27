# Agent Runtimes from Scratch

A book for software engineers who want a senior AI engineer's job, most likely at a large company with a lot of data. It's a website with exercises, in Python, made from the sources in `book/`.

[CURRICULUM.md](CURRICULUM.md) describes sixty chapters, and **all of them are written.** Dan approved [chapter 39](book/chapters/39.md) on 27 December 2026, as the model for the rest.

## Where things are

| | |
| --- | --- |
| [STYLE.md](STYLE.md) | How it's written: voice, flow, definitions, the shape of a chapter. Read it before you write a word |
| [book/chapters/39.md](book/chapters/39.md) | The model for every chapter, with [its exercises](book/exercises/39.txt) |
| [CURRICULUM.md](CURRICULUM.md) | What each chapter covers, and which words it explains. The site takes its titles from here |
| [PLAN.md](PLAN.md) | Who it's for, the order of writing, and what's left |
| [book/README.md](book/README.md) | The markup, drawings and sliders, and what the build checks |
| [.claude/skills/write-chapter/SKILL.md](.claude/skills/write-chapter/SKILL.md) | How to write a chapter, step by step. Any tool or person can follow it |
| [.claude/skills/review-chapter/SKILL.md](.claude/skills/review-chapter/SKILL.md) | How to have one read by four fresh readers |
| [research/](research/) | What postings, interviews and current docs say |

## Things to type

| | |
| --- | --- |
| `node book/build.mjs` | Builds the book, runs every program, and says what's wrong |
| `node book/build.mjs serve` | The same, and shows it at <http://localhost:4180>. If that's already running, leave it: it serves each new build by itself |
| `node book/build.mjs browser 39` | Runs every program and slider of chapter 39 in Chrome. Without a number, the whole book |
| `node tools/look.mjs 39` | Pictures of the page, and what runs off the edge or can't be reached from the keyboard |
| `uv run python tools/try_answers.py 39` | Wrong answers to chapter 39's exercises. Does a check let one through? |
| `uv run python tools/check.py` | Does the curriculum hang together? |
| `uv run python tools/check_runner.py` | Every exercise, solved and unsolved |
| `uv run python tools/page_text.py 39` | A chapter as a reader sees it, without the answers to its exercises |

## Rules

1. **Write the chapters that Dan asks for,** and change no others. In Claude Code that's `/write-chapter 48`. If several are written at the same time, each gets a git worktree of its own.
2. **Write each one fresh,** from its entry in the curriculum and in the shape of chapter 39. There's an earlier version of all sixty in git, under the tag `all-60-chapters`. Dan deleted it on purpose, so don't bring it back and don't use it as a draft.
3. **Commit and push when Dan asks.** The repo is private, and it stays private.
4. **Never edit what the build makes:** `exercises/`, `solutions/`, `dist/` and `runner/list.json`.
5. **A claim about a real product, company or incident needs a source** that you opened that day, and a link beside it. "I read it somewhere" isn't one, and neither is another agent's report.
6. **No story.** No characters, no made-up world. Plain engineering, with real names for things.
7. **A chapter is finished when** the build passes, the browser run passes, you've looked at the page on a phone and in the dark, and fresh readers have read it. Not before.
