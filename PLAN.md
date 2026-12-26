# Plan: a goldfish guide to getting hired as a senior AI engineer (final)

## Context

Dan built *A Harness for a Goldfish* (rusticgoldfish.quest, 50 chapters, 150 exercises, Rust). This sibling guide keeps the same tone, visuals and flow in Python, aimed at **senior AI engineer** roles—specifically targeting top companies in the Middle East offering relocation and visa sponsorship, with no artificial 3- or 6-month deadline.

The spine is **the small set of primitives underneath frameworks like LangGraph and Temporal**, built around putting **multi-model AI software into production** using the 80/20 principle. The reader builds each primitive by hand in Python, then meets it in the real framework.

## The 4-pillar ecosystem

1. **80/20 Expertise Build (Book + `tiny-shop` Capstone):** Build highest-leverage production waves first (multi-model gateway/routing, harness & verifiers, durable runtimes, evals & flywheel), then fill in the rest of the 60 chapters at an expertise-to-expertise pace.
2. **Middle East Job Pipeline (Live from Week 2):** Source and apply to top UAE (Abu Dhabi, Dubai) and Saudi Arabia (Riyadh) teams offering visa sponsorship (5–8 high-signal applications + direct hiring-manager outreach per week), leading with *A Harness for a Goldfish* while `goldfish-shop` grows in public.
3. **X (Twitter) Signal Magnet:** Publish 2–3 high-signal technical posts per week—40-line Python primitives, "a sum that surprises" charts, LangGraph vs. Temporal trade-offs, and multi-model routing benchmarks.
4. **Local-first Build:** Everything lives in `~/Desktop/goldfish-shop/`; `~/Desktop/goldfish-exercises` stays untouched.

## Teaching, exercise, and build rules

**Teaching rules**
1. **One world, one cast, one job.** Juno, Biscuit, the workshop on Gull Island—plus three structural roles (a regular customer/harbourmaster for external queries/signals/approvals, a thinker/helper fish in a clean bowl for routing & context isolation, and a strict counter checker for deterministic verifiers).
2. **Guess before you're told.** `[ask]` boxes stop the reader before revealing the answer.
3. **Idea first, name second.** Terms arrive in bold after the reader already has the idea.
4. **Recall at the door.** Chapters open with three earlier terms.
5. **Build it small, then name the big one.**
6. **A sum that surprises.** Numbers, not adjectives.
7. **Tables of cases.**
8. **Where the comparison stops.**
9. **Chapters lean on each other** and end on a question the next one answers.
10. **Short.** 7 to 9 minutes, short sentences, plain British words, one drawing and at most one interactive piece.

**Four additions for this book**
- **"In the wild"**: 2–3 lines naming the primitive in LangGraph, Temporal and others (version-stamped), plus at most one optional line for the canonical paper (~15–18 chapters).
- **"Say it out loud"**: two real interview questions with answers behind a reveal.
- **Rosetta page**: yours / LangGraph / Temporal / others.
- **Shelf page**: ~12–15 durable papers + 2–3 canonical engineering essays mapped to chapters.

## Curriculum: *The Goldfish Opens a Shop* (60 chapters, 9 parts, Python)

- **Part 1. The fish and the shop (6):** Ch. 1–6 (model/harness/runtime/eval, tokens, embeddings, attention, Python types/dataclasses, generators & async)
- **Part 2. One call (6):** Ch. 7–12 (requests/streaming, prompts as specs, structured output/repair, tools, reasoning models & thinking budgets, cost sums & caching)
- **Part 3. The harness (10):** Ch. 13–22 (agent loop, verifier in the loop, tool design, MCP & progressive disclosure, context I prefix stability, context II offloading/compaction/isolation, memory, retrieval I, retrieval II & metrics, seat belts/workspace/approval tiers/long tools)
- **Part 4. Primitives I: the graph — LangGraph school (7):** Ch. 23–29 (state/reducers, nodes/edges/cycles, super-steps/fan-out, checkpoints/resume, interrupts, time travel/subgraphs, mapping to LangGraph)
- **Part 5. Primitives II: durable execution — Temporal school (9):** Ch. 30–38 (event history/replay, determinism, retries/idempotency, timeouts/heartbeats/cancelling, durable timers, signals/queries/updates, sagas/compensation, continue-as-new/versioning, mapping to Temporal + hybrid architecture)
- **Part 6. The workshop: many jobs at once (7):** Ch. 39–45 (queues/leases, multi-agent child runs, limits/back-pressure/fairness, streaming out of durable runs, traces/percentiles/cost per success, multi-model gateway/routing/fallback/hedging, releases/rollbacks/tenants)
- **Part 7. Is it any good? (7):** Ch. 46–52 (tasks/graders, noise/sample size, calibrated model judges, retrieval/agent evals, error analysis, production flywheel, CI/shadow/A-B)
- **Part 8. Changing the fish (2):** Ch. 53–54 (prompt vs. retrieval vs. fine-tune & LoRA; distillation, synthetic data, verifier-based training)
- **Part 9. The interview (6):** Ch. 55–60 (loop map, design method, worked designs I, worked designs II incl. coding-agent runtime, 40-min coding rounds, take-homes/stories/CV/portfolio)

**Capstone:** `tiny-shop`, a ~1,000-line durable multi-model coding-agent runtime built from the book's primitives, ported to real LangGraph, real Temporal, and the hybrid pattern, with an eval and cost report comparing them.

## Execution steps

1. **New home (done).** `~/Desktop/goldfish-shop/`, local git repo, basic scaffold.
2. **Write `STYLE.md`** — rules, cast, Gull Island failure twists, word list, chapter template.
3. **Write `CURRICULUM.md`** — 60-chapter table grounded in ~25 live Middle East Senior AI Engineer postings and current LangGraph/Temporal/provider docs.
4. **Site and build** — Pyodide + pretend fish for pure-Python chapters (Parts 1–4); local `uv` for real async, LangGraph, Temporal, and capstone.
5. **Exercise runner** — Python (`uv`) port of `goldfish-exercises/src/main.rs`.
6. **Pilot chapters** — Ch. 1, 17, 30.
7. **80/20 wave build** — Wave 1 (multi-model gateway + harness) → Wave 2 (Parts 4–5) → Wave 3 (Part 7 + capstone) → Wave 4 (remaining chapters).
8. **Capstone, Rosetta page, Shelf page, interview kit.**
