# Plan: Agent Runtimes from Scratch

## What it's for

The reader is a working engineer who starts near zero in AI, and ends up able to pass a senior AI engineer's interviews. They have five or six hours a day, so depth matters more than a short read.

The job is most likely at a large company with a great deal of data, which is putting language models to work on it. In [the 38 postings we read](research/postings-and-interviews.md), teams in the Gulf lean towards retrieval, access control, human approval and shipping. Teams elsewhere lean towards harnesses, context and durable execution. The book covers both.

The spine is **the small set of ideas underneath frameworks like LangGraph and Temporal**. Few postings name those two, but many ask for what's underneath: state, queues, recovery, checks. The reader builds each one by hand in Python, and then meets it in the real framework.

The problem is always the same one: jobs that last for days, need an approval on Thursday, and must survive a restart.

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

`tiny-shop` is a durable, multi-model **coding-agent runtime** in about 1,000 lines of Python, made from the book's own pieces: a workspace, approval tiers, a verifier loop, checkpoints and replay. It runs in a container, with a pipeline and one real deployment. The same agent is then built on real LangGraph, on real Temporal, and as the hybrid from chapter 38. A report compares the four on evals and cost. Nothing of it exists yet.

## Build order

The reader goes from 1 to 60. The writing doesn't have to. Dan says which chapter comes next, and this is the order that the plan suggests:

| Wave | Chapters | Why then |
| --- | --- | --- |
| 1 | 7–22, 44 | The gateway and the harness: what most teams need first. [Evals may join it](CURRICULUM.md#questions-for-dan) |
| 2 | 23–38 | The two schools |
| 3 | 46–52, then the capstone | Evals, and the thing to show people |
| 4 | 1–6, 40–43, 45, 53–60 | The rest |

A chapter often leans on one that isn't written yet. Until it is, its entry in CURRICULUM.md stands in for it, and the words that it will explain can go in `book/glossary.txt` already.

## Steps

- [x] **1. The style guide, the curriculum and the research.** Agreed 26 December 2026.
- [x] **2. The site, the build and the exercise runner.** How they work is in [book/README.md](book/README.md).
- [x] **3. The model chapter.** Chapter 39, approved 27 December 2026. The 59 others from before that were deleted the same day, because they explained how things work and stopped there. They're in git, under the tag `all-60-chapters`.
- [ ] **4. The other chapters,** each written fresh with `/write-chapter`.
- [ ] **5. The capstone, the Rosetta page, the Shelf page and an interview kit.**

## How we'll know it works

- The build has no problems to report, and there are no dead links.
- Every solution passes the runner, and every unsolved exercise fails in the way it was meant to.
- Every program in a page is run without a browser window and compared with its "It prints".
- The LangGraph and Temporal chapters run against the real libraries, with versions pinned and printed on the page.
- Pages are looked at in light, dark, phone width, keyboard only, and with the largest text.
- Dan does the exercises cold. Anything that needed the answer is rewritten.
- `tools/check.py` passes: every chapter, every field filled in, every sum worked out by `tools/sums.py`.
