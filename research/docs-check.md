# What the docs say now

Checked on 26 December 2026, before the curriculum was written. Everything here goes out of date, so check it again when a chapter is written, and stamp the page.

| Package | Version | Released |
| --- | --- | --- |
| langgraph | 1.3.6 | 22 December 2026 |
| langgraph-checkpoint-sqlite | 3.2.0 | 10 December 2026 |
| temporalio | 1.38.0 | 9 December 2026 |
| mcp | 2.4.1 | 23 December 2026 |
| pydantic | 2.14.4 | 19 November 2026 |
| anthropic | 2.25.0 | 22 December 2026 |
| openai | 3.76.1 | 23 December 2026 |

## What changed the plan

| The plan said | The docs say | So |
| --- | --- | --- |
| Ch. 11: thinking budgets | Fixed budgets are [deprecated on the Claude API](https://platform.claude.com/docs/en/build-with-claude/extended-thinking). The model decides for each request, and you steer it with [effort](https://platform.claude.com/docs/en/build-with-claude/thinking/adaptive). | Chapter 11 is about effort against waiting. Budgets are history, worth a line. |
| Ch. 17: a timestamp "quietly doubles the bill" | Cache writes cost 1.25 times the input price. Reads cost 0.1, and [0.05 or 0.025 on newer models](https://platform.claude.com/docs/en/build-with-claude/prompt-caching). | It's far worse than double. On a 40-step job it's about 9 times (`tools/sums.py 17`). |
| Ch. 17: the tool list must not change | Still true of the list itself. But [instructions and tool changes can be sent in the middle](https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages) of a conversation, and the cache survives. Tool changes are in beta. | Chapter 17 teaches the rule, and then this way round it. |
| Ch. 16: MCP | The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) has no handshake and no sessions. Lists carry a time to live. Tasks are now an extension. | The small server in chapter 16 is stateless from the start. |
| Ch. 37: versioning by patching | Temporal says to [prefer Worker Versioning](https://docs.temporal.io/production-deployment/worker-deployments/worker-versioning) for most teams, with jobs pinned to a build. Patching is for jobs that outlive one. | Chapter 37 teaches both, in that order. The exercise is still `patched`, because it's the one that shows how replay works. |
| Ch. 38: the hybrid, put together by hand | There's a [LangGraph plugin for Temporal](https://docs.temporal.io/develop/python/integrations/langgraph). Each node runs in an activity or in the workflow. | Build it by hand first, and then show the plugin. |
| Ch. 42: streaming out of a durable run | The Python SDK has Workflow Streams (`temporalio.contrib.workflow_streams`). | Named in "In the wild". |

## Facts the chapters lean on

- **LangGraph, interrupts.** On resume, [the whole node runs again from the top](https://docs.langchain.com/oss/python/langgraph/interrupts), and not from the line with `interrupt`. Tried on 1.3.6: a node with three interrupts ran four times.
- **LangGraph, checkpoints.** One at [each super-step](https://docs.langchain.com/oss/python/langgraph/checkpointers), and each node's writes are kept as it finishes. The durability modes are `exit`, `async` and `sync`. Tried on 1.3.6 with the in-memory saver, two parallel nodes, one of them failing. With 50 ms between them, the good one was never run again (60 tries). When both ended at the same moment, it *was* run again in 113 of 120 tries in `sync` and `async`, and in none of 60 in `exit` (corrected on 27 December 2026, while writing chapter 25: it varies a lot between runs, from 10% to 68% with `invoke`, and it happens in `exit` too. With `ainvoke`, neighbours that are still running are cancelled and run again. In `exit`, a neighbour that finished after the failure was lost every time). So "the neighbours' work is kept" is usual, and not a promise.
- **LangGraph, forks.** [`update_state`](https://docs.langchain.com/oss/python/langgraph/use-time-travel) adds a checkpoint, and doesn't roll the thread back. Tried on 1.3.6.
- **LangGraph since 1.2.** Run and idle timeouts for each async node. `DeltaChannel` saves only changes (beta).
- **Temporal, limits.** A history [stops at 51,200 events or 50 MB](https://docs.temporal.io/workflow-execution/limits), and warns at 10,240 or 10 MB. An activity makes [about 8](https://docs.temporal.io/guides/reliable-document-approvals).
- **Temporal, retries.** By default: [1 second, doubling, up to 100 seconds, for ever](https://docs.temporal.io/encyclopedia/retry-policies).
- **Temporal, queues.** [Priority and fairness](https://docs.temporal.io/develop/task-queue-priority-fairness) are built in. Fairness costs extra on Temporal Cloud.
- **OpenAI, caching.** Automatic, with explicit breakpoints on newer models. [The shortest prefix is 1,024 tokens](https://developers.openai.com/api/docs/guides/prompt-caching) on GPT-5.6 and later.

## Checked for the pilot

All on 26 December 2026.

- **Claude caching.** The order is tools, system, messages, and a change to the tools loses all of it. Writes cost 1.25 times the price for 5 minutes, and 2 times for an hour. The shortest prefix is 512 to 4,096 tokens, depending on the model. Tool changes in the middle are still in beta.
- **OpenAI caching.** On by default. For GPT-5.6 and later, a write costs 1.25 times the price, and lasts at least 30 minutes.
- **The same idea as Temporal's.** [Restate](https://docs.restate.dev/concepts/durable_execution) replays a journal. [DBOS](https://docs.dbos.dev/architecture) keeps each step's output in Postgres. [AWS Lambda's durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) run from the beginning, and skip what's done.
- **"Harness".** [Claude Code's docs](https://code.claude.com/docs/en/how-claude-code-works) and [OpenAI on Codex](https://openai.com/index/unlocking-the-codex-harness/) both use the word.

## Not checked yet

- Real Temporal hasn't been run. The package installs and imports, but it needs a local server, which is a separate download.
- Names in "In the wild" that aren't in the lists above, such as eval tools and gateways, are from general knowledge.
- Whether today's Pyodide runs everything that parts 1 to 4 need. The three pilot chapters all run in it.

## Added after the second cold read, 26 December 2026

- On Claude models with preserved thinking, changing `system`, `tools` or an earlier message fails a [prefix check](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks) when thinking blocks are sent back. Fable 5.2, Opus 5.6 and Sonnet 5.6 answer with a 400 error by default. Fable 5.1 and the 5.5 models may. The beta setting `prefix_mismatch_behavior` can drop the thinking instead. Chapters 18 (compaction) and 44 (switching models) need this too.
