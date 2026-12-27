# Agent Runtimes from Scratch

A guide to getting hired as a senior AI engineer, in Python. It's about the small set of ideas underneath agent runtimes and workflow engines such as LangGraph and Temporal. You build each one by hand until it breaks, meet the real thing, review a colleague's version of it, and practise what you'd say in the interview.

**Where it stands, 27 December 2026:** all sixty chapters are written, with their exercises, and so are the site and the exercise runner. [Chapter 39](book/chapters/39.md) was the model for the others. Temporal's server was never run for the book: those chapters rest on its documentation, its code, and its own replayer. The capstone isn't built, and the title is a working one.

## Things to type

You need [uv](https://docs.astral.sh/uv/), and [Node](https://nodejs.org/) for the site. In this folder:

| | |
| --- | --- |
| `node book/build.mjs serve` | The book, at <http://localhost:4180>. Every program is run and checked first |
| `node book/build.mjs serve --sample` | A sample chapter, with every part of a page on it |
| `uv run python tools/check.py` | Does the plan hang together? Every chapter, every field, every sum, every link |
| `uv run python tools/sums.py 39` | How chapter 39's numbers are worked out |
| `uv sync --group frameworks` | The real LangGraph and Temporal, with pinned versions |
| `uv run python tools/check_runner.py` | Does the exercise runner work? Every command, every exercise and every answer |

## Changing a chapter

In Claude Code, `/write-chapter 48` writes a chapter again from the research on, and `/review-chapter 48` has it read by four fresh readers. Other tools and people can follow the same steps, which are in [.claude/skills/](.claude/skills/write-chapter/SKILL.md). The short version of the rules is in [AGENTS.md](AGENTS.md).

## Doing the exercises

There are five or six for each chapter.

| | |
| --- | --- |
| `uv run goldfish` | Your next exercise. Change the file that it names, save it, and type this again. When it's right, you're given the next one |
| `uv run goldfish 39.2` | Exercise 39.2, whenever you like |
| `uv run goldfish hint 39.2` | A hint |
| `uv run goldfish answer 39.2` | Where to find an answer |
| `uv run goldfish list` | All of them, and how far you've got |

`ok` means that a check has passed. `not yet` shows what you got, and what was wanted. Your place is kept in `progress.txt`, so delete that to start again. To get one exercise back as it was, use `git checkout` with the file's name.

The web page keeps its own ticks, in the browser, so the two don't know about each other.

## What's in here

| | |
| --- | --- |
| [STYLE.md](STYLE.md) | How the book is written, and the shape of a chapter |
| [CURRICULUM.md](CURRICULUM.md) | All sixty chapters, one by one |
| [PLAN.md](PLAN.md) | Who it's for, and what's left |
| [book/](book/README.md) | Chapter sources, and the build that makes the site. The [chapter template](book/chapter-template.md) is here |
| [exercises/](exercises/README.md), [solutions/](solutions/README.md) | Made by the build |
| `runner/` | The helper behind `uv run goldfish` |
| `tools/` | The sums, the checks, and a chapter as a reader sees it |
| [research/](research/) | What postings, interviews and current docs say |
| `.claude/` | Rules, skills and four kinds of reader, so that every chapter comes out in the same style |

An earlier version of all sixty chapters is in git, under the tag `all-60-chapters`. To look at one:

```bash
git show all-60-chapters:book/chapters/30.md
```
