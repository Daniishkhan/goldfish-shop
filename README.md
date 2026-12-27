# Agent Runtimes from Scratch

A guide to getting hired as a senior AI engineer, in Python. It teaches in the same way as *A Harness for a Goldfish* ([rusticgoldfish.quest](https://rusticgoldfish.quest)), without the story, and it's about the small set of primitives underneath agent runtimes and workflow engines such as LangGraph and Temporal. You build each one by hand, and then meet the real thing.

**Where it stands, 27 December 2026:** all sixty chapters are written, and the site and the exercise runner work. Chapter 39 has been rebuilt in a deeper shape, as the model for the others: the pattern, how it breaks, when to reach for it, code to review, and what an interviewer pushes on. It's waiting for Dan's review, and the other 59 stay as they are until then. The title is a working one.

## Read in this order

1. [PLAN.md](PLAN.md): what this is, the steps, and what's done
2. [STYLE.md](STYLE.md): how it's written, and the shape of a chapter
3. [CURRICULUM.md](CURRICULUM.md): all sixty chapters, one by one
4. [AGENTS.md](AGENTS.md): the short version of the rules, for Claude Code and other tools. `/write-chapter 48` and `/review-chapter 48` are its two skills

## Things to type

You need [uv](https://docs.astral.sh/uv/), and [Node](https://nodejs.org/) for the site. In this folder:

| | |
| --- | --- |
| `node book/build.mjs serve` | The book, at <http://localhost:4180>. Every program is run and checked first |
| `node book/build.mjs serve --sample` | A sample chapter, with every part of a page on it |
| `uv run python tools/check.py` | Does the plan hang together? 60 chapters, every field, every sum, every link |
| `uv run python tools/sums.py 17` | How chapter 17's surprising number is worked out |
| `uv sync --group frameworks` | The real LangGraph and Temporal, with pinned versions |
| `uv run python tools/check_runner.py` | Does the exercise runner work? Every command, every exercise and every answer |

## Doing the exercises

There are at least three for each chapter, and five for chapter 39.

| | |
| --- | --- |
| `uv run goldfish` | Your next exercise. Change the file that it names, save it, and type this again. When it's right, you're given the next one |
| `uv run goldfish 5.2` | Exercise 5.2, whenever you like |
| `uv run goldfish hint 5.2` | A hint |
| `uv run goldfish answer 5.2` | Where to find an answer |
| `uv run goldfish list` | All of them, and how far you've got |

`ok` means that a check has passed. `not yet` shows what you got, and what was wanted. Your place is kept in `progress.txt`, so delete that to start again. To get one exercise back as it was, use `git checkout` with the file's name.

The web page keeps its own ticks, in the browser, so the two don't know about each other.

## What's in here

| | |
| --- | --- |
| [book/](book/README.md) | Chapter sources, and the build that makes the site. The [chapter template](book/chapter-template.md) is here |
| [exercises/](exercises/README.md), [solutions/](solutions/README.md) | At least three for each chapter, made by the build |
| `runner/` | The helper behind `uv run goldfish` |
| [capstone/tiny_shop/](capstone/tiny_shop/README.md) | A durable coding-agent runtime, built four ways |
| [research/](research/) | What postings, interviews and current docs say |
| [jobs/](jobs/README.md) | Teams to apply to. The tracker itself is private, and git ignores it |
| [content/x/](content/x/README.md) | Posts taken from finished chapters |
| `tools/` | The sums, the checks, and a chapter as a reader sees it |
| `.claude/` | Rules, skills and four kinds of reader, so that every chapter comes out in the same style |

Nothing here is pushed anywhere.
