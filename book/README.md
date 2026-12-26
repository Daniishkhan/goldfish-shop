# book/

Everything the book is made from. The build turns it into three things: the site in `dist/`, the files in `exercises/` and `solutions/`, and the runner's list, `runner/list.json`. Nobody edits those by hand.

You need [uv](https://docs.astral.sh/uv/) and [Node](https://nodejs.org/), and nothing from npm.

| Type this, in the folder above | And you get |
| --- | --- |
| `node book/build.mjs serve` | The book at <http://localhost:4180>. Build, check and show, in one go |
| `node book/build.mjs` | The same without the server. `dist/index.html` opens by itself |
| `node book/build.mjs browser` | And every program in the pages, run in Chrome without a window |
| `--sample` after any of these | The sample chapter, with every part of a page on it. It goes in `dist-sample/` |

## To write a chapter

1. Start from [chapter-template.md](chapter-template.md), and save it as `chapters/07.md`. The title has to be the one in [CURRICULUM.md](../CURRICULUM.md).
2. Put its three exercises in `exercises/07.txt`. [The sample's](sample/exercises/03.txt) show the shape.
3. Add its new words to `glossary.txt`: `chapter|name|what it means|how it appears in the text`. Later chapters then recall them by themselves.
4. A line that says `!draft` lets a chapter off the rules until it's finished.

## What the build checks

- Every program is run, and has to print exactly what the page says it prints.
- Every answer passes. Every unsolved exercise fails, and says `not yet`.
- Every finished chapter has all the parts in [STYLE.md](../STYLE.md), and exercises that rise.
- "In the wild" has a date, and the same versions as `pyproject.toml`.
- Every link leads somewhere, and no markup is left over.

After a new chapter, `uv run python tools/check_runner.py` puts its exercises and answers through the runner as well.

If anything's wrong, the build says what, and leaves the exercise files alone. It also never writes over an exercise that you've been working in, unless you add `--fresh`.

## What's in here

| | |
| --- | --- |
| `chapters/`, `exercises/`, `glossary.txt` | The words. Three chapters so far: 1, 17 and 30 |
| `code/` | Python that chapters share: `check`, and `fake_model.py`, a model that follows a script |
| `build.mjs`, `build/` | The build. Drawings are in `build/figures.mjs` |
| `web/` | Styles, fonts, and the scripts in the page. Things to play with are in `web/play.js` |
| `sample/` | A small book for testing the build. None of it is in the real one |

## Where Python runs

Programs in the page run in the reader's browser, with [Pyodide](https://pyodide.org/) 314.0.8, which is Python 3.14. The first Run fetches it from cdn.jsdelivr.net, about 6 MB. After that the browser usually has it. Without the internet, everything but Run still works. What the reader types isn't sent anywhere.

A program marked `python local` needs the real LangGraph, or real concurrency. The page shows it, and says which version it was run with, and the reader runs it on their own machine.

The look and much of the build come from *A Harness for a Goldfish*. The fonts are under the SIL Open Font License, and their licences are beside them.
