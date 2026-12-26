# The Goldfish Opens a Shop

A sibling guide to *A Harness for a Goldfish* (rusticgoldfish.quest), written in Python and focused on the primitives underneath modern AI agent runtimes and durable workflow engines (LangGraph, Temporal, and hybrid production architectures).

## Start

You need [uv](https://docs.astral.sh/uv/). Then, in this folder:

```bash
uv run goldfish
```

It shows you the next exercise and the file that it's in. Open that file, change it, save it, and run `uv run goldfish` again.

## Commands

| Command | What it does |
| --- | --- |
| `uv run goldfish` | Your next unfinished exercise |
| `uv run goldfish 1.1` | Run a specific exercise |
| `uv run goldfish hint 1.1` | Show a hint |
| `uv run goldfish answer 1.1` | Show where to find a solution |
| `uv run goldfish list` | List all exercises and progress |

## Layout

- `PLAN.md` — full book, capstone, and career ecosystem plan
- `STYLE.md` — writing rules, cast, and chapter template *(Step 2)*
- `CURRICULUM.md` — 60-chapter map with scenes, primitives, sums, exercises, and papers *(Step 3)*
- `book/` — chapter sources and static site builder
- `exercises/` — editable exercise files (three per chapter)
- `solutions/` — reference answers
- `runner/` — Python port of the Rust exercise runner
- `capstone/tiny_shop/` — durable multi-model coding-agent runtime + LangGraph/Temporal ports
- `jobs/` — Middle East Senior AI Engineer target list and application tracker
- `content/x/` — build-in-public technical posts for X
