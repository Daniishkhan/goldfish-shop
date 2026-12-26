# Curriculum: *The Goldfish Opens a Shop*

Sixty chapters in nine parts. **This is a draft for Dan to change and sign off.** No chapter, site or runner is written until that's done.

How to read it:

- **Scene** opens the chapter. **Primitive** is what the reader builds.
- **Sum** is the one that surprises. Each is worked out in [tools/sums.py](tools/sums.py), so change it there first. Prices, speeds and success rates in them are examples, not measurements.
- **Exercises** rise: change a number, find the bug or fill it in, build it.
- **Out loud** is the two interview questions.
- **In the wild** was checked against the docs where [research/docs-check.md](research/docs-check.md) says so, and gets checked again, with versions, when the chapter is written.
- **Paper** is there only if a paper coined the thing or proved the number.

### Questions for Dan

The research turned up four things that are yours to decide. The draft works either way.

1. **Bring evals forward?** They're named in 30 of the 38 postings we read, second only to agents, but Part 7 is written in wave 3. Chapters 46 to 48 could move into wave 1.
2. **Are parts 4 and 5 the right size?** They're 16 chapters of 60. Durable execution or Temporal is named in 5 of 38 postings, and in none of the 23 from the Gulf. The *ideas* (state, queues, recovery) are asked for far more, and runtime teams elsewhere do want them. The draft keeps all 16, and leads with the ideas.
3. **Is shipping enough of a thread?** Cloud is in 20 of 38, containers in 15. The draft puts a container, a pipeline and one deployment into chapter 45 and the capstone. The other way is a chapter of its own, in place of another.
4. **Tench and the harbourmaster.** They're the only new characters. Do they belong on the island?

The voice and the cast are in [STYLE.md](STYLE.md). The order of writing is in [PLAN.md](PLAN.md#build-order), and it isn't this order.

## Part 1. The fish and the shop

### 1. The shop opens
*What an AI engineer builds: model, harness, runtime, eval.*
- **Scene:** Juno turns the sign on the door to OPEN. By ten there are eleven people on the quay, and each of them wants something that takes days.
- **Primitive:** The four pieces and who owns each. A job as a record with an id, a state and an owner.
- **Sum:** A fish who's right 99% of the time, on a 30-step job, finishes 74%. At 40 jobs a day, that's 10 unhappy customers before supper.
- **Exercises:** 1. Change how often she's right, until 90% of the jobs finish. 2. Fill in which piece (model, harness, runtime, eval) each complaint belongs to. 3. Build `next_state(job, event)` for a job that can be waiting, working, asleep or done.
- **Out loud:** What's the difference between a model, a harness and a runtime? Our agent works in the demo and fails in production: where do you look first?
- **In the wild:** LangGraph calls itself a runtime for agents, Temporal a platform for durable execution. Claude Code and Codex are harnesses.

### 2. One word at a time
*Tokens, probabilities, context and sampling.*
- **Scene:** Mr Pell asks for the same welcome sign twice, and gets two different signs. He'd like to know which one is the real one.
- **Primitive:** The loop that picks the next token: scores, softmax, temperature, a loaded die.
- **Sum:** If she's 99% sure of each word, a 100-word answer takes the likeliest road from start to finish only 37% of the time.
- **Exercises:** 1. Turn the temperature down until the sign stops changing. 2. Find the bug in a softmax that adds up to more than one. 3. Build top-p sampling.
- **Out loud:** Does temperature 0 give the same answer every time? What fills a context window, and what happens when it's full?
- **In the wild:** Sampling settings differ from one provider to the next, and some newer models refuse them. The gateway in chapter 44 has to know.

### 3. A map of what things mean
*Embeddings: meaning as a place on a map.*
- **Scene:** Otto files the shop's letters by first letter, so "boat" is next to "boiler" and miles from "ferry". Juno pins them on a map instead.
- **Primitive:** Vectors, the dot product, cosine similarity, nearest neighbour by looking at every one.
- **Sum:** Take two directions at random on a map with 1,000 dimensions: 99.8% of the time they're within 0.1 of a right angle, measured by cosine. Nearly everything is unrelated to nearly everything.
- **Exercises:** 1. Move one letter on the map until it's nearest to "ferry". 2. Find the bug: the longest letter always wins, because nobody divided by the length. 3. Build `nearest(query, notes, k)`.
- **Out loud:** Why cosine, and not distance? You change your embedding model: what has to happen to the index?
- **In the wild:** pgvector, FAISS, and the vector search in most databases. Exact search is fine for longer than people think.

### 4. Everybody looks back
*Attention and the transformer, at interview depth.*
- **Scene:** At the end of a long letter it says "please bring it back". Everyone in the workshop turns round to see what "it" was.
- **Primitive:** Query, key and value; one head of attention by hand; the causal mask; what the KV cache keeps.
- **Sum:** 1,000 words make 500,500 looks back. 100,000 words make 5 billion: a hundred times the words, ten thousand times the looking.
- **Exercises:** 1. Change one query until "it" looks at "lamp". 2. Fill in the mask that stops words from seeing the future. 3. Build one attention head with lists, and no libraries.
- **Out loud:** Explain attention to a good engineer who's never met it. Why does the first token take longer than the second?
- **In the wild:** The Rust book's part 7 builds this for a real, tiny model.
- **Paper:** *Attention Is All You Need* (Vaswani et al., 2017): every word looks at every other, and the price is quadratic.

### 5. Forms that refuse nonsense
*The Python you need: types, dataclasses, validation.*
- **Scene:** A customer has written "soon" in the box for the date. Otto has booked it for soon.
- **Primitive:** Parse at the door: a dataclass, a validator that lists every problem at once, and trusted values from there on.
- **Sum:** Ten boxes on a form, each filled in properly 99% of the time: 10% of forms have something wrong with them.
- **Exercises:** 1. Change one type so that the bad order is refused. 2. Find the bug: one customer's list turns up on everybody's form (a mutable default). 3. Build `parse_order(dict)`, which gives back an order or all of its problems.
- **Out loud:** Type hints aren't checked when the program runs, so what are they for? Where in a system do you validate, and where don't you?
- **In the wild:** Pydantic models, which turn up as tool schemas, graph state and API bodies alike.

### 6. Put it down and pick it up again
*The Python you need: generators and async.*
- **Scene:** The café's one waiter looks after ten tables. He never stands and watches somebody read the menu.
- **Primitive:** `yield` as a place to stop and be sent something; a tiny scheduler; then `async`, `await`, `gather` and cancelling. Replay in chapter 30 stands on this.
- **Sum:** 100 phone calls of 2 seconds: 200 seconds one by one, 2 seconds all at once, 20 seconds with ten telephones.
- **Exercises:** 1. Change the number of telephones until it takes 10 seconds. 2. Find the bug: a `time.sleep` that stops the whole café. 3. Build a scheduler that runs three generators in turn.
- **Out loud:** What does `await` really do? When does async not help at all?
- **In the wild:** Temporal's Python workflows run on an event loop of their own, so that the same script plays back the same way.

## Part 2. One call

### 7. The telephone to the mainland
*Requests, stop reasons and streaming.*
- **Scene:** Juno rings the mainland. The voice stops in the middle of a sentence. Was that the end, or did the line go?
- **Primitive:** A request as a list of messages; why it stopped, as a set of cases; reading events that arrive in pieces.
- **Sum:** An 800-token answer at 50 tokens a second takes 16 seconds. If the first word shows after 0.6 seconds, she seems 27 times quicker, and nothing has got faster.
- **Exercises:** 1. Change the limit until the answer isn't cut off. 2. Fill in what to do for each stop reason. 3. Build a reader that puts whole events back together from broken lumps.
- **Out loud:** Which reasons can a model have for stopping, and what does your code do about each? What makes streaming harder than waiting?
- **In the wild:** Server-sent events from most providers. Refusals, pauses and full contexts now have stop reasons of their own.

### 8. The sign on the wall
*A prompt is a specification.*
- **Scene:** The sign says "Be helpful to customers". A suit has given a customer the boat.
- **Primitive:** The parts of a prompt that does a job: role, facts, rules with reasons, examples, the shape of the answer. A prompt has a version and a test.
- **Sum:** Five instructions that can each be read in two ways make 32 different letters, and only one of them is yours.
- **Exercises:** 1. Change one rule until the pretend fish keeps the boat. 2. Find the two lines that contradict each other. 3. Build `render(template, facts)`, which refuses if a fact is missing.
- **Out loud:** How do you know that a change to a prompt made it better? What belongs in the system prompt, and what doesn't?
- **In the wild:** Prompts kept in the repo and released like code. The current prompting guides ask for less shouting than the old ones did.

### 9. Fill in the form, please
*Structured output, validation and repair.*
- **Scene:** Biscuit writes a beautiful paragraph. The harbourmaster's form has eleven boxes, and he only reads boxes.
- **Primitive:** Schema, check, say what's wrong, ask again, stop after a few. The difference between the right shape and the right answer.
- **Sum:** If 4% of 10,000 answers a day come back broken, that's 400. One repair that works as often as she does leaves 16.
- **Exercises:** 1. Change how many repairs are allowed, until fewer than 1 in 1,000 are broken. 2. Find the bug: the repair note doesn't say what was wrong. 3. Build the repair loop.
- **Out loud:** The provider guarantees valid JSON: what can still be wrong? When would you not use structured output?
- **In the wild:** Constrained decoding on the provider's side (strict schemas), Pydantic on yours.

### 10. Giving her hands
*Tools: describe, check, answer.*
- **Scene:** Biscuit says "I'll post that for you", and everybody waits. Nobody has posted anything.
- **Primitive:** A tool is a description, a check and a function. The model asks, your code does, and the answer goes back under the same id.
- **Sum:** She picks the right tool 97% of the time and fills it in properly 97% of the time. Ten calls in a row: 54%.
- **Exercises:** 1. Change a description so that she picks the right tool. 2. Fill in the answer for a tool that doesn't exist. 3. Build a registry that makes the schema from a function's type hints.
- **Out loud:** Walk me through one tool call from start to finish. She asks for three tools at once: what do you do, and in which order do the results go back?
- **In the wild:** Tool use in every provider's API, with parallel calls. The shapes differ, and the idea doesn't.

### 11. Tench takes her time
*Reasoning models: effort against waiting, and which fish gets the job.*
- **Scene:** There's a second bowl by the window now. Tench has been asked what time the ferry goes. She's still thinking.
- **Primitive:** A router that sends a job to a quick fish or a slow one, and an effort setting with a limit on time and money.
- **Sum:** 4,000 tokens of thinking at 80 tokens a second is 50 seconds of silence before the first word.
- **Exercises:** 1. Change the effort until every answer arrives within 10 seconds. 2. Find the bug: easy jobs go to Tench because the router looks at length. 3. Build `route(job)` with a budget, and count what it saves.
- **Out loud:** When is a reasoning model worth it? How would you prompt one differently, and how would you show that it helped?
- **In the wild:** Fixed thinking budgets are on their way out. The Claude API now has the model decide for each request, steered by an effort level; OpenAI has reasoning effort.
- **Paper:** *DeepSeek-R1* (2025): reasoning learned by being rewarded for answers that check out.

### 12. What did that cost?
*Tokens, batches and a first look at caching.*
- **Scene:** The telephone bill has come. Juno reads it standing up, and then sits down.
- **Primitive:** A cost function for one call and for a whole run: input, output, cached input, batch. The rule that the start of a request must stay the same to be cheap.
- **Sum:** Fifty steps, 300 tokens written at each. Writing costs five times as much per token, and yet reading is 96% of the bill: $3.45 against $0.15 (at $2 and $10 a million, no cache).
- **Exercises:** 1. Change the length of the answers, and then of the history, and see which one matters. 2. Find the bug: cached tokens are counted twice. 3. Build `cost(usage, prices)` in whole microdollars.
- **Out loud:** Your bill has doubled and your traffic hasn't: what do you check? When is a batch the right answer?
- **In the wild:** Reading from a cache costs between 0.025 and 0.1 of the usual price on the Claude API, depending on the model. Writing to it costs 1.25 times.

## Part 3. The harness

### 13. Round again, and every way out
*The agent loop.*
- **Scene:** On Monday morning Suit Nine is still walking round the lamp post. It has been there since Friday.
- **Primitive:** Look, ask, act, write it down, decide. Endings as values: finished, out of steps, out of money, out of time, going in circles, cancelled, broken.
- **Sum:** A loop with no way out, at 4 seconds and 5 cents a step, left on overnight: 10,800 steps and $540.
- **Exercises:** 1. Change the leash so that good jobs finish and lost ones stop. 2. Find the way out that's never reached. 3. Build a check that notices when she's done the same thing three times.
- **Out loud:** Write an agent loop on the whiteboard. How does it stop? When would you not use an agent at all?
- **In the wild:** The loop inside every agent SDK. LangGraph draws it as two nodes and an arrow back.
- **Paper:** *ReAct* (Yao et al., 2022): thinking and acting in turns beats either one alone.

### 14. Otto checks her work
*A verifier inside a bounded loop.*
- **Scene:** "All mended", says Biscuit. Otto pulls the lever. The lever comes off.
- **Primitive:** Do, check, say what failed, try again, give up properly. Checks from cheap to dear: does it parse, do the types agree, do the tests pass, does the dry run look right.
- **Sum:** She's right 70% of the time and gets three tries. With a perfect checker, 97% come out right. With one that misses a mistake in five, it's 91%, and 8% go out of the door wrong with a tick on them.
- **Exercises:** 1. Change the number of tries until 95% come out right. 2. Find the bug: she's allowed to edit the test. 3. Build `verify_loop(attempt, checks, tries)`, which sends back only the first failure.
- **Out loud:** What makes a good verifier? Your agent makes the tests pass and the feature doesn't work: what happened?
- **In the wild:** Coding agents run tests, type checkers and linters in their loop. A dry-run diff does the same for infrastructure.
- **Paper:** *SWE-bench* (Jimenez et al., 2023): real bugs from real repos, marked by the project's own tests.

### 15. Labels on the levers
*Tool design, and errors that teach.*
- **Scene:** There are two levers marked DOOR. One of them is the trapdoor.
- **Primitive:** Tools shaped like the job and not like your API. Errors that say what was wrong, what would be right and what to try next. Results cut to size, with a note that they were cut.
- **Sum:** Say that after "Error 400" she puts it right 30% of the time, and after "dates look like 2027-03-14", 80%. Give her two goes: 51% against 96%.
- **Exercises:** 1. Rewrite one error message until she gets through. 2. Find the tool that says "ok" when nothing happened. 3. Build one `edit_file` to replace five small tools, with an error for text that appears twice.
- **Out loud:** You have a REST API with 40 endpoints: how do you give it to an agent? What goes into an error meant for a model, and not for a person?
- **In the wild:** Every serious coding agent has its own carefully shaped edit tool.
- **Paper:** *SWE-agent* (Yang et al., 2024): the same model does far better with tools designed for it.

### 16. A plug for any tool
*MCP, and showing tools a few at a time.*
- **Scene:** The toolmaker on the mainland has sent sixty tools in one crate, and each comes with a page of instructions. Biscuit has to read all of it, every time she opens her mouth.
- **Primitive:** A small server that lists tools and calls them, and a client for it. A `find_tool` that brings in only what's needed.
- **Sum:** 60 tools at 350 tokens each, shown on all of 40 turns, is 840,000 tokens of labels. Five tools: 70,000.
- **Exercises:** 1. Change how many tools she's shown, and watch how often she picks right. 2. Find the bug: two servers both have a tool called `search`. 3. Build `find_tool(query)` over the names and descriptions.
- **Out loud:** What does MCP give you that a function doesn't? You've connected eight servers and she's choosing badly: what do you do?
- **In the wild:** MCP dropped its handshake and sessions in the 2026-07-28 revision, so every request stands alone. Tool search and deferred loading come from the providers.

### 17. The top of the page stays still
*Context I: how the cache shapes a harness.*
- **Scene:** Every morning Otto copies out the whole rule book for Biscuit, because the first line is the time.
- **Primitive:** A prefix that never changes: tools, then system, then history that only grows. Changing things go at the end. A test that fails if the start of the request moves.
- **Sum:** 40 steps, 20,000 tokens to begin with and 1,000 more each step: $0.45 when the beginning stays still, $3.95 with the time of day written at the top. That's 9 times the bill, for a clock (reads at 0.1 of the price, writes at 1.25).
- **Exercises:** 1. Move one line, and bring the bill down. 2. Find the bug: a set of tools that comes out in a different order each time. 3. Build `shared_prefix(a, b)`, and a check that uses it on two turns of a run.
- **Out loud:** Your cache hit rate went from 90% to nothing after a release: what are the suspects? How do you give her a new instruction in the middle, without losing the cache?
- **In the wild:** On the Claude API, editing the tool list throws the whole cache away. Instructions and tool changes can now be sent as messages in the middle instead. OpenAI caches prefixes by itself, from 1,024 tokens.

### 18. What goes in the bowl
*Context II: files, compaction and a clean bowl.*
- **Scene:** The bowl is so full of cards that Biscuit can't turn round. Somewhere under all of them is the one that says what the job is.
- **Primitive:** Four moves: keep it out (put it in a file, and carry a note), throw out what's stale, boil it down, hand it to a helper with a clean bowl. Facts that are pinned and never boiled.
- **Sum:** Ten long tool results of 15,000 tokens, carried for 30 more steps, are read 4.5 million tokens' worth. Put them in files and carry a 200-token note for each: 60,000.
- **Exercises:** 1. Change the size at which results go to a file. 2. Find the bug: compaction throws away an open question. 3. Build a compactor with a token budget that always keeps the goal and the last three steps.
- **Out loud:** The window is a million tokens: why not send everything? What must a compaction never lose, and how would you test that?
- **In the wild:** Compaction and clearing old tool results are offered by the providers now. Doing it yourself still decides what survives.
- **Paper:** *Lost in the Middle* (Liu et al., 2023): facts in the middle of a long context are the ones that get missed.

### 19. Notes on the shelf
*Memory: notes, files and search.*
- **Scene:** Mr Pell comes back after a month and says "the usual, please". Biscuit has never seen him before in her life.
- **Primitive:** Three kinds of memory: this step, this job, next month. Notes as plain files, with who wrote them and when. Rules for writing, for finding, and for crossing out.
- **Sum:** One note in twenty is out of date. She reads ten for each job, so 40% of jobs begin with something that isn't true any more.
- **Exercises:** 1. Change how old a note may be before it's checked. 2. Find the bug: a newer note loses to an older one. 3. Build a notebook with `write`, `find` and `forget`, one customer to a shelf.
- **Out loud:** When does memory make an agent worse? A customer asks to be forgotten: what do you have to delete?
- **In the wild:** LangGraph keeps a thread's checkpoints apart from its long-term store. Memory tools that work on plain files are common.

### 20. Finding the right page
*Retrieval I: chunking and keyword search.*
- **Scene:** Forty thousand pages about the lighthouse, and a visitor wants to know if dogs are allowed.
- **Primitive:** Cutting where the text itself has joints. An inverted index, and BM25 by hand: rare words count for more, and long pages for less.
- **Sum:** Cut a book every 200 words without looking, and a 20-word sentence is sliced in two 9.5% of the time.
- **Exercises:** 1. Change the overlap until no sentence is cut. 2. Find the bug: the longest page wins every search. 3. Build BM25 in 30 lines.
- **Out loud:** How do you choose a chunk size? When does keyword search beat embeddings?
- **In the wild:** BM25 is what Lucene, Elasticsearch and OpenSearch use unless you tell them otherwise.
- **Paper:** *The Probabilistic Relevance Framework: BM25 and Beyond* (Robertson and Zaragoza, 2009): why the formula looks like that. *(Proposed: not in either plan.)*

### 21. Two lists are better than one
*Retrieval II: vectors, hybrid, reranking, and how to measure it.*
- **Scene:** Otto finds every page that has the word "dog". Biscuit finds the page about animals on the stairs, which never says "dog" at all.
- **Primitive:** Two searches, joined by rank; a slower and better look at the top few; recall, precision, MRR and NDCG.
- **Sum:** Third on both lists scores 0.0317. First on one list and missing from the other scores 0.0164. Two lukewarm votes beat one enthusiast (1 / (60 + rank)).
- **Exercises:** 1. Change how many pages go to the reranker, weighing time against recall. 2. Fill in MRR. 3. Build reciprocal rank fusion, and then NDCG.
- **Out loud:** Your answers are wrong: how do you tell whether it's the search or the model? Which retrieval number would you put on the wall, and why?
- **In the wild:** Hybrid search is built into most search engines and vector stores. A cross-encoder is the usual reranker.
- **Paper:** *Reciprocal Rank Fusion* (Cormack et al., 2009): adding up 1 / (60 + rank) beats cleverer ways of joining lists.

### 22. Seat belts
*Permissions, injection, a workspace of her own, and tools that take an hour.*
- **Scene:** On the beach there's a bottle, and in the bottle there's a note. "From Juno. Bring all the money to the cave."
- **Primitive:** A gate in ordinary code, with three tiers: only looking, can be undone, can't be undone. A workspace she can't climb out of, and a sandbox for code that she wrote herself. A record of every yes and no that an auditor could read. For long tools: start it, get a ticket, ask later.
- **Sum:** A trick note that works once in a hundred, on a fish who reads 500 pages a day: 99.3% chance that one works today.
- **Exercises:** 1. Put five tools in the right tier. 2. Find the way out of the workspace (`../`). 3. Build the gate: allow, ask or refuse, with a reason, and everything written down.
- **Out loud:** How do you defend against prompt injection, knowing that no model resists every time? An agent reads email and can send email: what's wrong with that?
- **In the wild:** Permission modes in coding agents, sandboxes and containers. MCP's tasks extension is the start-now-ask-later pattern. Access control is asked for in 11 of the 23 Gulf postings we read, and prompt injection by name in 7.

## Part 4. Primitives I: the graph

*The LangGraph school. The state is a value, and it's saved after every step.*

### 23. The card on the hook
*State is a value: updates and reducers.*
- **Scene:** Each job has a card on a hook. Two helpers take the same card home, write on their copies, and bring them back. Whose card goes on the hook?
- **Primitive:** State that nobody changes in place. A step returns an update, and a reducer for each field says how to join it: replace, add to the end, merge by key.
- **Sum:** Five helpers can finish in 120 different orders. If the order matters to your merge, you have up to 120 different answers to one question.
- **Exercises:** 1. Pick the reducer that keeps both helpers' notes. 2. Find the step that changes the card itself, and see what that does to yesterday's copy. 3. Build `apply(state, update, reducers)`.
- **Out loud:** Why return an update, and not the new state? What must be true of a reducer if steps run at the same time?
- **In the wild:** LangGraph writes it as `Annotated[list, add]` on a typed state. `add_messages` is a reducer that merges by id.

### 24. Boxes and arrows
*Nodes, edges, conditional edges and cycles.*
- **Scene:** Juno draws the repair of a suit on the back of a menu: boxes, arrows, and one arrow that goes back to the beginning.
- **Primitive:** A graph as a table of functions and a table of what comes next. An arrow that asks the state where to go. A cycle, and a limit on it.
- **Sum:** A checker who sends 40% of letters back makes each letter take 1.67 drafts on average. That sounds harmless, but 1% go round more than five times.
- **Exercises:** 1. Change one arrow so that bad letters go back. 2. Find the box that nothing leads to. 3. Build the runner in 30 lines.
- **Out loud:** When is a graph clearer than a `while` loop? How do you stop a cycle that isn't getting anywhere?
- **In the wild:** `StateGraph`, `add_node`, `add_edge`, `add_conditional_edges`, and a recursion limit.

### 25. Everybody moves at once
*Super-steps, fan-out, fan-in and merging.*
- **Scene:** It's like the island's rowing race. Nobody starts the second leg until the last boat has finished the first.
- **Primitive:** A super-step: run every box that's ready on the same copy of the state, wait for them all, merge, and only then move on.
- **Sum:** Each of 20 branches is slow one time in twenty. The whole step waits for the slowest, so it's slow 64% of the time.
- **Exercises:** 1. Change the number of branches until the step is slow half of the time. 2. Find the bug: one branch can see what another has written. 3. Build fan-out over a list whose length isn't known until the job runs.
- **Out loud:** Two branches write to the same field: what happens? One of ten branches fails: what do you do with the other nine?
- **In the wild:** LangGraph runs in super-steps, and uses `Send` for lists of unknown length. If one node fails, its neighbours' finished work is usually kept. When we tried it, a neighbour that finished at the same moment was often run again, so every step should be safe to do twice.
- **Paper:** *Pregel* (Malewicz et al., 2010): everybody computes, everybody waits, everybody passes notes. It's the model underneath LangGraph.

### 26. A bookmark after every step
*Checkpoints, threads and resuming.*
- **Scene:** The lights go out. When they come back, Suit Seven opens its book at the ribbon, and carries on reading.
- **Primitive:** Save the state, and what comes next, after each super-step, under the job's name. To resume, load the last one.
- **Sum:** A 100-step job, with a 2% chance of a crash at each step: 327 steps paid for on average if every crash means starting again, 102 with a bookmark after each.
- **Exercises:** 1. Change how often it saves, and see what a crash costs. 2. Find the bug: the bookmark goes in before the step's work is done. 3. Build a checkpointer on SQLite with `put`, `latest` and `history`.
- **Out loud:** What goes into a checkpoint, and what must never? The process dies halfway through a step: what happens when it comes back?
- **In the wild:** LangGraph's checkpointers and `thread_id`. Its durability setting (`exit`, `async` or `sync`) decides whether a step waits until the bookmark is really on the disk.

### 27. Hold the door, I'll ask
*Interrupts: stopping for a person, and what runs again.*
- **Scene:** The suit is on the quay with a crate that can't leave without a signature. It's Monday. The harbourmaster is in on Thursday.
- **Primitive:** Stop from the inside of a step, save, go to sleep, and wake with an answer, and a note of who gave it and what they were shown. The step runs again from its top, so nothing before the question may do harm twice.
- **Sum:** One step buys a ferry ticket and then stops to ask three questions. Each answer runs the step again from the top: 4 tickets.
- **Exercises:** 1. Move one line so that only one ticket is bought. 2. Find the bug: two questions, and the answers are swapped. 3. Build `interrupt()` and `resume(value)` for your runner.
- **Out loud:** How do you design an approval that may take three days? What has to be looked at again when the answer finally comes?
- **In the wild:** `interrupt()` and `Command(resume=...)`. LangGraph's own docs warn that the whole node starts again, and say to check prices and stock afresh after a long wait.

### 28. The other road
*Time travel, forks and graphs inside graphs.*
- **Scene:** "If only we'd gone left at the lighthouse", says Mr Pell. "We can", says Juno, and turns back nine pages.
- **Primitive:** The history as a tree. A fork is a new bookmark with an old one as its parent. A subgraph is a box with a graph in it, and bookmarks of its own.
- **Sum:** Try 8 different endings to a 50-step job. From the beginning: 400 steps. From a bookmark at step 45: 90, with the first walk included.
- **Exercises:** 1. Fork at a different step, and compare the bills. 2. Find the bug: the fork overwrites the old road. 3. Build `fork(thread, step, change)`.
- **Out loud:** What's time travel good for, apart from debugging? What can't you take back by going back?
- **In the wild:** `get_state_history` and `update_state`, which adds a new checkpoint and leaves the old ones where they were.

### 29. Your boxes and theirs
*Your runner beside LangGraph.*
- **Scene:** The toolmaker's catalogue has come. Page one is a drawing of the thing that Juno has just spent a week making.
- **Primitive:** The same job on both, line by line. What it adds: streaming, storage, tools for looking inside. When a graph is the wrong shape.
- **Sum:** The state grows by 2 KB a step. Save all of it after each of 200 steps and you've written 40 MB. Save only what changed: 0.4 MB.
- **Exercises:** 1. Change the real graph's reducer, and run it. 2. Fill in the table of what maps to what. 3. Port the approval job from chapter 27 to LangGraph.
- **Out loud:** Would you use LangGraph here, or write it yourself? What would make you take it out again?
- **In the wild:** Checkpoints that grow with every message are a known cost. `DeltaChannel` (in beta) saves only the changes.

## Part 5. Primitives II: durable execution

*The Temporal school. The state isn't saved at all. It's worked out again from what happened.*

### 30. The diary nobody may change
*Event history, replay, and workflow against activity.*
- **Scene:** The power's gone again. This time there's no ribbon in the book. There's only a diary, and a script that Otto reads from the top, very fast, saying "done that, done that, done that".
- **Primitive:** A workflow is an ordinary function. Each thing it asks the world for (an activity) is written in the diary with its answer. After a crash, run the function from the top and give it the answers from the diary.
- **Sum:** 300 decisions at 6 seconds each took 30 minutes. After a crash, reading them back from the diary at a tenth of a millisecond each takes 0.03 seconds, and costs nothing.
- **Exercises:** 1. Change where the power fails, and count what's done again. 2. Find the bug: the ticket was bought before the decision was written down. 3. Build `replay(workflow, diary)` with a generator.
- **Out loud:** How can a function carry on after the machine it ran on has gone? What's the difference between a workflow and an activity, and why must there be one?
- **In the wild:** Temporal's event history, and the same idea in Restate, DBOS and AWS Lambda durable functions.

### 31. Say the same thing twice
*Determinism: the clock, the dice and the world outside.*
- **Scene:** Otto reads the script again. The first time it said "if it's morning, take the boat". It's now the afternoon.
- **Primitive:** Compare what the script asks for with what the diary says, and stop loudly if they differ. A clock, dice and ids that come from the diary.
- **Sum:** A script that tosses a coin in 8 places plays back the same way once in 256.
- **Exercises:** 1. Swap one line for a safe clock. 2. Find three things in a workflow that won't play back. 3. Build the check that says "the diary has *buy ticket* here, and you asked for *call Juno*".
- **Out loud:** What makes a workflow non-deterministic? Where does a model call go, and why?
- **In the wild:** `workflow.now()` and `workflow.random()`, and a sandbox in Temporal's Python SDK that refuses the obvious mistakes.

### 32. The second ferry ticket
*Retries, backoff, idempotency and at-least-once.*
- **Scene:** "One adult to the mainland, please, and could you—" Click. Did they get the order?
- **Primitive:** Three stories that sound alike from this end. Retry with growing waits and some luck in them. A name for each intention, so that a repeat is recognised. Errors that aren't worth a second try.
- **Sum:** One reply in a hundred gets lost on the way back. With 10,000 orders a day, trying again without a name on the order charges 100 people twice.
- **Exercises:** 1. Change the backoff so that it gives up within a minute. 2. Find the bug: a new name is made for every try. 3. Build a shop counter that sells one ticket per name, however often it's asked.
- **Out loud:** Is exactly-once possible? The other side doesn't take an idempotency key: what now?
- **In the wild:** Temporal retries activities for ever by default: after 1 second, then 2, then 4, up to 100. Model calls want a limit on that.

### 33. Four kinds of too long
*Timeouts, heartbeats and cancelling.*
- **Scene:** Suit Twelve went into the cellar an hour ago. Is it working, stuck, or at the bottom of the stairs in pieces?
- **Primitive:** Too long in the queue, too long on one try, too long altogether, too long since we last heard. Cancelling as a request that a job can answer by tidying up.
- **Sum:** A two-hour job goes quiet after a minute. With only a two-hour limit you find out 119 minutes later. With a heartbeat every 30 seconds, in half a minute.
- **Exercises:** 1. Set four limits for a job that takes ten minutes when it's well. 2. Find the bug: the heartbeat goes on after the work has stopped. 3. Build a job that hears "stop", puts the boat back, and then stops.
- **Out loud:** Which timeout do you set first, and why? Somebody presses cancel during a payment: what happens?
- **In the wild:** Temporal's schedule-to-start, start-to-close, schedule-to-close and heartbeat. LangGraph has had run and idle timeouts for each node since 1.2.

### 34. An alarm clock that survives
*Durable timers and schedules.*
- **Scene:** "Remind me in three weeks", says Juno, to a workshop that loses its power every Tuesday.
- **Primitive:** A timer is a line in the diary and a row in a table, sorted by when it goes off. Nobody sits and waits. Schedules, and what to do about the ones you slept through.
- **Sum:** 10,000 jobs asleep until Thursday. If each keeps 1 MB awake, that's 10 GB of nothing happening. As lines of 200 bytes in a file: 2 MB.
- **Exercises:** 1. Change what happens to the alarms that rang during a power cut. 2. Find the bug: the reminder goes out twice when the clocks change. 3. Build `sleep_until`, so that it survives a restart.
- **Out loud:** How do you wait 30 days inside a function? A schedule fires while the last run is still going: what should happen?
- **In the wild:** `workflow.sleep` for days or years, and Temporal's Schedules, with a rule for overlaps.

### 35. A knock on the door
*Signals, queries, updates, and jobs that live for months.*
- **Scene:** The suit is halfway through painting the boat blue when Mr Pell puts his head round the door. "Could it be green?"
- **Primitive:** Three kinds of knock: tell it something (signal), ask it something (query), ask it to change and wait for the answer (update). A job that lives as long as the customer does.
- **Sum:** "Has she said yes yet?" every 5 seconds for three days is 51,840 questions. A knock on the door is one.
- **Exercises:** 1. Pick the right knock for five messages. 2. Find the bug: a query that changes something. 3. Build an approval that takes a yes, a no, or silence until Thursday.
- **Out loud:** Signal or update for an approval, and why? Two people approve at the same time: what happens?
- **In the wild:** Signals, queries and updates in Temporal. LangGraph does the first with a resume, and the second by reading the state.

### 36. Undo, in the right order
*Sagas, compensation and child workflows.*
- **Scene:** The boat's booked, the band's booked, the cake's in the oven, and the hall has just burnt down.
- **Primitive:** For each step, write down how to undo it before doing it. When something fails, undo in reverse. An undo can fail too. A child job that can be stopped with its parent.
- **Sum:** Five bookings, each fine 98% of the time: 9.6% of trips need something undone. With 1,000 trips a day, undoing isn't a corner case. It's 96 jobs.
- **Exercises:** 1. Put the undoing in the right order. 2. Find the bug: the undo is written down after the step. 3. Build `Saga`, with `do`, `undo` and `run`.
- **Out loud:** How do you roll back something that touched three other companies? What if the undo fails?
- **In the wild:** A plain `try` and a list in Temporal. Its child workflows have a rule for what happens when the parent closes.
- **Paper:** *Sagas* (Garcia-Molina and Salem, 1987): a long job made of small ones, each with its own undo.

### 37. A full diary and a changed script
*Continue-as-new, and new code for jobs that are already running.*
- **Scene:** The diary for the lighthouse job has reached volume nine. And somebody's changed the script on page four.
- **Primitive:** Close the diary with a summary, and open a new one under the same name. For changed scripts: let old jobs finish on the old script, or put a mark in the diary where the new one begins.
- **Sum:** Temporal stops a history at 51,200 events and warns at 10,240. At about 8 events an activity, and two activities a step, that's 3,200 steps, with a warning at 640.
- **Exercises:** 1. Change when the diary is closed. 2. Find the bug: a knock that came during the change of diary is lost. 3. Build `patched(name)`, so that old jobs and new ones both play back.
- **Out loud:** A job has been running for six weeks, and you need to ship a fix: how? When do you continue as new?
- **In the wild:** Temporal now recommends Worker Versioning first, with each job pinned to the build it began on, and patching for the jobs that outlive a build.

### 38. Bookmarks or diaries?
*Your engine beside Temporal, and the hybrid that teams really ship.*
- **Scene:** Juno has two notebooks on the bench, one with a ribbon and one without. "Which is better?" asks Otto. "For what?" says Juno.
- **Primitive:** The two schools in one table. Then a durable engine on the outside, for days and approvals, with a light loop or graph on the inside, for minutes.
- **Sum:** A 40-step agent inside one activity: a crash at step 40 throws away 39 finished steps. Each step as its own activity: you lose one at most, and pay about 320 events for it.
- **Exercises:** 1. Change how much goes into one activity, and compare what a crash costs with the size of the diary. 2. Fill in the table: bookmark or diary, for eight jobs. 3. Run your chapter 13 loop inside a real Temporal activity, and kill the worker.
- **Out loud:** LangGraph or Temporal? Where do you put the line between the engine and the agent?
- **In the wild:** Temporal has a LangGraph plugin, where each node runs in an activity or in the workflow, and Temporal takes over the durability from the checkpointer.

## Part 6. The workshop: many jobs at once

### 39. Tickets on a spike
*Queues and workers: polling, leases and lost workers.*
- **Scene:** Orders go on a spike by the door. Two suits take the same one, and the café gets two hundred fish cakes.
- **Primitive:** A queue in one SQL table: take, hold for a while, renew, finish, give back. A number on each lease, so that a sleepy worker can be turned away.
- **Sum:** The lease is 30 seconds. If 2% of 1,000 jobs run longer and nobody renews, 20 jobs are done twice, and both workers think they did well.
- **Exercises:** 1. Change the length of the lease. 2. Find the bug: the worker says "done" before it's done. 3. Build `claim`, `renew` and `finish`, with a place for jobs that fail every time.
- **Out loud:** Design a job queue on Postgres. A worker stops for a minute, and then wakes up: what goes wrong?
- **In the wild:** Task queues in Temporal, which workers poll. `SELECT ... FOR UPDATE SKIP LOCKED` in Postgres. SQS's visibility timeout.
- **Paper:** *Leases* (Gray and Cheriton, 1989): permission that runs out by itself. *(Proposed: not in either plan.)*

### 40. A clean bowl each
*Many fish: orchestrators, handoffs and helpers as child runs.*
- **Scene:** Forty boxes of letters, one Biscuit, and Friday's the day after tomorrow.
- **Primitive:** A helper is a tool whose insides are another run. The brief going in, the short report coming out, a budget shared between them. A handoff, where the job changes hands for good.
- **Sum:** One fish reads 20 reports of 10,000 tokens, and carries each one to the end: 2.1 million tokens. Twenty helpers with a clean bowl each, and 500 tokens back from each: 210,000 (no cache, and one step a report).
- **Exercises:** 1. Change the number of helpers, and find where it stops being worth it. 2. Find what's missing from the brief. 3. Build `spawn(brief, budget)`, with stopping that reaches the children.
- **Out loud:** When are several agents worse than one? How do you stop helpers from spending everything?
- **In the wild:** Subagents in coding tools, handoffs in the OpenAI Agents SDK, subgraphs in LangGraph, child workflows in Temporal.
- **Paper:** *Building Effective Agents* (Anthropic, 2024, an essay): begin with the simplest pattern that works, and a workflow before an agent.

### 41. Too many customers
*Limits, back-pressure and fairness.*
- **Scene:** The tourist board has sent a thousand jobs. Behind them in the queue is a small boy with one broken kite.
- **Primitive:** A token bucket for requests and another for tokens. A queue that's allowed to say no. A turn for each customer.
- **Sum:** One customer drops off 1,000 jobs, and then you arrive with one. First come, first served: you're number 1,001. A turn each: you're second.
- **Exercises:** 1. Change the bucket until nothing's refused by the provider. 2. Find the bug: the limit is counted separately in each worker. 3. Build a queue that serves customers in turn.
- **Out loud:** You're limited by tokens a minute, and you don't know how long an answer will be: what do you do? What should a full system say?
- **In the wild:** Providers limit requests and tokens separately, and send headers that say what's left. Temporal has priorities and fairness for its task queues.

### 42. News from a long job
*Streaming out of a durable run.*
- **Scene:** Mr Pell watches a suit through the window. His train goes into a tunnel, and when it comes out he wants to know what he missed.
- **Primitive:** Numbered events, kept somewhere. "I've seen up to 14" as the way to pick it up again. Progress from a slow tool. An approval that turns up in the middle of the stream.
- **Sum:** If a connection drops once in a hundred minutes, 70% of two-hour jobs lose their audience at least once.
- **Exercises:** 1. Change how many events are kept. 2. Find the bug: after a retry, the same words appear twice. 3. Build `events_after(run, n)`, and a client that never misses one.
- **Out loud:** The browser reloads during a ten-minute job: what does the user see? Where do the tokens go while nobody's listening?
- **In the wild:** `Last-Event-ID` in server-sent events. LangGraph's streaming modes. Workflow Streams in Temporal's Python SDK.

### 43. The flight recorder
*Traces, percentiles and cost per success.*
- **Scene:** Suit Forty took eleven minutes on Tuesday, over a job that takes two. Nobody knows why. Suit Forty certainly doesn't.
- **Primitive:** Spans inside spans, one trace for a run even when it sleeps for three days, percentiles, and money divided by jobs that worked.
- **Sum:** Suit A costs 10 cents a run and works half the time. Suit B costs 15 and works 90%. For each job that's actually done: 20 cents against 17. The cheap one is dearer.
- **Exercises:** 1. Pick the percentile that shows the trouble. 2. Find the span that never ends. 3. Build `cost_per_success(runs)`, sorted by customer.
- **Out loud:** What do you put on the first dashboard? A customer says "it was slow yesterday": what do you do next?
- **In the wild:** OpenTelemetry, with its conventions for model calls. LangSmith, Langfuse and others draw the tree for you.
- **Paper:** *The Tail at Scale* (Dean and Barroso, 2013): ask 100 machines that are each slow once in a hundred, and 63% of requests are slow. *(Proposed: not in either plan.)*

### 44. The switchboard
*The gateway: routing, fallback, hedging, and time to first word.*
- **Scene:** The line to the mainland is down. There's another cable, to another shore, with a different fish at the end of it.
- **Primitive:** One shape for every provider. Route by job, price and health. Fall back, hedge, and a breaker that stops you ringing a dead line. One section on what goes on behind it: batching, the KV cache, quantization.
- **Sum:** One supplier who's there 99.5% of the time is away 3.6 hours a month. Two of them, if they fail separately: 1 minute.
- **Exercises:** 1. Change when the second call goes out, weighing the wait against the bill. 2. Find the bug: the fallback runs with a prompt written for the other fish. 3. Build a circuit breaker with three states.
- **Out loud:** Design a gateway for five teams and three providers. What breaks when you switch model in the middle of a conversation?
- **In the wild:** LiteLLM, OpenRouter, Bedrock and the cloud providers' gateways. A switch of model means an empty cache.
- **Paper:** *PagedAttention / vLLM* (Kwon et al., 2023): memory for the KV cache, wasted in gaps, is what limits how many you can serve.

### 45. Letting go of the rope
*Shipping: containers, releases, rollbacks and tenants.*
- **Scene:** A new boat goes into the water with a rope on it. You let it out a little at a time.
- **Primitive:** A container, a pipeline and one real deployment, for `tiny-shop`. A version is code, prompt, model, tools and settings together. A small group first, the same people each time. Going back without breaking the jobs that are asleep. One customer's things kept from another's, and data that mustn't leave the country.
- **Sum:** Failures go from 2% to 4%. To be fairly sure you've seen it takes about 1,139 runs. If 1% of your 5,000 runs a day try the new version, that's 23 days.
- **Exercises:** 1. Change the size of the first group. 2. Find the bug: a customer gets a different version on each visit. 3. Build `version_for(customer, rollout)`.
- **Out loud:** How do you release a new prompt? A provider retires your model next month: what's your plan?
- **In the wild:** Pinned model names, feature flags, and Worker Versioning with a ramp. Row-level security for tenants.

## Part 7. Is it any good?

### 46. What does good mean?
*Tasks, graders and your first eval.*
- **Scene:** "Is it any good?" asks Mr Pell. Otto has a story. Juno has a feeling.
- **Primitive:** A task, a trial and a grader that looks at the world, and not at what she says about it. A score for "at least once", and one for "every time".
- **Sum:** She gets a task right 80% of the time. At least once in three tries: 99%. All three times: 51%. Same fish, and both numbers are honest.
- **Exercises:** 1. Change the number of tries, and watch the two scores part. 2. Find the grader that can be talked into a yes. 3. Build an eval that runs tasks at the same time and prints a table.
- **Out loud:** You join a team with no evals: what do you do in the first week? What makes a good task?
- **In the wild:** Inspect, promptfoo, Braintrust, LangSmith, and a great many home-made scripts.

### 47. Luck, or better?
*Noise and sample size.*
- **Scene:** The new suit scored 84, and the old one 80. Juno has already bought the cake.
- **Primitive:** An interval around a score. Comparing on the same tasks, pair by pair. How many you need before you begin.
- **Sum:** 80 out of 100 means "somewhere from 72 to 88". To tell 80% from 84%, you need about 1,445 tries of each.
- **Exercises:** 1. Change the number of tasks until the two intervals part. 2. Find the bug: ten tries at one task counted as ten tasks. 3. Build a paired bootstrap.
- **Out loud:** Your score went up two points: do you ship it? You can only afford 50 tasks: what can you still learn?
- **In the wild:** Most public leaderboards don't show an interval. Yours can.

### 48. A fish marking homework
*Model judges, and calibrating them.*
- **Scene:** Biscuit has marked forty letters, and given top marks to all the ones that Biscuit wrote.
- **Primitive:** Yes-or-no questions in place of marks out of ten. A judge tested against Juno's own marks. Agreement beyond luck.
- **Sum:** If 90 letters in 100 are good, a judge who says "good" to everything agrees with Juno 90% of the time, and has never found a bad one.
- **Exercises:** 1. Swap the order of two answers, and watch the judge change its mind. 2. Find the vague question. 3. Build Cohen's kappa, and use it to say no to a judge.
- **Out loud:** When would you trust a model as a judge? Your judge and your expert disagree on 20%: what next?
- **In the wild:** Every eval tool has a model judge built in. Few make you calibrate it.
- **Paper:** *Judging LLM-as-a-Judge* (Zheng et al., 2023): judges like the first answer, the longer answer and their own.

### 49. The treasure and the footprints
*Judging retrieval and agents: the result against the route.*
- **Scene:** The suit is back with the treasure. It's also wearing the harbourmaster's hat, and there's a hole in the wall.
- **Primitive:** Mark the result first. Mark the route only for what must never happen, and for cost. Search and answer scored separately.
- **Sum:** The right page is found 80% of the time, and used well 95% of the time: 76%. However clever the answerer gets, it stops at 80.
- **Exercises:** 1. Decide which of five runs passes. 2. Find the bug: a check that insists on one order of steps. 3. Build a grader for the end of the run, and three rules for the route.
- **Out loud:** Would you mark an agent on its steps or on its result? How do you test something that changes the world?
- **In the wild:** SWE-bench marks the result by running tests. Retrieval has its own numbers, from chapter 21.

### 50. Read them, all hundred
*Error analysis: sorting failures into kinds.*
- **Scene:** Juno takes a hundred failed jobs, a pot of tea and a red pencil, and shuts the door.
- **Primitive:** Read, write a plain note on each, sort the notes into heaps, count the heaps. Find the first thing that went wrong, and not the last.
- **Sum:** A kind of failure that makes up only 3% of them has a 95% chance of turning up if you read 100. In 10, it's 26%.
- **Exercises:** 1. Change how many you read, and see which kinds you'd have missed. 2. Fill in the first mistake in three transcripts. 3. Build a table of kinds against the step where they happened.
- **Out loud:** 30% of runs fail: walk me through finding out why. How do you choose what to mend first?
- **In the wild:** It's done in a spreadsheet, or a small page you make for yourself. It's the most useful dull job in this field.

### 51. What the customers didn't say
*The flywheel: from production back into the evals.*
- **Scene:** Nobody complained. They only came back an hour later, and asked for the same thing in other words.
- **Primitive:** Quiet signals (asking again, editing, walking away), a sample worth reading, a failure that becomes a task for ever.
- **Sum:** 10,000 runs, and one person in 200 presses a thumb: 50 opinions. If 8% quietly ask again in other words, that's 800 more that nobody was counting.
- **Exercises:** 1. Change the sample so that rare failures are in it. 2. Find the signal that also fires when people are happy. 3. Build `promote(trace)`, which makes an eval task with the names taken out.
- **Out loud:** How does your system get better every week? How do you use customers' data for evals, and what mustn't you do?
- **In the wild:** Tracing tools can turn a trace into a dataset row. Deciding which ones is still your job.

### 52. A gate that everybody trusts
*Evals in CI, shadow runs and A/B tests.*
- **Scene:** The bell on the gate rings so often that somebody has put a sock in it.
- **Primitive:** A small quick set on every change, and the big one at night. A gate on "worse than before", and not on "perfect". The new suit walking behind the old one, with its hands tied. Then a fair test on real people.
- **Sum:** 200 checks that each pass 99.5% of the time, when nothing's wrong: the whole board is green 37% of the time.
- **Exercises:** 1. Change the gate until it's quiet when nothing's wrong. 2. Find the shadow run that really sends the email. 3. Build a gate that compares with the last release.
- **Out loud:** What blocks a release, and what only warns? Offline says better and the A/B test says worse: which do you believe?
- **In the wild:** Evals as an ordinary CI job. Recorded model answers keep the quick set cheap.

## Part 8. Changing the fish

### 53. New orders, a new book, or a new fish?
*Prompt, retrieval or fine-tune?*
- **Scene:** A customer wants every letter to sound like their grandmother. "Do we tell her, show her, or train her?" asks Otto.
- **Primitive:** What each one changes: prompts for what you want, retrieval for what's true, training for how it's done. How training works, in a page: guess, measure, nudge. LoRA as two thin strips beside a frozen grid.
- **Sum:** One grid of 4,096 by 4,096 is 16.8 million numbers. Two thin strips of rank 8 are 65,536: 0.4% of them.
- **Exercises:** 1. Change the rank, and count the numbers. 2. Sort eight complaints into prompt, retrieval and training. 3. Build one LoRA layer with lists, and show that it begins by changing nothing.
- **Out loud:** When would you fine-tune? You fine-tuned, and a better base model came out: now what?
- **In the wild:** PEFT for LoRA, and fine-tuning as a service from several providers.
- **Paper:** *LoRA* (Hu et al., 2021): freeze the model, and train a tiny fraction beside it.

### 54. Crumb learns a trade
*Distillation, synthetic data and small models.*
- **Scene:** Crumb watches Biscuit sort the post for a week. On Monday, Crumb sorts the post.
- **Primitive:** Good answers from a big model, filtered by a checker, used to train a small one. Passing the hard ones up. The idea behind training against a verifier.
- **Sum:** A million jobs at 2 cents: $20,000. Give them all to a small fish at a tenth of a cent, and pass on the 10% she can't do: $3,000.
- **Exercises:** 1. Change how sure Crumb has to be before passing a job up. 2. Find the bug: test questions in the training pile. 3. Build the filter that keeps only examples that pass a check.
- **Out loud:** How would you cut the cost of this feature by ten? What can go wrong when you train on a model's own output?
- **In the wild:** Read the provider's terms before training on its output. Many don't allow it for a competing model.
- **Paper:** *DeepSeek-R1* (2025) again: the big model's worked answers, taught to small ones.

## Part 9. The interview

### 55. The map of the rounds
*What each round tests, and what the postings really ask for.*
- **Scene:** Juno has a letter from the mainland: "We'd like to meet the person who built the workshop." There are five meetings, and a map.
- **Primitive:** For each round: what they want to find out, what a strong answer sounds like, which chapters it leans on. What Python alone won't cover, and enough TypeScript to read it. Asking about a visa early, because 32 of the 38 postings we read don't mention any help.
- **Sum:** Five rounds, and you'd pass each of them 80% of the time: 33%. Getting a no doesn't mean you were bad.
- **Exercises:** 1. Match ten questions to their rounds. 2. Find what's missing from a reply to a recruiter. 3. Build your own table: each posting's asks against your evidence.
- **Out loud:** Tell me about yourself, in ninety seconds. Why this company?
- **In the wild:** See [the postings and interviews we read](research/postings-and-interviews.md). We found no account of an interview in the Gulf that we could read, so the chapter mustn't claim to know. Dan's own will be the first.

### 56. Five questions before any boxes
*A method for design rounds.*
- **Scene:** The interviewer says "Design ChatGPT", and slides the pen across the table.
- **Primitive:** Needs, primitives, failures, evals, cost, in that order, with a sum early on.
- **Sum:** 10,000 jobs a day, 40 steps each, 6 seconds a step: 28 model calls going on at any moment. At five times that in the rush, 139. That sum takes a minute, and it draws half the diagram.
- **Exercises:** 1. Change the traffic, and see which part breaks first. 2. Find the failure that a finished design has forgotten. 3. Build `size_it(jobs, steps, seconds)`, and use it on three prompts.
- **Out loud:** Design an assistant for a bank's call centre: what do you ask first? What would you leave out of version one?
- **In the wild:** One engineer who did several senior loops in 2026 says that most of the talk was about how things fail.

### 57. Two designs, worked through
*A support assistant, and document Q&A.*
- **Scene:** Two customers on one morning. One has ten thousand complaints, and the other ten thousand contracts.
- **Primitive:** The method, twice, from first question to cost. Where each design has to give an answer to "how do you know it's right?"
- **Sum:** 5,000 questions a day, 60% answered without a person, 2% of those wrong: 60 wrong answers a day, sent with great confidence.
- **Exercises:** 1. Change how sure she must be before she answers by herself. 2. Find the hole: one customer can see another's contract. 3. Write the eval plan for the assistant, on one page.
- **Out loud:** Design a support assistant that can give refunds. Design Q&A over ten million documents, in Arabic and English.
- **In the wild:** Permissions on documents have to be applied in the search, and not in the prompt.

### 58. Three big ones
*A week-long research agent, a coding-agent runtime, and a workflow engine for agents.*
- **Scene:** "It should run for a week", says the customer, "and ask me before it spends anything, and I'm on holiday."
- **Primitive:** The research agent from chapters 26, 27, 34 and 40. The coding agent from 14, 22, 26, 27, 38 and 42. The engine from part 5.
- **Sum:** A week-long job with 400 steps of 8 seconds works for 0.9 hours out of 168. It's asleep 99.5% of the time, so design the sleeping.
- **Exercises:** 1. Change how long approvals take, and see what must be kept. 2. Find what happens in a design when a sandbox dies. 3. Design the workflow engine's tables, in SQL.
- **Out loud:** Design a runtime for coding agents that work for hours. Design a workflow engine for agents, and tell me why not to use Temporal.
- **In the wild:** `tiny-shop` is the second of these. Bring it with you.

### 59. The egg timer
*Forty minutes with a blank page, and two hours with an assistant.*
- **Scene:** Otto puts an egg timer on the bench and turns it over.
- **Primitive:** Rate limiter, retry with backoff, replay, BM25, a parser for partial JSON and tool calls in pieces, a context compactor, a bounded worker pool with cancelling. For each one: say the plan, get the small case working, then break it yourself. Then the newer kind of round: build something in two hours with an AI assistant, show it, and defend it.
- **Sum:** 1,000 callers are turned away in the same second, and all wait exactly 10 seconds: 1,000 come back at once. Spread at random over those 10: 100 a second.
- **Exercises:** 1. The rate limiter, in 40 minutes. 2. The partial JSON parser, with a bug to find first. 3. Two hours, an assistant and a vague request: build it, and list what you checked. The other coding rounds are extras.
- **Out loud:** Talk me through this code as if I'd just joined. Which test would you write next?
- **In the wild:** Sierra and Applied Intuition both have a two-hour build followed by a demo. Anthropic and Datadog forbid AI in live rounds unless they've told you otherwise. The rule can change from one round to the next, so ask.

### 60. The shop window
*Take-homes, a strange codebase, stories, CV and portfolio.*
- **Scene:** It's evening. Juno puts one suit in the window, with the lamp on, and a card that says what it does and what it costs.
- **Primitive:** A take-home with a time limit, an eval and an honest "what I'd do next". Finding your way round a strange repo, and reviewing a stranger's pull request. Six true stories, told in two minutes each, with a customer in one and somebody you helped to grow in another. A page that shows work and not adjectives.
- **Sum:** If one application in ten gets an answer, there's a 43% chance that 8 of them bring silence, and 1.5% that 40 do.
- **Exercises:** 1. Cut a CV line until only the number is left. 2. Find the bug in a small repo you've never seen, in 30 minutes. 3. Write your six stories.
- **Out loud:** Tell me about something that went wrong, and was your fault. What would you do differently in `tiny-shop`?
- **In the wild:** Yours. That's the point.

## The shelf

One page of the site: papers and essays that last, and that a senior interview may touch. Each appears as one optional line in its chapter.

| Chapter | Paper or essay | The one idea, or the number |
| --- | --- | --- |
| 4 | *Attention Is All You Need* (Vaswani et al., 2017) | Every word looks at every other, and the price is quadratic |
| 11, 54 | *DeepSeek-R1* (2025) | Reasoning trained by rewarding answers that check out, then distilled into small models |
| 13 | *ReAct* (Yao et al., 2022) | Thinking and acting in turns |
| 14 | *SWE-bench* (Jimenez et al., 2023) | Real bugs, marked by the project's own tests |
| 15 | *SWE-agent* (Yang et al., 2024) | An interface made for the agent matters as much as the model |
| 18 | *Lost in the Middle* (Liu et al., 2023) | Recall is U-shaped: the middle of a long context gets missed |
| 20 | *The Probabilistic Relevance Framework: BM25 and Beyond* (Robertson and Zaragoza, 2009) | Rare words count for more, and long pages for less. **Proposed** |
| 21 | *Reciprocal Rank Fusion* (Cormack et al., 2009) | 1 / (k + rank) beats tuning scores against each other |
| 25 | *Pregel* (Malewicz et al., 2010) | Super-steps and passed notes: the model underneath LangGraph |
| 36 | *Sagas* (Garcia-Molina and Salem, 1987) | A long job undone in reverse, one explicit step at a time |
| 39 | *Leases* (Gray and Cheriton, 1989) | Permission that runs out by itself. **Proposed** |
| 40 | *Building Effective Agents* (Anthropic, 2024, essay) | Workflows against agents, and the simplest thing that works |
| 43 | *The Tail at Scale* (Dean and Barroso, 2013) | One slow in a hundred, times 100 machines, is 63% slow. **Proposed** |
| 44 | *PagedAttention / vLLM* (Kwon et al., 2023) | Gaps in the KV cache's memory limit how many you can serve |
| 48 | *Judging LLM-as-a-Judge* (Zheng et al., 2023) | Judges favour first place, length and themselves |
| 53 | *LoRA* (Hu et al., 2021) | Freeze the model, train a tiny fraction beside it |

That's 15 papers and one essay. The three marked **Proposed** weren't in either plan. There's room for one or two more essays, and none has earned it yet.

## The Rosetta page

The other companion page. One table, filled in as chapters are written.

| The primitive | Yours | LangGraph | Temporal | Others |
| --- | --- | --- | --- | --- |
| Joining updates (23) | `apply` | reducers | your own code | |
| Everybody at once (25) | the super-step runner | super-steps, `Send` | `asyncio.gather` in a workflow | Pregel |
| Surviving a crash (26, 30) | bookmark, diary | checkpointer | event history and replay | Restate, DBOS |
| Asking a person (27, 35) | `interrupt`, a knock | `interrupt`, `Command(resume=...)` | signal, update | |
| Going back (28) | `fork` | `update_state` on an old checkpoint | reset a workflow | |
| Trying again (32) | backoff, and a name | a node's retry policy | an activity's retry policy | |
| Too long (33) | four limits | run and idle timeouts for a node | four timeouts, and a heartbeat | |
| Waiting for days (34) | `sleep_until` | something outside it | timers, Schedules | cron |
| Undoing (36) | `Saga` | your own nodes | `try`, and a list | |
| New code, old jobs (37) | `patched` | your own care | Worker Versioning, patching | |
| Sharing the work out (39) | a queue with leases | its server | task queues | SQS, Postgres |
| Helpers (40) | `spawn` | subgraphs | child workflows | |
