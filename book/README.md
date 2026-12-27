# book/

Everything the book is made from. The build turns it into three things: the site in `dist/`, the files in `exercises/` and `solutions/`, and the runner's list, `runner/list.json`. Those are never edited by hand.

You need [uv](https://docs.astral.sh/uv/) and [Node](https://nodejs.org/), and nothing from npm.

| Type this, in the folder above | And you get |
| --- | --- |
| `node book/build.mjs serve` | The book at <http://localhost:4180>. Build, check and show, in one go |
| `node book/build.mjs` | The same without the server. `dist/index.html` opens by itself |
| `node book/build.mjs browser 39` | And every program and slider of chapter 39, run in Chrome without a window. Without a number, the whole book |
| `node tools/look.mjs 39` | Pictures of chapter 39 in light and dark, on a desktop and on a phone, and a list of what runs off the edge or can't be reached from the keyboard |
| `--sample` after any `build.mjs` command | The sample chapter, with every part of a page on it. It goes in `dist-sample/` |

## To write a chapter

With Claude Code, type `/write-chapter 48`. It works through the same steps as you would by hand, and they're written down in [.claude/skills/write-chapter/SKILL.md](../.claude/skills/write-chapter/SKILL.md):

1. Fill in the [design sheet](../.claude/skills/write-chapter/design-sheet.md). It's where a chapter is won or lost.
2. Copy [chapter-template.md](chapter-template.md) to `chapters/48.md`. The title has to be the one in [CURRICULUM.md](../CURRICULUM.md), so change it there first.
3. Put its exercises in `exercises/48.txt`, and wrong answers to them in `exercises/48_tries.py`. [Chapter 39's](exercises/39.txt) show the shape.
4. Its words are in `glossary.txt` already. Make them better if you can: `chapter|name|what it means|how it appears in the text`.
5. Build, look at the page, and have it read: `/review-chapter 48`.

While a chapter has a line that says `!draft`, the build lists what's still missing and doesn't fail over it.

### What you can write

| Type this | And you get |
| --- | --- |
| `!needs worker, heartbeat` | The words at the door, two to four, each from an earlier chapter. Chapter 1 has none |
| `?> A question` | A box that stops the reader |
| `!figure sql_leases` | A drawing from `build/figures/` |
| `!play lease` | Sliders from `web/play/39.js` |
| `[words](ch:26)` | A link to chapter 26. Until that's written, it's only the words |
| ` ```python ` | A program that runs in the page and in the build. "It prints:" and a ` ```text ` block come after it |
| ` ```python fails ` | One that goes wrong on purpose. The ` ```text ` ends with the error's last line |
| ` ```python local ` | One that needs the real thing, so the reader runs it on their own machine |
| ` ```python skip ` | Shown, and not run |
| ` ```text ` by itself | Anything else to show as it is: a prompt, a log, a request |
| `#~ ` in front of a line of code | A line that's run, and not shown. These come first in a program |
| `::: answers` to `:::` | Text behind a reveal |
| `!exercises` | The exercises, from `exercises/48.txt`, under their own heading |

And the parts that make it a chapter. Each ends with a `:::` on a line of its own:

| Type this | And you get |
| --- | --- |
| `::: pattern the lease` | The card. Five lines, in this order: *The problem*, *The idea*, *Think of it when*, *You don't need it when*, *You've met it as* |
| `::: pick A table \| A managed queue \| No queue` | Situations to choose for. Each is `?? the situation`, then `= A table`, then why |
| `::: wild langgraph 1.3.6, checked 27 December 2026` | The "In the wild" box, with its stamp |
| `::: review 4 worker.py` | Exercise 4's unsolved code, to click on. Each finding is `@ must`, `@ later` or `@ fine`, then a few words from its first line in backticks (and `to` a few from its last), then `\| the title`, then why it matters |
| `::: interview "The question"` | Follow-ups that open one by one. Each is `?? the follow-up`, a `Checking: ` line, the answer, and maybe a `Weaker: ` line |

### Drawings

A drawing is an entry in `build/figures/ch48.mjs`, for chapter 48. Make that file, with `ch39.mjs` as the example. It's found by itself.

An entry looks like this: `job_states: fig(720, 322, alt, caption, body)`. 720 is the usual width. `alt` says everything that's in the picture, for those who can't see it, and `caption` says what to take from it. A phone shows the left two thirds and has to scroll for the rest, so **put the point on the left.** The body is made of these:

| Write | And you get |
| --- | --- |
| `box(286, 130, 140, 62, 'running\|lent to a worker', 'start')` | A box: left, top, width, height, then the words. The first line is bold, and each `\|` starts a smaller one. `'start'` is orange, for what's new or costs you, and `'pool'` is teal, for what's saved. Leave it out for a plain one |
| `arrow('M156 150H280')` | An arrow along an SVG path. Leave 4 to 6 between its ends and the boxes |
| `T(218, 141, 'claim', 'small', 'middle')` | Words: where, what, `'strong'`, `'small'` or `'code'`, and then `'middle'` or `'end'` if they aren't to start there |
| `<path class="divide" d="M20 128H700"/>` | A line between two halves |

### Sliders

Something to play with is an entry in `web/play/48.js`, for chapter 48: `report(el) { panel(el, html, (v, out, say) => { … }) }`. The function runs at the start and after every change.

| Write | And you get |
| --- | --- |
| `range('job', 'Reading the file takes', 10, 120, 45, 5)` | A slider: its name, its label, from, to, where it starts, and the step |
| `tickbox('renew', 'Workers renew while they read')` | A box to tick. A third argument, `true`, ticks it |
| `v.job`, `v.renew` | What they're set to |
| `out('job', '45s')` | Writes that beside the label |
| `say('Paid for 3 times.')` | Writes that underneath. The HTML needs a `<p class="say" role="status"></p>` for it |
| `<div class="bars">`, `<div class="dots">`, `<svg class="chart">` | Bars with their labels, a grid of squares, and a chart. Their colours come from the stylesheet |

`report` is the shortest one to copy, and `lease` is one with a chart. **Keep the sum in a function of its own, above `PLAY`,** the way `lease` uses `leaseRun`. Then you can run it in Node and compare it with the chapter's Python over a few hundred settings. `node book/build.mjs browser 39` moves every slider from one end to the other and looks for numbers that aren't numbers.

### Exercise files

The first line of an exercise is `@ number 5m | Title`, and the kinds are `number`, `bug`, `fill` and `build`. `@ number local 5m | Title` is one that needs a real library. In its program, a line that starts with `-|` is only in the unsolved version, and one with `+|` only in the answer. `//////` is where the checks begin.

`uv run python tools/try_answers.py 39` runs every wrong answer in `exercises/39_tries.py`, and says which ones get past the checks. How to write that file is at the top of [the tool](../tools/try_answers.py).

## What the build checks

- Every program is run, and has to print exactly what the page says it prints.
- Every answer passes. Every unsolved exercise fails, and says `not yet`.
- Every finished chapter has all its parts, and four to six exercises that rise.
- No program shows more than 24 lines, and no line of code is longer than 64 characters (60 in the code to review).
- Words that [STYLE.md](../STYLE.md) rules out aren't there, and definitions don't lean on abstract words.
- "In the wild" has a date, and the same versions as `pyproject.toml`.
- Every link leads somewhere, and no markup is left over.

What it can't check is whether the chapter is any good. That's what the [four readers](../.claude/skills/review-chapter/SKILL.md) are for.

After a new chapter, `uv run python tools/check_runner.py` puts its exercises and answers through the runner as well. `uv run python tools/page_text.py 39` prints a chapter the way a reader sees it, without markup or hidden code. It leaves out the hints and answers to the exercises, so that whoever tries them does it cold. Add `--answers` to see them.

If anything's wrong, the build says what, and leaves the exercise files alone. It also never writes over an exercise that you've been working in, unless you add `--fresh`.

## What's in here

| | |
| --- | --- |
| `chapters/`, `exercises/`, `glossary.txt` | The words |
| `code/` | Python that chapters share: `check`, and `fake_model.py`, a model that follows a script |
| `build.mjs`, `build/` | The build. Drawings are in `build/figures/`, and the parts of a chapter and its rules in `build/shape.mjs` |
| `web/` | Styles, fonts, and the scripts in the page. Things to play with are in `web/play/`, a file for each chapter |
| `sample/` | A small book for testing the build. None of it is in the real one |

## Where Python runs

Programs in the page run in the reader's browser, with [Pyodide](https://pyodide.org/) 314.0.8, which is Python 3.14. The first Run fetches it from cdn.jsdelivr.net, about 6 MB. After that the browser usually has it. Without the internet, everything but Run still works. What the reader types isn't sent anywhere.

A program marked `python local` needs the real LangGraph, or real concurrency. The page shows it, and says which version it was run with, and the reader runs it on their own machine.

The fonts are under the SIL Open Font License, and their licences are beside them.
