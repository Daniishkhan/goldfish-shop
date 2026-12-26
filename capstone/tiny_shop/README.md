# tiny-shop

A durable, multi-model coding-agent runtime in about 1,000 lines of Python, made from the book's own primitives. It's the thing to show people.

It takes a job ("make this failing test pass"), works on it in a workspace of its own, asks before doing anything that can't be undone, and carries on after a crash.

## It grows with the book

| Piece | From chapters |
| --- | --- |
| The loop, and every way out of it | 13 |
| Checks: tests, types, a dry-run diff | 14 |
| A few well-shaped tools, and a workspace | 15, 22 |
| A stable prefix, files for long output, compaction | 17, 18 |
| Three tiers of approval | 22, 27 |
| Checkpoints, and going back | 26, 28 |
| Event history, replay, retries, timers | 30 to 34 |
| Queue, leases, helpers | 39, 40 |
| A stream that can be picked up again | 42 |
| Traces, and cost per success | 43 |
| More than one provider, with fallback | 11, 44 |
| A sandbox for the code it runs | 22 |
| A container, a pipeline, one real deployment | 45 |

## Four versions of one agent

| | The state lives in |
| --- | --- |
| `own` | the book's own primitives |
| `graph` | real LangGraph, with a checkpointer |
| `durable` | real Temporal, each step an activity |
| `hybrid` | Temporal outside, a light loop inside (chapter 38) |

All four take the same jobs and the same graders.

## Done means

- The worker is killed at a random moment in each run, and the job still finishes, with nothing done twice.
- A report compares the four on the same tasks: how many succeed (with an interval), cost per success, median and p95 time, what a crash costs, and lines of code.
- A stranger can clone it, run one command, and see it work with a fake model and no API key.

Nothing's written yet. It begins with wave 1.
