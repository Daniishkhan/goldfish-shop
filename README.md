# The Goldfish Opens a Shop

A guide to getting hired as a senior AI engineer, in Python. It's the sibling of *A Harness for a Goldfish* ([rusticgoldfish.quest](https://rusticgoldfish.quest)), and it's about the small set of primitives underneath agent runtimes and workflow engines such as LangGraph and Temporal. You build each one by hand, and then meet the real thing.

**Where it stands:** the plan, the style guide and the curriculum are agreed, and the site builds. There are no chapters or exercises yet. The exercise runner comes next, and then three pilot chapters.

## Read in this order

1. [PLAN.md](PLAN.md): what this is, the steps, and what's done
2. [STYLE.md](STYLE.md): how it's written, who's in it, and the shape of a chapter
3. [CURRICULUM.md](CURRICULUM.md): all sixty chapters, one by one

## Things to type

You need [uv](https://docs.astral.sh/uv/), and [Node](https://nodejs.org/) for the site. In this folder:

| | |
| --- | --- |
| `node book/build.mjs serve` | The book, at <http://localhost:4180>. Every program is run and checked first |
| `node book/build.mjs serve --sample` | A sample chapter, with every part of a page on it |
| `uv run python tools/check.py` | Does the plan hang together? 60 chapters, every field, every sum, every link |
| `uv run python tools/sums.py 17` | How chapter 17's surprising number is worked out |
| `uv sync --group frameworks` | The real LangGraph and Temporal, with pinned versions |
| `uv run goldfish` | Your next exercise. For now, it only says that there aren't any |

Once the runner is written, `uv run goldfish` will also take `1.1`, `hint 1.1`, `answer 1.1` and `list`, like the Rust one.

## What's in here

| | |
| --- | --- |
| [book/](book/README.md) | Chapter sources, and the build that makes the site. The [chapter template](book/chapter-template.md) is here |
| [exercises/](exercises/README.md), [solutions/](solutions/README.md) | Three for each chapter, made by the build |
| `runner/` | The helper behind `uv run goldfish` |
| [capstone/tiny_shop/](capstone/tiny_shop/README.md) | A durable coding-agent runtime, built four ways |
| [research/](research/) | What postings, interviews and current docs say |
| [jobs/](jobs/README.md) | Teams to apply to. The tracker itself is private, and git ignores it |
| [content/x/](content/x/README.md) | Posts taken from finished chapters |
| `tools/` | The sums, and the check |

Nothing here is pushed anywhere.
