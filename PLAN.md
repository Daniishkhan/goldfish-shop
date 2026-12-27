# Plan: Agent Runtimes from Scratch

A Python guide to getting hired as a senior AI engineer. It's the sibling of *A Harness for a Goldfish* ([rusticgoldfish.quest](https://rusticgoldfish.quest), 50 chapters, 150 exercises, Rust), and it keeps the same way of teaching, the same look and the same flow. It doesn't keep the story.

This file merges two plans from 26 December 2026: the short one that was already in this folder, and the longer one with the full curriculum. [Where the two disagreed](#where-the-two-plans-disagreed) says what was decided.

## What it's for

The reader starts near zero and ends up able to pass a senior AI engineer's interviews, with work to show for it. The first target is teams in the Gulf (Abu Dhabi, Dubai, Riyadh) that offer relocation and visa sponsorship. AI-native startups and big tech are the second.

The two want overlapping things, but not the same ones. In [the 38 postings we read](research/postings-and-interviews.md), the Gulf leans towards retrieval, access control, human approval and shipping. Teams elsewhere lean towards harnesses, context and durable execution. The book covers both, and only 3 of the 23 Gulf postings said that they help with relocation or a visa.

The spine is **the small set of primitives underneath frameworks like LangGraph and Temporal**. Few postings name those two, but many ask for what's underneath: state, queues, recovery, checks. The reader makes each primitive by hand in Python, and then meets it in the real framework.

The problem is always the same one: jobs that last for days, need an approval on Thursday, and must survive a restart.

## Four pillars

1. **The book and `tiny-shop`.** The parts with the most leverage are built first, in [waves](#build-order).
2. **Applications, from week 2.** 5 to 8 good ones a week, each with a direct note to the hiring manager. They lead with the Rust book, which is the best item on the CV, while this one grows. See [jobs/](jobs/README.md).
3. **Building in public on X.** Two or three technical posts a week, taken from finished chapters: a primitive in 40 lines, a sum that surprises, a trade-off measured. See [content/x/](content/x/README.md).
4. **Local first.** Everything lives in this repo, and nothing is pushed until Dan says so. `goldfish-exercises` and the live Rust book aren't touched.

There's no deadline. What makes the book end is a fixed list of chapters, and a pilot before scaling.

## The rules

They're in [STYLE.md](STYLE.md): ten for teaching, then voice, flow, definitions, the shape of a chapter, exercises and facts. The Rosetta page and the Shelf page come at the end.

## The curriculum

Sixty chapters in nine parts. Each one is described in [CURRICULUM.md](CURRICULUM.md).

| Part | Chapters | |
| --- | --- | --- |
| 1. Foundations | 1–6 | What the pieces are, and the Python you need |
| 2. One call | 7–12 | Everything about asking a model once |
| 3. The harness | 13–22 | The loop, checks, tools, context, retrieval, permissions |
| 4. Primitives I: the graph | 23–29 | The LangGraph school |
| 5. Primitives II: durable execution | 30–38 | The Temporal school |
| 6. Many jobs at once | 39–45 | Queues, limits, streams, traces, releases |
| 7. Evals | 46–52 | Finding out whether it works |
| 8. Changing the model | 53–54 | Fine-tuning and distillation |
| 9. The interview | 55–60 | Rounds, designs, coding, stories |

Parts 4 and 5 are the heart.

### Capstone

`tiny-shop` is a durable, multi-model **coding-agent runtime** in about 1,000 lines of Python, made from the book's own primitives: a workspace, approval tiers, a verifier loop, checkpoints and replay. It runs in a container, with a pipeline and one real deployment. The same agent is then built on real LangGraph, on real Temporal, and as the hybrid from chapter 38. A report compares the four on evals and cost. See [capstone/tiny_shop/](capstone/tiny_shop/README.md).

## Build order

The reader goes from 1 to 60. The writing doesn't.

| Wave | Chapters | Why then |
| --- | --- | --- |
| Pilot | 1, 17, 30 | Settles the voice and the look, on one easy, one middling and one hard chapter |
| 1 | 7–12, 13–22, 44 | The gateway and the harness: what most teams need first. [Evals may join it](CURRICULUM.md#questions-for-dan) |
| 2 | 23–38 | The two schools |
| 3 | 46–52, then the capstone | Evals, and the thing to show people |
| 4 | 2–6, 39–43, 45, 53–60 | The rest |

A chapter written early mustn't lean on a word from a chapter that isn't written yet. Until that chapter exists, its line in CURRICULUM.md stands in for it.

## Steps

- [x] **1. New home.** This repo, local only.
- [x] **2. STYLE.md.** Agreed 26 December 2026.
- [x] **3. CURRICULUM.md.** Written after reading current postings, interview accounts and docs (see [research/](research/)). Agreed 26 December 2026. Its four questions for Dan are still open, and don't hold anything up.

- [x] **4. Site and build.** Adapted from the Rust book's own generator. One source makes the site, the exercise files and the runner's list. Pure-Python programs run in the page with Pyodide and a fake model. Real concurrency, real LangGraph, real Temporal and the capstone run locally with `uv`. `node book/build.mjs serve` shows it at `localhost`, and `dist/` opens without a server. How it works is in [book/README.md](book/README.md).
- [x] **5. Exercise runner.** A Python port of the Rust one: `uv run goldfish`, with `hint`, `answer` and `list`, and your place in `progress.txt`. `tools/check_runner.py` checks it, and puts every exercise and every answer through it.
- [ ] **6. Pilot.** Chapters 1, 17 and 30, complete with drawings, a widget, exercises and answers. *Dan reviews voice and look.* **First review, 26 December 2026: cut the island, the cast and the running story completely, and keep the way of teaching.** All three are rewritten in plain engineering terms, with the style guide, the curriculum and the site to match.
- [x] **7. The waves.** All sixty chapters are written.
- [ ] **7b. A deeper shape.** *Dan reviews chapter 39 first.* **Second review, 27 December 2026: the chapters explain how a thing works, and that isn't enough for a senior role.** They have to say what the pattern is, when to reach for it, where it breaks and what an interviewer pushes on, with code to read, longer exercises, and definitions in simple words. Chapter 39 is the first one, and the rules and skills in `.claude/` carry its shape to the others. Nothing else changes until Dan has read it.
- [ ] **8. Capstone, Rosetta page, Shelf page, interview kit.**

## How we'll know it works

- The build has no warnings, and there are no dead links or anchors.
- Every solution passes the runner, and every unsolved exercise fails in the way it was meant to.
- Every program in a page is run without a browser window and compared with its "It prints".
- The LangGraph and Temporal chapters run against the real libraries, with versions pinned and printed on the page.
- Pages are looked at in light, dark, phone width, keyboard only, and with the largest text.
- Dan does each part's exercises cold. Anything that needed the answer is rewritten.
- `tools/check.py` passes: 60 chapters, every field filled in, every sum worked out by `tools/sums.py`.

## Where the two plans disagreed

| | Already here | Pasted | Now |
| --- | --- | --- | --- |
| Who it's for | The Gulf, with sponsorship | AI-native startups, big tech | The Gulf first, the others second |
| Time | No deadline | 3 months or more | No deadline |
| Applications start | Week 2 | About week 6 | Week 2 |
| Order of writing | Waves | Parts 1, 2, 3, 4, 5, 7, 6, 9, 8 | Waves |
| Chapter detail, shelf, checks | Short | Full | Full |
| Posts on X | Yes | Not mentioned | Yes |
| Voice | The Rust book's tone | The Rust book's world and cast | Plain engineering, after the pilot |
