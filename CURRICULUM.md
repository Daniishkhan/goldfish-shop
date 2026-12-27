# Curriculum: *Agent Runtimes from Scratch*

Sixty chapters in nine parts, agreed on 26 December 2026. The title is a working one, and it lives in [book/book.json](book/book.json). The chapter titles and subtitles here are the ones the site uses, so change them here.

[Chapter 39](#39-lend-the-job-dont-give-it-away) is written, and its entry shows what a finished one looks like. The other entries were made for a shorter kind of chapter. **They're where a chapter starts, and not a fence around it.** Fill in the design sheet, and then bring the entry up to date, title and all.

How to read it:

- **Opener** is the incident that the chapter starts with. They're typical ones, written as examples, and not reports of real events.
- **Primitive** is what the reader builds.
- **Sum** is the one that surprises. Each is worked out in [tools/sums.py](tools/sums.py), so change it there first. Prices, speeds and success rates in them are examples, not measurements.
- **Exercises** rise: change one line, find the bug or fill it in, build it. Most entries have three. A finished chapter has four to six, and one of them is the pull request from its review.
- **Out loud** is two interview questions. A finished chapter turns one of them into a design question with follow-ups.
- **In the wild** was checked against the docs where [research/docs-check.md](research/docs-check.md) says so, and gets checked again, with versions, when the chapter is written.
- **Paper** is there only if a paper coined the thing or proved the number. The line beside it is somebody's summary, so check it against the paper like any other claim.

### Questions for Dan

The research turned up things that are yours to decide. The draft works either way.

1. **Bring evals forward?** They're named in 30 of the 38 postings we read, second only to agents, but Part 7 is written in wave 3. Chapters 46 to 48 could move into wave 1.
2. **Are parts 4 and 5 the right size?** They're 16 chapters of 60. Durable execution or Temporal is named in 5 of 38 postings, and in none of the 23 from the Gulf. The *ideas* (state, queues, recovery) are asked for far more, and runtime teams elsewhere do want them. The draft keeps all 16, and leads with the ideas.
3. **Is shipping enough of a thread?** Cloud is in 20 of 38, containers in 15. The draft puts a container, a pipeline and one deployment into chapter 45 and the capstone. The other way is a chapter of its own, in place of another.
4. **What's it called?** *Agent Runtimes from Scratch* is a stand-in.

The voice is in [STYLE.md](STYLE.md). The order of writing is in [PLAN.md](PLAN.md#build-order), and it isn't this order.

## Part 1. Foundations

### 1. The model is the part you don't build
*Model, harness, runtime and eval, and a job as a record.*
- **Opener:** An agent handles a shop's damaged deliveries, and the demo is flawless. In production, one complaint in four ends wrong. The team checks 1,000 steps by hand, and 990 of them are right.
- **Primitive:** The four pieces, each built small, and what each one can't do. A job as a record with an id, a state, an owner and what's been done, and the few moves that are allowed. The hole: every piece reports a good number, and a runtime keeps a wrong job alive as carefully as a right one.
- **Sum:** An agent that gets 99% of its steps right finishes 74% of its 30-step jobs. At 40 jobs a day, that's 10 failed jobs, every day.
- **Exercises:** 1. Find how many decisions the model can have, if 95% of the jobs must come out right. 2. Fill in which piece each of eight reports belongs to. 3. Find the two faults in an eval that believes what the agent says. 4. Fix the worker from the pull request. 5. Build `next_job(job, event)`, which refuses every move that isn't allowed.
- **Out loud:** What's the difference between a model, a harness and a runtime? Our agent works in the demo and fails in production: where do you look first?
- **In the wild:** LangGraph calls itself an orchestration framework and runtime for agents, and Temporal a platform for durable execution. Claude Code and Codex are harnesses. LangSmith does evals and tracing.

### 2. An answer is one roll of the dice
*Tokens, probabilities, context and sampling.*
- **Opener:** An insurer has 100,000 claim files read three times each, and a person looks where the readings differ. Only 20 files do. An auditor checks 200 of the finished ones, and six amounts are wrong.
- **Primitive:** The loop that picks the next token: scores, softmax, top-p, temperature, a roll of the dice. Readings that can disagree, and the model's own chances.
- **Sum:** 100,000 claim files are read three times each, at temperature 0. The second and third readings cost $3,220, and they almost never disagree with the first, so 3,000 wrong amounts are marked as checked. With the dice left on, 3,600 files go to a person, and 1,624 wrong amounts are left.
- **Exercises:** 1. Change the temperature until three readings can disagree. 2. Find the bugs in a softmax that adds up to more than one. 3. Build top-p and the roll. 4. Fix the pull request that reads each file three times. 5. Build the loop that writes an answer, with every way that it can stop.
- **Out loud:** The same file sometimes gives two different amounts: what do you do? What fills a context window, and what happens when it's full?
- **In the wild:** The defaults differ from one system to the next, and so does the order in which they're applied. Claude's newest API version refuses a temperature, and newer Gemini models ignore it. The gateway in chapter 44 has to know.
- **Paper:** *The Curious Case of Neural Text Degeneration* (Holtzman et al., 2019): it introduced top-p, and found that always going for the likeliest text makes it bland and repetitive.

### 3. Nearest doesn't mean near
*Embeddings, cosine similarity, and what happens when the model changes.*
- **Opener:** A bank's call centre searches 400,000 passages by meaning. On Friday the team switches to a better embedding model. By Monday, 99 of every 100 passages can't be found, there are no errors, and each search still returns ten results. The job that would have prevented it costs $4.
- **Primitive:** The dot product, cosine similarity, and nearest neighbour by comparing with every one. A nightly job that embeds only what changed. The model's name in the key, a second set of vectors beside the first, and one switch. A floor, so that a search can come back empty. A hundred known questions, asked every hour.
- **Sum:** Embedding 400,000 passages of 500 tokens again, at 2 cents a million tokens, costs $4. Skip it, and a question from the new model meets 396,000 vectors from the old one. To each other they're random directions in 1,024 dimensions, and 99.9% of those score within 0.1 of zero.
- **Exercises:** 1. Move the floor until the right pages are shown and the wrong ones aren't. 2. Find the bug: one page wins every search, because the vectors are cut after they're rescaled. 3. Build `cosine` and `nearest` from memory. 4. Fix the pull request that moves the search to a new model. 5. Build the report that says what a new model fixed and what it broke.
- **Out loud:** 400,000 passages, in Arabic and English, searched while the customer is on the line: how would you build it? You change your embedding model: what has to happen to the index?
- **In the wild:** pgvector is exact until you add an index. LangChain's `index()` skips documents that haven't changed, even if the model has. Exact search is fine for longer than people think.

### 4. Every token looks back
*Attention by hand, and the notes that fill up your graphics card.*
- **Opener:** A law firm runs an open model on its own server. Four lawyers test it, each contract is read once, and every answer starts at once. On Monday there are seven, every question waits ten seconds or more, and the card reads a whole contract again for each of their 70 questions.
- **Primitive:** Query, key and value; one head of attention by hand; the causal mask; what the KV cache keeps. Then the cache as a thing that fills up: what a token weighs, who gets thrown out, and which card has whose notes. A check that the model read all that you sent.
- **Sum:** A model of 8 billion numbers takes 16 GB, and its notes on one contract of 100,000 tokens take 13 GB. An 80 GB card has room for 4 contracts like that. Four lawyers with ten questions each cost 4 readings. Seven who take turns cost 70: three more people, and more than 17 times the work.
- **Exercises:** 1. Choose the longest contract that twelve lawyers can send at once. 2. Find the bug: later words are hidden after the softmax, and not before it. 3. Fill in one attention head that keeps its notes. 4. Fix the pull request from the review. 5. Build `plan`, which says from a model's config how many cards you need.
- **Out loud:** Our lawyers want to ask questions about contracts, and nothing may leave our network: what do we need to buy? Why does the first token take longer than the second?
- **In the wild:** Prefix caching in vLLM, on by default. Prompt caching on the Claude and OpenAI APIs. Prefix-aware routing in Ray Serve. Ollama cuts a prompt that's too long, unless you tell it not to.
- **Paper:** *Attention Is All You Need* (Vaswani et al., 2017): a model made of attention alone, where every token looks at every other.

### 5. Validate at the door
*Types, dataclasses, and a check that taught the model to make things up.*
- **Opener:** A distributor gets 400,000 orders a month by email, and a model turns each one into a record. One of them says "soon" where the delivery date belongs, and three services later it stops the billing run. So the team checks every date at the door, and asks the model again when one is wrong. The errors nearly vanish, and 15,360 orders a month now have a delivery date that no customer gave.
- **Primitive:** Parse at the boundary: a dataclass, strict readers, every problem in one list, and an order that can't change afterwards. Then three ways out of the door, chosen by who can fix it: accept, ask the model, ask the customer. And a check that the date's words are in the email.
- **Sum:** Of 400,000 orders a month, 4% don't name a delivery date. The door refuses them and asks the model again, twice at most, and each time it makes up a date 80% of the time (an assumption). So the error rate falls from 4% to 0.16%, and 15,360 orders have a date that no customer gave.
- **Exercises:** 1. Set an alarm for too few "I don't know"s. 2. Find the bug: one customer's note turns up on everybody's order (a mutable default). 3. Fill in three strict readers. 4. Fix the pull request from the review. 5. Build `parse_order(raw, sent_on)` for an order with lines in it, with every problem and where it is.
- **Out loud:** Customers email us 400,000 orders a month, and we want them in the order system without typing them in. How would you build it? The provider guarantees that the JSON fits the schema: why check it again?
- **In the wild:** Pydantic models, which turn up as tool schemas, graph state and API bodies alike. FastAPI, strict structured outputs from Claude and OpenAI, LangGraph's state, Temporal's data converters.
- **Paper:** *Parse, don't validate* (Alexis King, 2019): don't only look at the data, turn it into a type that can't hold the bad value. It's an essay. *(Proposed: not in either plan.)*

### 6. Let others run while you wait
*Generators, async, and the one line that stops 200 requests.*
- **Opener:** One Python program answers 200 lawyers at a time. A developer adds `time.sleep(1)` to the code that retries a failed call. One evening one call in 20 fails, and a minute later the whole service is taken for dead and restarted.
- **Primitive:** `yield` as a place to stop and be sent something; a tiny scheduler; then `async`, `await`, `gather`, a semaphore, time limits and cancelling. Between two awaits, your code has the whole service to itself. Replay in chapter 30 stands on `send`.
- **Sum:** 200 questions at a time, 10 seconds each: 20 calls finish every second. One in 20 fails, and each failure blocks the event loop for one second. So the loop has to sleep for 1 second in every second, and there's no time left for the other 19.
- **Exercises:** 1. Change the number of calls at once until 100 of them take 10 seconds and the provider allows it. 2. Find the bug: a pause that stops every other request. 3. Fill in the reserve, so that 50 calls can't walk past one budget. 4. Fix the pull request that summarises a customer's bundle. 5. Build a scheduler that runs generators on a clock, with a limit on how many are open.
- **Out loud:** A customer uploads 500 contracts and waits for the summaries: how do you build it, how many calls do you run at once, and what happens when they close the page? When does async not help at all?
- **In the wild:** asyncio, Node.js, and FastAPI's plain `def`. LangGraph's local server raises an error at a blocking call. Temporal's Python workflows run on an event loop of their own, so that the same code replays the same way.

## Part 2. One call

### 7. It isn't finished until it says so
*Stop reasons, streaming, and an answer that's still a draft.*
- **Opener:** A contract summary ends in the middle of a sentence, and gets emailed to the client. The log says 200 OK. That day, 200 of 5,000 summaries were cut off, and the only sign was a field that the program didn't read.
- **Primitive:** Why it stopped, as a set of cases in which only one means finished. A reader that puts events back together from broken pieces. Then the hole: in a stream the stop reason comes last, so the text is a draft until it's there. The page gets start, add, done and failed, and the email waits.
- **Sum:** An 800-token answer, with the first token after 0.6 seconds and 50 tokens a second from then on. Streaming cuts the wait from 16.6 seconds to 0.6. The stop reason still arrives at the end, so for 96% of the time the reader is looking at words that nothing has checked.
- **Exercises:** 1. Choose a limit by the longest good answer. 2. Fill in what to do for each stop reason. 3. Build the reader that puts whole events back together. 4. Fix the pull request from the review. 5. Build `tool_calls`, which never carries out half a request.
- **Out loud:** A lawyer wants the summary on the screen at once, and the client gets the same one by email. How would you build it? The connection dies when 70% is on the screen: what do they see?
- **In the wild:** `stop_reason` in the Claude API and `stopReason` in Bedrock, `finish_reason` and `status` at OpenAI, `finishReason` in Gemini. Server-sent events from most providers. A stream that ends without a reason is left to you.

### 8. A prompt is a specification
*Rules, facts, examples, versions, and a test that can fail.*
- **Opener:** An airline's support agent pays refunds that it shouldn't. The team writes an exact rule, adds ten examples, and tests the prompt on 40 real requests: 40 out of 40. Six weeks later the regulator writes. 5,040 passengers were told no when the airline itself had cancelled their flight.
- **Primitive:** A prompt as a spec: rules that two people read alike, in an order, with their reasons and a way out; facts that code fills in or refuses; the customer's words marked as theirs; examples. Then a version, saved with each answer, and cases. The hole: the rule, the examples and the test all came from the same complaints, so a program that says no to everything passes. The fix: cases drawn by lot, each answer counted by itself, none of them in the prompt, and a case for every line.
- **Sum:** The test has 40 real cases, all from a list of refunds that were paid by mistake, so a program that says no to everything scores 40 out of 40 as well. The prompt wrongly refuses 120 passengers a day. After six weeks that's 5,040 of them, and at $310 each the airline owes $1,562,400.
- **Exercises:** 1. Change how many cases are drawn by lot, until the test has a 95% chance of holding a kind that's 3% of the traffic. 2. Repair a prompt in which two lines fit and the wrong one wins. 3. Fill in `render(template, facts, message)`, which refuses if a fact is missing. 4. Fix the pull request that adds the rule about cancelled flights. 5. Build `release(old, new, cases, ask)`, which says what a change fixed, what it broke, and whether a program that can't read would pass.
- **Out loud:** Our support agent's system prompt has 900 lines, six teams edit it, and every team is afraid to delete anything: what would you do? What belongs in the system prompt, and what doesn't?
- **In the wild:** Prompts live in the repo, or in a tool such as Langfuse, LangSmith or MLflow, which gives them versions and a way back. OpenAI shut its stored prompts down on 30 November 2026, and says to keep them in code.
- **Paper:** *Calibrate Before Use* (Zhao et al., 2021): GPT-3 leaned towards some answers because of its examples, and an empty request shows which way.

### 9. Valid JSON, wrong answer
*Structured output, validation and repair.*
- **Opener:** A model reads 10,000 invoices a day into JSON, and 400 fail the company's own checks. A developer adds a loop that tells the model what was wrong and asks again. The pile is gone the next day, and four weeks later the auditors find 2,000 order numbers that aren't printed on any invoice.
- **Primitive:** The repair loop: constrained decoding for the shape, checks for the values, say what's wrong, ask again, stop after two. The hole: a required field, a check on its form and a loop that asks until it passes make the model invent. Then the ways out: `null`, a check against the page, and stopping when it gives the same answer twice.
- **Sum:** If 4% of 10,000 answers a day fail validation, that's 400. One repair that works as often as the first try leaves 16, and two leave fewer than one. But if 100 of those invoices never had an order number, a loop that needs one makes up 2,000 of them in 20 working days.
- **Exercises:** 1. Choose how many repairs to allow. 2. Find the bug: the repair messages contain the values that would pass. 3. Fill in the check that every value is on the page. 4. Fix the pull request from the review. 5. Build a report that keeps repaired answers apart.
- **Out loud:** Suppliers send 10,000 invoices a day as PDFs, and we want them in the payment system with as few people as possible: how would you build it? The provider guarantees valid JSON: what can still be wrong?
- **In the wild:** Strict schemas at Claude, OpenAI and Gemini, and vLLM on your own machines. Repair loops in Instructor, Pydantic AI and LangChain.

### 10. The model asks, your code acts
*Tools: describe, check, answer.*
- **Opener:** An insurer's agent tells 200 customers that it couldn't book a surveyor. That week, three surveyors turn up at each of those roofs. The booking took 40 seconds, and our code had given up after 30 and called it a failure.
- **Primitive:** A tool is a description, a check and a function. The model asks, your code does, and the answer goes back under the same id. There are three answers: done, not done, and "I don't know, ask again", which needs a key made from what's wanted.
- **Sum:** A booking takes 40 seconds, the tool gives up after 30 and says that it failed, and the model asks 3 times. For 200 roofs that's 600 visits, and 400 of them were for nothing. At $150 a visit, that's $60,000.
- **Exercises:** 1. Change the time limit until no booking is cut off and no customer waits too long. 2. Find the bug: "not done" for a booking that may have gone through. 3. Fill in the schema made from a function's type hints, and the check. 4. Fix the pull request from the review. 5. Build Monday's report, from what happened and not from what was said.
- **Out loud:** Walk me through one tool call from start to finish. A booking takes 40 seconds and your limit is 30: what does the model hear, and why isn't the call's id a good key?
- **In the wild:** Tool use in every provider's API, with several calls at once. LangGraph's `ToolNode` runs them side by side. Repeating a call after a time limit was a reported bug in CrewAI, LangGraph and OpenAI's Agents SDK in late 2026.

### 11. Pay for thinking where it changes the answer
*Reasoning models, effort, a router, and the limit that cuts them off.*
- **Opener:** An insurer moves its help chat to a reasoning model and turns the thinking up as far as it goes. The eval goes up two points, from 92% to 94%. The chat now takes 50 seconds to say "We're open from 9 to 5."
- **Primitive:** An eval split by kind, to see where thinking helps. An effort setting, then a router whose list says which kinds may skip the thinking, with a check on the fast lane's answers. The hole: a token limit counts the thinking, so with a retry and a fallback it throws away the hardest questions and gives them to the weakest model. Turn down the effort and not the limit, and give the whole question one clock.
- **Sum:** 4,000 thinking tokens at 80 tokens a second is 50 seconds before the first word of the answer. Limit each call to 20 seconds and try three times, and the customer waits 60 seconds, you pay for 4,800 tokens, and there's no answer.
- **Exercises:** 1. Set a limit that leaves room for the answer as well as the thinking. 2. Find three faults in a report that's cheaper than the bill. 3. Fill in a comparison that says, for each kind of question, whether thinking helps. 4. Fix the two lanes from the pull request. 5. Build `plan(results, most_seconds)`, which picks the cheapest good setting for each kind, and count what it saves.
- **Out loud:** Our help chat is slow and expensive, and only some questions need careful reasoning: what would you do? Why does a token limit hurt the hardest questions most?
- **In the wild:** Fixed thinking budgets are on their way out. Claude and OpenAI take an effort level, and Gemini a thinking level. LiteLLM has a router that scores questions with rules, and Amazon Bedrock has one for some model families.
- **Paper:** *DeepSeek-R1* (2025): a model learns to reason if it's rewarded for answers that check out.

### 12. You pay for what you send again
*Tokens, the prompt cache, batches, and a bill that you can explain.*
- **Opener:** An insurer's agent works through 1,000 disputed claims a night, for $3,600. With the provider's cache it's $631. Then the team sends the same work by batch, where everything is half price, and the next bill is $2,231.
- **Primitive:** A cost function in whole microdollars, for one call and for a whole run. Four counts that never hold the same token twice. The rule that the start of a request must stay the same. The hole: the cache needs the next request soon, and a batch is cheap because it may come late. Then the bill as four numbers multiplied, and which savings change the answers.
- **Sum:** An agent works through a claim in 50 steps. It starts with 10,000 tokens, and each step adds 1,000, of which it writes 300 itself. Sent again in full each time, that's $3.60. With a cache that's kept for five minutes, it's $0.63. Send the same steps by batch, at half price but ten minutes apart, and it's $2.23.
- **Exercises:** 1. Find how many steps you get for half the money. 2. Find the bug: cached tokens are paid for twice. 3. Build the cost of one call, and of a claim with both discounts. 4. Fix the agent from the pull request, until its ledger agrees with the invoice. 5. Build `explain(before, after)`, which says why the bill has doubled.
- **Out loud:** Your bill has doubled and your traffic hasn't: what do you check? Our agent costs $1.3 million a year: how would you cut that in half without making its decisions worse?
- **In the wild:** Claude, OpenAI and Gemini all have a cache and a batch service. They differ in how long an entry is kept, what it costs to write, and whether `input_tokens` includes the cached ones.
- **Paper:** *Don't Break the Cache* (2026): over more than 500 agent runs with three providers, caching cut the cost by 41% to 80%.

## Part 3. The harness

### 13. Decide how it ends before you start it
*The agent loop, its budgets, and every way out.*
- **Opener:** An agent is asked why a nightly export failed. It looks for a config file that doesn't exist, and looks again. It's still looking in the morning, 10,800 steps and $540 later, and every call had come back without an error.
- **Primitive:** The loop in eight lines, and then its ways out, one at a time: steps, money, time, nothing new for eight steps, a person who cancels. Endings as values with a name, and a hand-over. The hole: a limit on a run isn't a limit on a job, so the budget goes on the job's row, and each call reserves its worst price there first.
- **Sum:** An agent may spend $2 a run. The queue gives a job three tries, and each run may start four helpers with $2 of their own, so a job that can't be solved can cost $30. If that's 20 of the 400 jobs in a night, it's $600 and 72% of the bill.
- **Exercises:** 1. Set the limit so that good jobs finish and hopeless ones stop. 2. Find the exit that's never reached. 3. Fill in `reserve` and `settle`, for a budget that helpers share. 4. Fix the loop from the pull request. 5. Build `try_rule` and `best_rule`, which test a detector on last month's runs.
- **Out loud:** Write an agent loop on the whiteboard. How does it stop? You have a limit of $2, and there's a job on the bill for $30: what happened?
- **In the wild:** The loop is inside every agent SDK, and the limits differ. OpenAI's stops after 10 turns, Vercel's after 20 steps and LangGraph after 10,007 super-steps. Claude's Agent SDK has no limit until you set one.
- **Paper:** *ReAct* (Yao et al., 2022): it had a model reason and act in turns. That beat acting alone. Against reasoning alone it won on one test and lost on another, and the two together did best.

### 14. Don't take its word for it
*A verifier inside a bounded loop.*
- **Opener:** A bank moves 1,000 nightly data jobs with a coding agent. On Monday 871 have passed their tests, after three tries at most. At the end of the month 138 turn out to load wrong amounts, and every one has a green tick.
- **Primitive:** Do, check, say what failed, try again, give up properly. Your own tests on your own copy, and a third verdict, "couldn't check". The hole: a loop finds whatever the check lets through, and the late rounds are mostly jobs that the model can't do. A way to say no, an exam that the model never hears about, a dry run for what can't be undone, and a test of the check itself.
- **Sum:** Of 1,000 jobs, the model can do 750 and gets each of those right 90% of the time. The check misses one wrong job in five. After three tries 871 have a green tick, and 138 of them are wrong. The third try adds 4 right ones and 32 wrong ones.
- **Exercises:** 1. Change the number of tries until the last one still adds more right jobs than wrong ones. 2. Find the bug: nothing ran, and it's green. 3. Build `verify_loop(attempt, checks, tries)`, which sends back only the first failure. 4. Fix the pull request that publishes first and checks afterwards. 5. Build a dry run for SQL that keeps only what a person approved.
- **Out loud:** What makes a good verifier? Your agent makes the tests pass and the feature doesn't work: what happened?
- **In the wild:** Claude Code's Stop hook and Aider run your checks in their loop, and both stop sending the agent back after a while. `terraform plan` and Kubernetes' `dryRun` do the same for infrastructure.
- **Paper:** *SWE-bench* (Jimenez et al., 2023): real bugs from real repos, marked by the project's own tests.

### 15. An error is an instruction
*Tool design, from the model's side.*
- **Opener:** A retailer's support agent may refund up to $200 without asking a person. The team rewrites every error message to say what to do next, and failed calls fall from 22% to 3%. In the same month the agent pays out $432,000 in refunds above its limit, and no person has approved any of it.
- **Primitive:** An error in three parts: what happened, what's true, and the one next step. Tools shaped like the job and not like your API. Results that say what changed, and lists that say they were cut. The hole: a message that gets the model past a typo also gets it past a rule. So the code counts the order and not the call, a person gets the request, and the message says that the model's part is done.
- **Sum:** An agent may refund $200 without a person. Of 90,000 requests a month, 4% are for more, at $480 on average. The error says that $200 is the most, so one time in four (an assumption) the agent sends the refund in pieces: 2,700 calls, every one of them allowed, and $432,000 that no person approved.
- **Exercises:** 1. Choose how many orders a tool may show. 2. Find the tool that says "cancelled" when nothing happened. 3. Fill in `run_tool`, which decides what the model hears when a tool is busy, refuses or breaks. 4. Fix the pull request with the two refund tools. 5. Build `edit(text, old, new)`, which refuses unless there's one place that it can mean.
- **Out loud:** Our agent has a tool called `issue_refund` that returns "OK" or "error": make it safe to use. We have a REST API with 40 endpoints: how do you give it to an agent?
- **In the wild:** Claude's `is_error`, MCP's `isError`, LangGraph's `ToolNode`, and the fixed sentence that the OpenAI Agents SDK sends. Claude Code's edit tool wants the old text to be in the file exactly once.
- **Paper:** *SWE-agent* (Yang et al., 2024): with commands made for it, the same model fixed 18% of a set of real bugs, against 11% with an ordinary shell.

### 16. Sixty tools is too many
*MCP, names that don't collide, and showing tools a few at a time.*
- **Opener:** A support agent does well with 12 tools. A team connects it to four more systems, which makes 60, and changes nothing else. In a week it tells 1,900 customers that their order doesn't exist. Two of the systems had a tool called `search`, and the agent had been looking for order numbers in the help pages.
- **Primitive:** A small MCP server and a client for it. A label in front of every name. A list chosen by hand, and only then a `find_tool`. Then the hole: what the search finds goes in the tool list, at the start of the request, and throws the prompt cache away. So it goes at the end, a gate checks every call, and a fingerprint shows when a tool has changed.
- **Sum:** 60 tools at 350 tokens each, sent on all of 40 turns, is 840,000 tokens of descriptions. With a prompt cache the whole job is $0.49 of input. Show 6 and add what a search finds to the tool list, and it's $0.88, because the start keeps changing. Add it at the end, and it's $0.40.
- **Exercises:** 1. Choose how many tools a search shows. 2. Find the bug: two tools that become one. 3. Fill in the heart of an MCP server, in one function. 4. Fix the pull request from the review. 5. Build `find_tool`, and the number that says how often it finds the right one.
- **Out loud:** We have 40 systems and 600 things that people do in them, and want one assistant for 8,000 employees. How would you give it the tools? The dashboard says that it picks the right tool 97% of the time: of what?
- **In the wild:** MCP dropped its handshake and sessions in the 2026-07-28 revision, so every request stands alone. Tool search with deferred loading is built into the Claude and OpenAI APIs, and Claude Code uses it for MCP tools by default. LangGraph's `ToolNode` keeps the last of two tools with one name.

### 17. Keep the prefix still
*Context I: how the cache shapes a harness.*
- **Opener:** An agent reads supplier contracts in 40 steps, and each step sends 20,000 tokens of rules and tools again. A developer puts the current time on line 1, to help it with notice periods. Every test passes, the answers get better, and the input for one run goes from 45 cents to $3.95.
- **Primitive:** A prefix that never changes: tools, then system, then history that only grows. The front is built once and saved with the job. A date, a new rule or a withdrawn tool is a message at the end, and the code refuses the tool. A test that fails if the start of the request moves. The hole: a perfect prefix also keeps what has stopped being true. A tool says "2 days left" on Monday, a lawyer approves on Thursday, and the history can't be edited.
- **Sum:** An agent takes 40 steps, with 20,000 tokens to begin with and 1,000 more at each step. The input costs $0.45 a run when the prefix stays still, and $3.95 with the time on line 1. With no cache at all it would be $3.16 (at $2 a million, with cache reads at 0.1 of the price and writes at 1.25).
- **Exercises:** 1. Move the breakpoint to where the bill is smallest. 2. Find the bug: the same tools in a different order on each worker. 3. Fill in `first_change(old, new)`, which says where a request moved. 4. Fix the pull request from the review. 5. Build the report that says what the misses cost, and why.
- **Out loud:** The input bill is several times what it was since the last release, and the traffic is the same: what happened? How do you give the model a new instruction in the middle of a job, without losing the cache?
- **In the wild:** Claude caches when you ask it to, for five minutes or an hour. OpenAI does it by itself, from 1,024 tokens on GPT-5.6 and later. A read costs 0.1 of the input price, or 0.05 or 0.025 on the newest Claude models. Editing the tools or the system prompt loses the cache, and on the newest Claude models it can be a 400 error if you send the model's thinking back. Instructions can go in the middle as messages instead, and tool changes too, in beta.

### 18. Leave out the log, keep the rule
*Context II: files, clearing, summaries and pinned facts.*
- **Opener:** A bank's agent moves 300 nightly reports to a new data warehouse, and drops each old table when it's done. It's told to leave the audit tables alone until Friday, and for 29 steps it does. Then the conversation is summarised, and three steps later it drops the first of 14 audit tables.
- **Primitive:** Four ways to cut, from safe to risky: put it in a file and carry a note, clear what can be fetched again, start a fresh conversation, summarise. Facts that are pinned and never summarised. The hole: a rule that was read from a file isn't pinned, gets cleared, and is gone without an error. What can't be undone is checked in the tool. A test that plants a rule and counts how often it survives.
- **Sum:** 300 reports, four steps each, in one conversation that's summarised at 150,000 tokens. With the logs in it, that's 42 summaries. With the logs in files it's 9, and with old results cleared as well, 3. If a summary keeps a rule four times out of five, the rule is still there at the end 0.01%, 13% or 51% of the time.
- **Exercises:** 1. Choose the size at which results go to a file. 2. Find the bug: a summary swallows a question that's still open. 3. Fill in the note that stands in for a long log. 4. Fix the pull request from the review. 5. Build the test that plants a rule and looks for it.
- **Out loud:** Our agent works for hours and forgets what it was told: how would you fix it? The window is a million tokens: why not send everything?
- **In the wild:** The Claude API clears old results or summarises, and OpenAI's summary is encrypted. Deep Agents puts big results in files by itself. Claude Code reads its main rules file again after a summary. None of them knows which of your rules matter.
- **Paper:** *Lost in the Middle* (Liu et al., 2023): facts in the middle of a long context are the ones that get missed.

### 19. Memory that goes stale
*Dated notes, who may renew them, and how to delete them.*
- **Opener:** A phone company's assistant takes notes about each customer, and throws a note away after 30 days. One customer moves from Basic to Pro on 3 March. On 8 June it tells them "that isn't in your plan" for the fourteenth time, and the note that it goes by is seven days old.
- **Primitive:** Three kinds of memory: this call, this conversation, next month. Notes with a subject, the customer's own words and the day they said them. The newest wins, each subject has a limit, and only the customer can renew one. What another system knows isn't noted. Forgetting deletes the source too, and leaves a mark.
- **Sum:** A note is thrown away after 30 days, but every call writes it down again. If a customer rings once a month on average, a wrong note lasts 52 days. If they ring once a week, it lasts 502.
- **Exercises:** 1. Change how old a note may be before it's checked. 2. Find the bug: a newer answer loses to an older one. 3. Build the check that only saves what the customer said. 4. Fix the pull request: a memory that renews, mixes up and brings back its notes. 5. Build a store with `write`, `find`, `history` and `forget`.
- **Out loud:** Give a support assistant with 2 million customers a memory: how would you build it? A customer asks to be forgotten: what do you have to delete?
- **In the wild:** LangGraph keeps a conversation's checkpoints apart from its long-term store, and by its docs reading a note renews it. Claude's memory tool works on plain files that your own code keeps.

### 20. Keep the exception with its rule
*Retrieval I: chunking, an inverted index and BM25.*
- **Opener:** A phone company's assistant answers customers from 8,000 policy documents, and shows the sentence that each answer comes from. In its first month it promises a refund to 412 customers who can't have one, and every quote is real. The policy goes on: "except for annual plans".
- **Primitive:** Splitting where the document itself has joints, with the headings kept on each piece. An inverted index, and BM25 by hand: rare words count for more, repeats and long pages for less. The hole: a piece that's easy to find is too small to answer from, so search paragraphs and send the whole section. A check for what a quote leaves out, and marked sentences that say whether all that was needed arrived.
- **Sum:** Cut documents every 200 words without looking, and a 20-word sentence is cut in two 9.5% of the time: 1,140 of 12,000 exceptions. Another 4,000 have a paragraph of their own, 90 words from the start of the rule to the end of the exception, and the blind cut parts 1,780 of those. Cut at paragraphs, and none of the first kind are parted and all of the second: 4,000 instead of 2,920.
- **Exercises:** 1. Change the overlap until no rule loses its exception, without storing too much. 2. Find the bug: the longest page wins every search. 3. Build the index and BM25 from memory. 4. Fix the pull request from the review. 5. Build `cut(text, most)`, which keeps headings, lists and whole sentences together.
- **Out loud:** How do you choose a chunk size? The answer quoted the policy word for word, and it was wrong: how can that be?
- **In the wild:** BM25 is what Lucene, Elasticsearch and OpenSearch use unless you tell them otherwise, and SQLite has it built in. Postgres's own ranking doesn't know which words are rare. Published tests disagree about the best size of a chunk.
- **Paper:** *The Probabilistic Relevance Framework: BM25 and Beyond* (Robertson and Zaragoza, 2009): why the formula looks like that. *(Proposed: not in either plan.)*

### 21. Two rankings beat one, on average
*Retrieval II: vectors, hybrid, reranking, and how to measure it.*
- **Opener:** A lift maker adds a search by meaning to its search by words, and joins the two lists. On 500 test questions it goes from 57% to 78%. The next day a technician asks about error `E-4012`, and gets ten passages about other errors. The right one was first in the old search, which is still running.
- **Primitive:** Two searches, and the top of each goes to a reranker. Joining by rank comes first, and it has a hole: whatever both searches found goes ahead of what only one of them found. A reranker can bury an exact match too, so the word search's first result keeps a seat. Recall, precision, MRR and NDCG, counted for each kind of question.
- **Sum:** Two searches return 50 passages each, and they're joined by adding up 1 / (60 + rank). Last in both lists scores 0.0182, and first in only one scores 0.0164. So every passage that both searches found, however low, goes ahead of the best one that only one of them found.
- **Exercises:** 1. Choose how many passages the reranker reads, weighing time against recall. 2. Find the bug: two searches that never find the same passage. 3. Write the joining, the cut, recall and MRR. 4. Fix the pull request from the review. 5. Build NDCG, and a report that names the questions that a new search fixes and breaks.
- **Out loud:** Your answers are wrong: how do you tell whether it's the search or the model? Which retrieval number would you put on the dashboard, and why?
- **In the wild:** Elasticsearch, OpenSearch and Azure AI Search join by rank with 60, and Qdrant with 2. Weaviate adds up scaled scores. In pgvector you write the SQL. A cross-encoder is the usual reranker.
- **Paper:** *Reciprocal Rank Fusion* (Cormack et al., 2009): adding up 1 / (60 + rank) did better than the best single ranking and than most other ways of joining. It tuned the 60 on 30 rankings at a time, and not on 2.

### 22. Assume the input is hostile
*Permissions, injection, sandboxes and long-running tools.*
- **Opener:** A wholesaler's support agent reads 500 emails a day, and every email that it writes waits for a person's click. In the test it ignored 99 of 100 hostile messages. One Tuesday, a hotel's last ten invoices turn up with a stranger. The log shows three calls. Each only reads, and the rules allowed each one.
- **Primitive:** A gate in ordinary code: allow what reads or can be undone, ask about what goes out, refuse the rest. A workspace that the agent can't climb out of, a sandbox for code that it wrote itself, and a ticket for slow tools. The hole: a web address carries data, so three calls that only read can leak. Take one of the three away (a stranger's text, private data, a way out), or let the gate remember what the run has read. A yes for one exact call, and an audit log that can only be added to.
- **Sum:** An agent ignores 99 hostile emails in 100. At ten a day, there's a 10% chance that one works today, and 87% that one does within a month of 20 working days.
- **Exercises:** 1. Choose how much the agent may refund without asking. 2. Find the way out of the folder (`../`, the folder next door, a link). 3. Fill in the gate, which remembers what the run has read. 4. Fix the pull request. 5. Build `Approvals`: a yes for one call, in one run, once.
- **Out loud:** We want an agent that reads our customers' emails and answers them: how do you keep a hostile one from doing harm? It can only read, so why are you worried?
- **In the wild:** Claude Code starts in auto mode in a terminal, where a second model checks its commands, and its sandbox is off until you turn it on. Codex runs commands without a network. Claude's web fetch only opens addresses that were already in the conversation. MCP's tasks extension is the start-now-ask-later pattern, and its tool hints are only hints. Access control is asked for in 11 of the 23 Gulf postings we read, and prompt injection by name in 7.
- **Paper:** *Defeating Prompt Injections by Design* (Debenedetti et al., 2025): make the plan before any hostile text is read, and remember where each value came from.

## Part 4. Primitives I: the graph

*The LangGraph school. The state is a value, and it's saved after every step.*

### 23. Hand back the change, not the state
*Updates, reducers, and a counter that said five of five.*
- **Opener:** Five readers look into each company that wants a loan, 2,000 companies a night. On a bad night, 301 summaries say "5 of 5 readers finished" and hold the findings of four at most. The slowest is always missing, and there's no error.
- **Primitive:** State that no step changes. A step hands back an update, and a reducer for each field joins it: replace, add, by key. Three questions for any reducer: the same in any order, the same if an update comes twice, and does it leave its input alone? The hole: findings joined by key and a counter that adds, so a job that runs twice is counted twice. Then a version number, for the same race in a database.
- **Sum:** Five readers work on each of 2,000 reviews, and a counter says when all five are done. On a bad night one reader in 25 is run twice, and is counted twice. So 15% of the summaries, or 301, say "5 of 5" while the slowest reader is still reading.
- **Exercises:** 1. Pick the rule that keeps every source, once. 2. Find the bug: a copy that's only one level deep. 3. Fill in `apply(state, update, reducers)`. 4. Fix the pull request from the review. 5. Build the test that tries any reducer in every order, and with every update twice.
- **Out loud:** Five readers write to one record at the same time: how do you hold what they find? A year later, how do you show what a person knew when they approved?
- **In the wild:** LangGraph writes it as `Annotated[list, add]` on a typed state, and refuses two writes to a field without a reducer. `add_messages` is a reducer that merges by ID. A step that changes the state in place can change a checkpoint that's being saved. Redux has the same rules, and DynamoDB's docs warn about counters that are repeated.
- **Paper:** *Conflict-free Replicated Data Types* (Preguiça, Baquero and Shapiro, 2018): an overview of types whose copies end up the same once they've had the same updates. *(Proposed: not in either plan.)*

### 24. Nodes, edges and cycles
*A graph runner in 30 lines, and where its limit leads.*
- **Opener:** A bank's agent answers 20,000 complaints a month by letter. A second model reviews each one, and a refused draft is written again, at most five times. An auditor finds 754 letters that were refused five times out of five, and all of them had been posted.
- **Primitive:** A table of steps and a table of what comes next, with a runner that walks through them. An edge that asks the state where to go. A cycle, a limit on it, and a named way out for a job that reaches the limit. An approval that says which text it's for.
- **Sum:** A reviewer refuses 40% of 20,000 first drafts. By the average, 205 letters are refused five times out of five. But if 600 of them can't be fixed by any draft, it's 754. And if the limit leads to the post, all of those go out.
- **Exercises:** 1. Choose the limit that the letters team can live with. 2. Find the bug: a loop that isn't getting anywhere goes on, and then sends the letter. 3. Write the runner from memory. 4. Fix the pull request that puts the letters on a graph. 5. Build `problems(nodes, edges, start)`, which checks the drawing before it's run.
- **Out loud:** When is a graph clearer than a `while` loop? How do you stop a cycle that isn't getting anywhere, and where does the job go then?
- **In the wild:** LangGraph's `StateGraph`, `add_node`, `add_edge` and `add_conditional_edges`. Its recursion limit used to be 25, and is 10,007 now. OpenAI's Agents SDK raises an error at its limit, and CrewAI's agents give their best answer.

### 25. Wait for all, retry one
*Super-steps: fan-out, fan-in, and what happens to the other nineteen.*
- **Opener:** A buying team's agent checks 20 suppliers at once before a contract is renewed. One check in twenty hangs, so each gets a limit of a minute, and each report three tries. A quarter of the reports never arrive, and each of those has paid for 60 checks, about 55 of which had worked.
- **Primitive:** A super-step: run every node that's ready on its own copy of the state, wait for them all, merge in a fixed order, and only then move on. Then the retry goes around the branch and not the step, each result is kept as it lands, and the fan-in counts what came back.
- **Sum:** Each of 20 checks hangs one time in twenty, so 64% of the time at least one of them does. If one failure fails the whole step, and the step gets three tries, 26% of the reports are lost. If each check gets the three tries instead, it's 1 report in 400.
- **Exercises:** 1. Find the largest number of checks before half of the reports are slow. 2. Find the bug: one branch can see what another has written. 3. Fill in `merge`, with an error when two nodes write one field. 4. Fix the pull request from the review. 5. Build a super-step over a list of unknown length that keeps what it paid for.
- **Out loud:** Before we renew a contract, an agent should check all of the customer's suppliers, 5 of them or 200: how would you build it? One of ten branches fails: what do you do with the other nine?
- **In the wild:** LangGraph runs in super-steps, and uses `Send` for lists of unknown length. If one node fails, its neighbours' finished work is usually kept. When we tried it on 1.3.6, async neighbours that were still running were cancelled and ran again, and one that finished at the same moment often ran again too, so every step should be safe to do twice. A node with branches of different lengths before it runs twice, unless it waits for a list or is deferred. `gather`, Step Functions, Airflow and Temporal each have another default for the neighbours.
- **Paper:** *Pregel* (Malewicz et al., 2010): compute, wait for everyone, pass messages, repeat. It's the model underneath LangGraph.

### 26. Resume from a checkpoint
*Threads, checkpointers and recovery.*
- **Opener:** A deploy restarts the servers under 40 agents that write a bank's credit reports. All 40 carry on from their last checkpoint and finish on time. Twelve reports say that nothing mentions a lawsuit, and all twelve companies are being sued: the filings were on the old server's disk.
- **Primitive:** Save the state, and what comes next, after each super-step, under the run's id, where any server can reach it. To resume, load the last one. The step that was cut off runs again, so a decision and its deed go in separate steps.
- **Sum:** A 100-step job, with a 2% chance of a crash at each step: 327 steps paid for on average if every crash means starting again, 102 with a checkpoint after each.
- **Exercises:** 1. Change how often it saves, between what a crash costs and what saving costs. 2. Find the bug: the checkpoint is saved before the step's work is done. 3. Build a checkpointer on SQLite with `put`, `latest` and `history`. 4. Fix the pull request: six ways to lose something in a restart. 5. Build the test that kills a run after every step and carries on on a clean machine.
- **Out loud:** What goes into a checkpoint, and what must never? The process dies halfway through a step: what happens when it comes back? The deploy that restarted the servers also changed the graph: what now?
- **In the wild:** LangGraph's checkpointers and `thread_id`. Its durability setting (`exit`, `async` or `sync`) decides whether a step waits until the checkpoint is really on the disk, and `async` is the default. Calling with the same input again starts from the first node, and `None` carries on. In 1.3.6, a run that was waiting at a node that has been renamed ends without an error.
- **Paper:** *A first order approximation to the optimum checkpoint interval* (Young, 1974): save about every √(2 × the time a save takes × the time between crashes).

### 27. Stop and ask
*Interrupts: waiting for a person, and what runs again.*
- **Opener:** An order agent charges the card, asks a person "OK to ship?", and waits. The charge has a key that makes a repeat harmless, as the documentation says. Monday to Thursday it works. The next Monday, 300 customers are charged a second time: $192,000.
- **Primitive:** Stop from the inside of a step, save, end the program, and run the step again from its top when the answer comes. The hole: the key is forgotten after a day, and a person takes a weekend. Then: ask before you act, save what's above the question (`once`), tie a yes to what was shown (`ask`), let a question be answered once (`answer`), and give it an end.
- **Sum:** Of the 1,500 orders a week that need a person's OK, the 300 from Friday are answered on Monday, up to 72 hours later. The payment service forgets the charge's key after 24, so when the step runs again it charges again: $192,000 every weekend, at $640 an order.
- **Exercises:** 1. Choose how long a question may wait, between slow people and a hold that ends. 2. Find the bug: a yes goes to the wrong question. 3. Write `ask` and `answer`. 4. Fix the pull request that charges before it asks. 5. Build the timer that reminds, hands over and closes.
- **Out loud:** How do you design an approval that may take three days? How do you know that the people who approve are looking?
- **In the wild:** `interrupt()` and `Command(resume=...)`. LangGraph's own docs warn that the whole node starts again, and say to check prices and stock afresh after a long wait. Temporal, Step Functions, the OpenAI Agents SDK and the Claude Agent SDK each have their own way.

### 28. Fork the history, not the world
*Time travel, forks and subgraphs.*
- **Opener:** An agent plans a factory's spare parts in 50 steps, and orders 480 pumps where the plant needs 40. An engineer goes back to the step that went wrong, fixes the prompt and runs on from there. The new run says that 40 were ordered, and every check is green. On Tuesday, 480 pumps arrive.
- **Primitive:** The history as a tree. A fork is a new checkpoint with an old one as its parent, in a thread of its own. A search by halves for the step that made the mistake. A subgraph as a step with checkpoints of its own. The hole: the state goes back and the world doesn't, so an old idempotency key makes the fork believe in an order that was never placed, and a new one places a second. A gate that lets a fork look and not touch.
- **Sum:** Try 8 more endings to a 50-step run. From the beginning: 400 steps. From the checkpoint after step 45: 40. But the wrong number was written down at step 31, so all 8 order 480 pumps instead of 40. If each fork has a key of its own, that's 4,320 pumps with the first order, at $900 each: $3.9 million.
- **Exercises:** 1. Pick the step to fork from. 2. Find the bug: a fork changes the run that it came from. 3. Fill in the search for the first bad checkpoint. 4. Fill in the gate that keeps a fork away from real systems. 5. Fix the pull request behind the "Try a fix" button. 6. Build `fork`, `history` and `switch_over` on SQLite.
- **Out loud:** Our agents write to real systems, and an engineer should be able to go back and try a fix: how would you design that? What can't you take back by going back?
- **In the wild:** LangGraph's `get_state_history` and `update_state`, which adds a new checkpoint and leaves the old ones where they were. In the same thread, the newest branch is then the one that the next caller gets. Temporal's reset ends the old run. The Claude Agent SDK forks the conversation and not the files.
- **Paper:** *ACRFence* (Zheng et al., 2026): an agent that's set back to a checkpoint makes up a new ID for its payment, so a pretend bank pays twice. It happened in 10 runs out of 10.

### 29. Same graph, different promises
*Your runner beside LangGraph: what maps, what it adds, and what it leaves to you.*
- **Opener:** A bank moves its dispute agent from a small runner of its own to LangGraph. The graph and the answers are the same, and every test passes. 10,000 jobs a day leave 4 GB of notes, but the database grows by 402 GB a day, and on the fifth day its 2 TB disk is full.
- **Primitive:** The contract test: what you lean on, written down as tests, and run on both runners. The same job on each, line by line. Then what LangGraph leaves to you: a checkpointer, a start that comes twice, a save before the next step, one worker for each job. The hole: small steps, a growing list, full copies and a history that's kept. The ways out: delete when it's done, bigger steps, and saving only what changed.
- **Sum:** An agent job reads 200 records of 2 KB, one a step, and all of its state is saved after every step. That's 40 MB for 400 KB of notes. At 10,000 jobs a day it's 402 GB a day, and a 2 TB disk is full on day 5. Save only what changed, and it's 4 GB a day, before the full copies.
- **Exercises:** 1. Choose how often to save the whole state. 2. Find the bug: a nightly clean-up that empties live jobs. 3. Port a loan job to LangGraph from its description. 4. Fix the pull request from the review. 5. Build `broken_promises`, which says what's wrong with any runner.
- **Out loud:** Two engineers wrote our agent runner, and one has left: should we move it to LangGraph? The database is at 2 TB after a week: what happened?
- **In the wild:** LangGraph saves in the background unless you pass `durability="sync"`, keeps every checkpoint until you delete the thread, and takes the same input twice as something new. `DeltaChannel` (in beta) saves only the changes. It has a suite of contract tests for checkpointers.

## Part 5. Primitives II: durable execution

*The Temporal school. The state isn't saved at all. It's worked out again from what happened.*

### 30. Rebuild the state from history
*Event history, replay, and workflow against activity.*
- **Opener:** The accounting system is down for an hour, and an agent that settles complaints loses nothing: all 1,200 customers are paid exactly once. Two weeks later, 480 payments don't match the books, and those customers have a letter with the wrong amount.
- **Primitive:** A workflow is a function that asks. Each result is recorded in the history, and after a crash the function is run from the top and handed those results. Built as a generator and one SQL table, one failure at a time. Then a key for each step, a choice that's written down before anything acts on it, and a nightly comparison of the bank, the books and the letters.
- **Sum:** The books are down for an hour, and 1,200 complaints each choose, pay and book in one step. Every retry chooses again: 28,615 model calls for 1,200 choices. If two readings of a complaint agree six times in ten, 480 customers have one amount in the bank and another in their letter.
- **Exercises:** 1. Find the worst second for a server to die. 2. Find the bug: the payment is recorded before it's made. 3. Write the engine, `run`. 4. Fix the pull request from the review. 5. Build the comparison that the accountants needed.
- **Out loud:** An agent settles complaints, some wait days for an approval, and we deploy several times a day: how do you make sure that nothing is lost or paid twice? The server is gone: how can a function carry on?
- **In the wild:** Temporal's event history, and the same idea in DBOS, Restate, AWS Lambda durable functions, Azure Durable Functions and LangGraph's functional API. On a replay, Temporal compares an activity's name and number, and not its arguments.

### 31. Same code, same decisions
*Determinism: clocks, randomness and the outside world.*
- **Opener:** A shop deploys a one-word fix at two in the afternoon. At six, 1,900 refunds should get their letters, and all of them stop, with 0 failed on the dashboard. A rollback changes nothing. At midnight they go on by themselves, because one line asks the machine's clock whether it's before noon.
- **Primitive:** Compare the name of each step with the history, and stop loudly if they differ. A clock, random numbers and ids that come from the history. The model in a step. The hole: the names agree and the values don't, so say what a step gave back, and don't work it out again.
- **Sum:** 475 refunds an hour are paid before noon, so 1,900 jobs wait for the bank's report. After one restart they all stop, and they start again by themselves at midnight. Later a return fee goes from 10% to 15% while jobs wait, and there's no error: 1,900 letters say $68 where $72 was paid, and the books are $7,600 out.
- **Exercises:** 1. Set a test up so that it really replays. 2. Find the bug: two values that are read from the wrong clock. 3. Build the check that stops when the code asks for another step. 4. Fix the refund workflow from the review. 5. Guess what Temporal's own Replayer notices, and run it. 6. Build a test that runs finished jobs again with another clock and other settings.
- **Out loud:** After a deploy, thousands of jobs say Running and nothing moves. What happened? Where does a model call go, and why? Why is the quiet bug worse than the loud one?
- **In the wild:** Temporal compares an activity's name and not its arguments. `workflow.now()`, `workflow.random()`, the `Replayer`, and what the Python SDK's sandbox lets through. Restate, DBOS, AWS Lambda's durable functions, Azure Durable Functions and LangGraph's functional API.

### 32. A timeout isn't a no
*Retries, backoff, idempotency and at-least-once.*
- **Opener:** An agent pays 1,500 customers for lost parcels on the last Friday of the month. Every retry carries the same idempotency key, and the payment API honours it. By Monday, each customer has been paid three times.
- **Primitive:** Three failures that look alike from your side: never arrived, failed, worked and the response was lost. A key that's written down before the money moves, and made from the thing that should happen once. Growing waits with jitter, and errors that aren't worth a second try. The hole: a payment and the bookkeeping in one step, an engine that retries for ever, and an API that forgets a key after a day. So stop before they forget, put one thing that can't be undone in each step, and treat "unknown" as a result.
- **Sum:** The books are closed for 63 hours, the payment API remembers a key for 24, and the engine never stops trying. So each of 1,500 customers is paid 3 times. At $240 each, that's $1,080,000 where $360,000 was owed.
- **Exercises:** 1. Change the number of tries, so that they outlast a night and end before the key is forgotten. 2. Find the bug: a new key is made for every try. 3. Fill in the function that says how long to wait, and when to stop. 4. Fix the pull request that pays and keeps the books in one step. 5. Build a payment endpoint that charges once per key, however often it's asked. 6. Build the morning check that compares what was approved, sent and booked.
- **Out loud:** Our agent pays 10,000 claims a day, and the payment API sometimes times out: how do you make sure that no customer is paid twice? The other side doesn't take an idempotency key: what now?
- **In the wild:** Temporal retries activities for ever by default: after 1 second, then 2, then 4, up to 100. LangGraph's `RetryPolicy` and Claude's SDK stop after three tries. Stripe keeps a key for at least 24 hours, Adyen for 7 to 14 days.

### 33. Four kinds of timeout
*Timeouts, heartbeats and cancellation.*
- **Opener:** A bank promises reports within two hours, and an agent writes each in half an hour. On the last day of the quarter there's a fifth too much work. From six in the evening, 60 busy agents finish nothing at all.
- **Primitive:** The engine's watchman: a limit on one try, on the silence between heartbeats, on the whole job and on the queue, each added because the one before wasn't enough. A heartbeat's answer that tells the work to stop. Tidying up when it's cancelled, and a purchase that's allowed to end. What's allowed for the queue and for one try has to fit into the promise.
- **Sum:** 60 agents need 30 minutes for a report, so they can write 120 an hour, and each is promised within 120 minutes. Ask for 144 an hour, and by the evening every report is begun with 25 minutes left. Not one is finished, and that costs $360 an hour.
- **Exercises:** 1. Set the limit on the queue, so that nothing is begun too late. 2. Find the bug: a heartbeat with no news in it. 3. Fill in `overdue`, with all four limits. 4. Fix the pull request from the review. 5. Build a report that can be cancelled at any moment.
- **Out loud:** An agent needs half an hour, and we've promised two: what happens on the last day of the quarter? Somebody presses cancel during a purchase: what happens?
- **In the wild:** Temporal's schedule-to-start, start-to-close, schedule-to-close and heartbeat. Run and idle timeouts for each async node in LangGraph. Celery's soft and hard limits, `activeDeadlineSeconds` in Kubernetes, deadlines in gRPC.

### 34. Sleep for 30 days
*Durable timers, schedules, and what to do about the runs that were missed.*
- **Opener:** "Remind the customer in 30 days" was written as `sleep(30 * 86_400)`. The service is deployed twice a week. After six months it has sent 18,000 requests, and not one reminder.
- **Primitive:** Write down the moment that a wait ends, and let a loop look for the ones that are due. A timer is an event in the history and a row in a table. Before acting, look at the world again. A schedule gives each run a name, and each run starts where the last one stopped.
- **Sum:** A job runs every hour, reads the last hour's letters one at a time, and is skipped if the last run is still going. At 580 letters an hour and 6 seconds each, a run takes 58 minutes and every letter is read. At 620 it takes 62, so every second run is skipped, and 7,440 letters a day are never read.
- **Exercises:** 1. Change how many letters are read at once, so that no run is still going when the next one is due. 2. Find the bug: a weekend's outage loses every reminder that came due in it. 3. Fill in the rule for a job that runs once each working day, whatever the clocks do. 4. Fix the pull request. 5. Build a wait that ends when the answer comes or when the time is up, and that replays the same way.
- **Out loud:** How do you wait 30 days inside a function? A schedule fires while the last run is still going: what should happen?
- **In the wild:** `workflow.sleep` for up to years, and Temporal's Schedules, which skip a run that overlaps unless you say otherwise. The limits elsewhere: 15 minutes in SQS, a year in Step Functions, 24.8 days in a browser's `setTimeout`.

### 35. Talk to a running job
*Signals, queries, updates, and a yes that says to what.*
- **Opener:** A supervisor reads $180 and goes on to approve it. In between, the customer writes again and the agent raises the refund. The bank pays $1,860. No message was lost, and each one arrived once and in the right order.
- **Primitive:** Three ways in, built on a history: tell it something (signal), ask it something (query), ask for a change and hear what became of it (update). An approval that carries what the person saw, and a payment made from a copy of it. A job that lives as long as the customer does.
- **Sum:** A supervisor has a case open for 12 minutes before saying yes, and a waiting case changes once every four hours on average. Then 4.9% of the yeses are for something else than what was read. At 2,000 approvals a day, that's 98, every day.
- **Exercises:** 1. Choose how long a case may stand still. 2. Find the bug: a query that changes something. 3. Fill in an approval that takes a yes, a no, or silence until Thursday. 4. Fix the pull request from the review. 5. Build an approval that needs two people for the big ones.
- **Out loud:** 2,000 refunds a day need a person's approval: how would you build it? The amount changes while they're reading: what now?
- **In the wild:** Signals, queries and updates in Temporal. LangGraph's `interrupt` and `Command(resume=...)`. `send` and `recv` in DBOS, signals and awakeables in Restate, external events in Azure's Durable Functions.
- **Paper:** *Loopjacking* (Kumar, 2026): a yes to one action, used for another. *(Proposed: not in either plan.)*

### 36. Undo in reverse
*Sagas, compensation and child workflows.*
- **Opener:** A company's travel agent books 1,000 trips a day, and when one booking in a trip fails, it cancels the others. The June report says that all 2,882 failed trips were undone. Then the suppliers' invoices arrive, with 288 bookings for trips that no longer exist.
- **Primitive:** For each step, write down how to undo it before doing it. When something fails, undo in reverse, and keep at it, because an undo can fail too. "Nothing here" isn't the same as "nothing will come": a slow booking can arrive after its own cancel. A child job that's asked to stop with its parent, and not killed.
- **Sum:** Five bookings, each fine 98% of the time: 9.6% of trips need something undone. At 1,000 trips a day that's 96 a day, and 2,882 a month. If one in ten of them failed because a booking was slow, and it goes through after the cancel, that's 288 bookings a month for trips that don't exist: $57,600 at $200 each.
- **Exercises:** 1. Choose when to cancel a second time. 2. Find the bug: the undo is recorded after the step. 3. Write the hotel's side, which remembers a cancel. 4. Fix the pull request from the review. 5. Build `Saga`, which survives a crash at any moment.
- **Out loud:** How do you roll back something that touched three other companies? What if the undo fails? The cancel says that there's nothing to cancel: are you done?
- **In the wild:** A plain `try` and a list in Temporal, a `Saga` class in its Java SDK, an `error_handler` for each node in LangGraph, and a fence in Seata that refuses a late step. Temporal's child workflows have a rule for what happens when the parent closes.
- **Paper:** *Sagas* (Garcia-Molina and Salem, 1987): a long job made of small ones, each with its own undo.

### 37. Ship a fix to a six-week-old job
*Continue-as-new, and versioning running work.*
- **Opener:** A pension company's agent moves members' old pensions, eight weeks for each. In March it's told to ask each week whether the member still wants it. No job fails, and in May 72 members who had said no have had their money moved: $2.7 million.
- **Primitive:** Decide which code an old job gets: the version that it began with, or a note in its history that says where the new code begins. In a loop that note needs a new name each time round. And give a long job a new history now and then.
- **Sum:** Temporal stops a history at 51,200 events or 50 MB. At 6 events an activity and two activities a step, the events last 4,266 steps. But if each model call is given the whole conversation, 2 KB longer each time, the 50 MB are full at call 224, and the warning comes at call 100.
- **Exercises:** 1. Choose how many calls one history gets. 2. Find the bug: a message that arrives during the handover is lost. 3. Write `patched`, so that old runs and new ones both replay. 4. Fix a pull request that would stop some jobs and quietly fail others. 5. Build the report that says which open jobs will get the fix.
- **Out loud:** A job has been running for six weeks, and you need to ship a fix: how? When do you continue as new? How would you know that the fix has reached the running jobs?
- **In the wild:** Temporal now recommends Worker Versioning first, with each run pinned to the build it began on, and patching for the runs that outlive a build. In its Python SDK a patch that has said no once says no for the whole run.

### 38. Never pay from a checkpoint
*Checkpoints or an event history, your engine beside the real ones, and both together.*
- **Opener:** An agent works out refunds for a wholesaler, a manager approves them, and the bank pays. A manager approves $1,850 on Tuesday, and on Wednesday the customer gets $8,140. The history says approved, the checkpoint says $8,140, and both are correct. It happens 110 times a month.
- **Primitive:** A small engine with the whole agent in one activity, then each step an activity, then pointers, then notes saved under their step's number: a durable engine on the outside, and an agent with checkpoints on the inside. The hole: a try that ran out of time is still working, and the approval holds a pointer. Decisions go into the history by value, and the first save of a step stays. Then one layer that tries again, old jobs that meet new code, and the two schools in one table.
- **Sum:** An agent's conversation grows by 20 KB a step, and each step is an activity that's given all of it. After 40 steps the event history is 17 MB. At step 71 it passes 50 MB, where Temporal stops the job, with only about 430 of the 51,200 events that it allows.
- **Exercises:** 1. Choose how much goes into one activity, between a crash that costs too much and a history that's too big. 2. Find the bug: a step is paid for twice, and the second note replaces the first. 3. Fill in the check that stops an old checkpoint in new code. 4. Fix the pull request from the review. 5. Build the audit that compares what was approved with what the bank paid.
- **Out loud:** An agent settles 500 claims a day, a manager approves, and then we pay: how do you build it so that nothing gets lost? Isn't that too much for 500 claims a day?
- **In the wild:** LangGraph 1.3.6 skips a step that no longer exists, and the job ends without an error, though its docs say that the run fails. Temporal's replay goes on under the new name, and stops if a step that's already done doesn't fit. DBOS and AWS Lambda call their records checkpoints, and replay them. Temporal's LangGraph plugin is now a package of its own, `temporalio-langgraph`, and gives each node's activity the whole state. Its External Storage (in public preview) keeps big values out of the history.

## Part 6. Many jobs at once

### 39. Lend the job, don't give it away
*Job queues, leases, and answers that never arrive.*
- **Opener:** An insurer runs 2 million claim files through a model over a weekend. The report says 98% accurate, and the biggest claims aren't in it. The queue paid for each of them three times and threw all three answers away.
- **Primitive:** The lease: lend work for a limited time, number each loan so that a late worker can be refused, and renew when the work is long. Built as one SQL table, one failure at a time. Then an outbox, a check that each value is in a real quote, and a report that counts every file.
- **Sum:** A file takes 45 seconds to read, the lease is 30, and nobody renews it. After three tries the file is set aside: 3 answers paid for, and none kept. If 2% of 2 million files are that long, that's $18,000 for nothing, and 30% of the bill.
- **Exercises:** 1. Choose a lease by its longest silence. 2. Find the bug: an outage and a hopeless PDF are counted alike. 3. Fill in `claim`, `renew` and `save`. 4. Fix the pull request from the review. 5. Build Monday's report, with the files that never finished in it.
- **Out loud:** Two million scanned claim files, twelve fields from each, and we'll run it again when the prompt gets better. How would you build it? The claims system has the answer and the worker died before writing that down: what now?
- **In the wild:** Visibility timeouts in SQS, acknowledgement deadlines in Pub/Sub, share groups in Kafka, heartbeat timeouts in Temporal, run leases in LangSmith's Agent Server, leader election in Kubernetes. `SELECT ... FOR UPDATE SKIP LOCKED` in Postgres.
- **Paper:** *Leases* (Gray and Cheriton, 1989): permission that expires by itself. *(Proposed: not in either plan.)*

### 40. A fresh context for each helper
*Several agents: orchestrators, handoffs and child runs.*
- **Opener:** A bank's agent reads the credit files of 20 borrowers. With a helper for each file, the bill drops from $4.20 to 42 cents, and the summary says that no borrower depends too much on one customer. Seven of them sell to the same carmaker, and when it stops paying, $210 million in loans is in trouble at once.
- **Primitive:** `spawn`: a tool with another run inside it, and an empty conversation. A brief that code fills with the rules, a report that says how it ended, and a count of what wasn't read. The hole: short reports from separate contexts lose what's small in each piece and large in the sum, so helpers report facts and the verdict is made once. Then a purse that's handed down, cancelling that reaches the helpers, one writer, and the handoff.
- **Sum:** One agent reads 20 files of 10,000 tokens and carries each one to the end: 2.1 million tokens, or $4.20. Twenty helpers with a fresh context each: 210,000, or $0.42. But each was told to name only customers above 20%, and 7 borrowers sell 11% to 19% to the same carmaker: $210 million of $500 million in loans, 42%, and not a word about it.
- **Exercises:** 1. Choose how many letters each helper gets. 2. Fill in a brief. 3. Add up the loans behind each customer. 4. Fix the pull request from the review. 5. Build `spawn`, with a budget and a way to stop.
- **Out loud:** 900 borrowers and two pages for the loan committee: would you use several agents? The summary says there's no concentration risk: how do you know?
- **In the wild:** Subagents in Claude Code, `as_tool()` and handoffs in the OpenAI Agents SDK, subgraphs in LangGraph, the `task` tool in Deep Agents, child workflows in Temporal. All of them start a helper fresh, and none knows what it left out.
- **Paper:** *Building Effective Agents* (Anthropic, 2024, an essay): begin with the simplest thing that works, and keep the orchestrator for jobs whose parts you can't predict.

### 41. Wait first, then choose
*Rate limits, back-pressure and fairness.*
- **Opener:** A service reads contracts for 200 law firms. At nine, one uploads 1,000. At 9:01 another asks one question, and waits 20 minutes for the answer. The queue takes turns, so the question was next, and the dashboard says that it waited one second.
- **Primitive:** A token bucket that all machines share, which takes out the worst case and gets the rest back. A wait that's worked out for each customer, so that the queue can say no, or when. Turns by tokens, and no saving up. And the order: a worker waits for room first, and chooses a job second.
- **Sum:** The limit lets 25 contracts a minute through. 500 workers take jobs in turns, so a new customer's question is next out of the queue, and then it waits behind about 490 contracts that other workers already hold: 20 minutes.
    and: 25 contracts a minute
    and: 40 minutes for all of them
    and: The other 975 are refused
    and: 167 questions a minute instead of 435
    and: 10 million tokens a minute
    and: 5% of the tokens
    and: only about 8 calls are open
    and: behind about 490 other workers
    and: 500 questions a minute, at 6 seconds each, is 50 workers
    and: 100 seconds
    and: costs $85, or $42.50 by batch
    and: 97% of the day's questions
    and: That's 30% of the customers
    and: 96 million tokens
    and: 96 minutes behind
- **Exercises:** 1. Find your part of a limit that two teams share. 2. Find the bug: two machines take from one bucket at the same moment. 3. Work out what a full system says to each customer. 4. Fix the pull request from the review. 5. Build a queue that serves customers in turn, with weights.
- **Out loud:** One firm uploads 1,000 contracts at nine: design it so that the other 199 don't notice. You're limited by tokens a minute, and you don't know how long an answer will be: what do you do? What should a full system say?
- **In the wild:** SQS fair queues, fairness keys in Temporal, priority and fairness in the Kubernetes API, LiteLLM's priorities, and Celery's `rate_limit`, which still has the hole. Providers differ on whether `max_tokens` counts.
- **Paper:** *Fairness in Serving Large Language Models* (Sheng et al., 2023): count the tokens that each client has had, serve the one with the fewest, and lift a client that was away.

### 42. Reconnect without losing events
*Streaming out of a durable run.*
- **Opener:** A bank's agent works for two hours, and its page survives tunnels and reloads, because every event has a number and the page asks for whatever came after the last one it saw. Of 400 runs a week, eight stop at a question that the page never showed. The question is in the database, as number 14. The page has 13 and 15.
- **Primitive:** An event stream: saved first, numbered in the order that it becomes visible, and read from a cursor. A heartbeat event that tells a quiet job from a dead connection. How the run stands, for whoever is too far behind, and for everything that must not be missed.
- **Sum:** In each run an event is saved every 2.5 seconds, and saving a question takes 50 milliseconds longer. So 2% of the questions are overtaken and never seen: 8 a week out of 400. Of all 1,152,000 events that's 0.0007%, so the dashboard says 99.999%.
- **Exercises:** 1. Change how many events are kept. 2. Find the bug: after a retry, the same words appear twice. 3. Fill in `save_event` and `events_after`. 4. Fix the pull request from the review. 5. Build a page that never misses one.
- **Out loud:** The browser reloads in the middle of a two-hour run: what does the user see? Where do the tokens go while no page is open? A sequence gives you numbers in order: why isn't that enough?
- **In the wild:** `Last-Event-ID` in server-sent events, and in LangSmith's Agent Server. Workflow Streams in Temporal's Python SDK. The event history of Claude's Managed Agents. `starting_after` in OpenAI's background responses.

### 43. Divide by the jobs that worked
*Traces, percentiles, and what to put on the dashboard.*
- **Opener:** A freight company's agent fills in 2,000 customs declarations a day. The team moves it to a cheaper model: a run costs a third less, none ends with an error, and the bill falls by 23%. Six weeks later the customs desk asks for five more clerks, and a declaration costs four times as much as before.
- **Primitive:** Spans inside a trace, written when the work starts. One trace for a job, however many runs it takes and however long it sleeps. Percentiles, for the job and not for the run. An outcome that comes from outside. All the money, people included, divided by the jobs that worked.
- **Sum:** A new model costs 10 cents a run and not 15, and on one job in ten, nine tries in ten fail. Per job that worked, that's 13 cents against 16. Pay the clerks who finish the rest, at $7.50 each, and it's 67 against 16. The cheap one costs four times as much.
- **Exercises:** 1. Pick the percentile that sees the trouble. 2. Find the span that never ends. 3. Work out each span's own time. 4. Fix the pull request: a record and a dashboard that look good on a bad day. 5. Build `by_customer(runs, outcomes, clerk_cents)`, with the worst customers first.
- **Out loud:** What do you put on the first dashboard? A customer says "it was slow yesterday": what do you do next?
- **In the wild:** OpenTelemetry, with its conventions for model calls. LangSmith, Langfuse and others draw the tree for you, and leave the outcome to you.
- **Paper:** *The Tail at Scale* (Dean and Barroso, 2013): ask 100 machines that are each slow once in a hundred, and 63% of requests are slow. *(Proposed: not in either plan.)*

### 44. Test the backup before you need it
*The model gateway: routing, fallback, circuit breakers and hedging.*
- **Opener:** A shop's model provider has a bad hour. The gateway moves all 3,000 refund requests to a second provider, and not one fails. By evening, 540 refunds have been paid that a person should have looked at first.
- **Primitive:** The model gateway, built one failure at a time: one shape for every provider, a fallback, a circuit breaker with a half-open state, and a hedge. All of them only ask whether an answer came. So fall back to a route (model, prompt version and settings, tested together for one job), or to the same model run by others, or wait. A count of decisions for each route. One section on what goes on behind it: continuous batching, the KV cache, quantization.
- **Sum:** The first model sends 20% of 3,000 refund requests an hour to a person, and the backup sends 2%. A bad hour on the backup lets 540 through that a person should have seen. Hedge 5% of the calls to it, and that's 27 in every ordinary hour, or 8,100 in a month of ten-hour days.
- **Exercises:** 1. Choose when the second copy goes out. 2. Find the bug: one team's bad requests switch the provider off for all. 3. Fill in the circuit breaker, with a look that can get lost. 4. Fix the pull request from the review. 5. Build the count for each route, and the report that splits them.
- **Out loud:** Five product teams use three model providers, and customer chat must never wait because of a batch job. Design the gateway. Your backup's answers: how do you know that they're any good?
- **In the wild:** LiteLLM's cooldowns and fallbacks, OpenRouter's choice of provider, Portkey, Bedrock's cross-region inference, hedging in gRPC. Limits on how fast your traffic may grow. A switch of model means an empty cache, and thinking that may get dropped.
- **Paper:** *PagedAttention / vLLM* (Kwon et al., 2023): gaps in the memory for the KV cache limit how many requests fit at once.

### 45. Ship it, and take it back
*Containers, releases, rollbacks and tenants.*
- **Opener:** At noon, a one-word change to a prompt goes to the customers of 400 shops. By three, refunds have doubled, and the team goes back to the old version in under a minute. Over the next five days, the version that they took back pays twice as many refunds as before.
- **Primitive:** A release: image, prompt, model, tools and settings under one name, never edited. A small group first, the same people each time. The release is written on each run, so going back is two decisions: what the next run gets, and what happens to the ones that are asleep. Then what can't be taken back: one customer's data kept from another's by the database, and data that mustn't leave the country. A container, a pipeline and a deployment to Cloud Run.
- **Sum:** From noon to three, 1,800 runs start on a release that refunds 60% where the old one refunds 30%. By three, 600 of them have been decided, and 180 of the refunds are too many. The team goes back, and the 1,200 that are asleep still finish on the new one: 360 more.
- **Exercises:** 1. Choose the size of the first group. 2. Find the bugs: a customer gets a different version on each visit. 3. Fill in `take_back`, which moves the sleeping runs or holds them. 4. Fix the pull request from the review. 5. Build `verdict`, which says stop, wait or wider.
- **Out loud:** We run a support agent for 400 shops, and change its prompt every week: how do you release a change, and how do you take it back? A provider retires your model next month: what's your plan?
- **In the wild:** Temporal's Worker Versioning leaves pinned runs on the bad version until you move them, and LangGraph runs every thread on the newest code. Cloud Run, Argo Rollouts and Unleash choose who goes first, and know nothing of runs. Row-level security in Postgres.

## Part 7. Evals

### 46. Start every try from scratch
*Your first eval: tasks, trials and graders.*
- **Opener:** A bank tests an agent that blocks stolen cards: 50 real messages, five times each, and a script looks in the test bank after every try. The card is blocked in 238 of 250 tries. In the first month, one customer in five hears "your card is blocked", and it isn't.
- **Primitive:** A task, a trial and a grader that compares the whole bank with how it should look. Tasks where nothing should happen. A clean start for each try, a third result for tries that crashed, and a list of what changed between two versions. A sample drawn by lot and marked by people, where no database knows the answer. The hole: five tries share one test bank, so one good try pays for all the ones after it, and the more you test, the better it looks.
- **Sum:** An agent blocks the right card in 80% of its tries. At least once in five tries, that's 99.97%. Every time in five, it's 33%. And if the five tries share one test bank, the report says 95%, because a card that has been blocked once stays blocked.
- **Exercises:** 1. Find how good one try has to be, if five in a row must come out right. 2. Fix the grader that can be talked into a yes. 3. Fill in the three scores, from more tries than k. 4. Fix the pull request from the review. 5. Build an eval that runs its tries at the same time, keeps errors apart from failures, and shows whether the tries were separate.
- **Out loud:** You've just joined, the agent goes live in six weeks, and there are no evals: what do you do? It passes 95%: do you ship it?
- **In the wild:** Inspect, promptfoo, LangSmith and τ²-bench all repeat a task. They differ in what they do with a try that crashed, and none can reset a system of yours. promptfoo once served five repeats from its cache.
- **Paper:** *τ-bench* (Yao et al., 2024): it introduced pass^k, and grades by comparing the whole database. An agent with more than 60% of the shop tasks right got fewer than 25% of them right eight times in a row.

### 47. Run the old one again
*Noise, sample size, and telling a change from luck.*
- **Opener:** The old prompt gets 80 of 100 tasks right and the new one gets 84, so it ships on Monday. On Thursday an engineer runs the old prompt once more, with not a word changed, and it gets 84 too.
- **Primitive:** A margin round a score, and one round a difference. The same tasks for both versions, looked at pair by pair. One number for each task, however often it's tried, and a bootstrap that draws tasks. How many you need before you begin, and one pile to choose on and another to test on.
- **Sum:** 80 out of 100 means "somewhere from 72 to 88". Two prompts are equally good, and each gets ten tries at 100 tasks. Count that as 1,000 tasks, and the eval finds a winner about one time in four. With a hundred tries each, it's 7 times in 10, and that wrong answer costs $2,000. Count tasks, and it's 1 in 20.
- **Exercises:** 1. Choose the number of tasks before you begin. 2. Find the bug: ten tries at one task counted as ten tasks. 3. Fill in what was fixed, what broke, and how often coins would do that. 4. Fix the pull request from the review. 5. Build the bootstrap for tasks in families.
- **Out loud:** Twelve teams change prompts in our assistant every day, and we test them on 300 tasks. Your score went up two points: do you ship it? You can only afford 50 tasks: what can you still learn?
- **In the wild:** Inspect averages a task's tries before it works out a margin, and has Wilson's interval, the bootstrap and clusters. LangSmith and Braintrust repeat tasks and show what got better and worse, and promptfoo repeats them. The margin of the difference is mostly left to you.
- **Paper:** *Adding Error Bars to Evals* (Miller, 2024): paired comparisons, margins for questions that come in families, and how many you need, for language models.

### 48. Grade the grader
*Model judges, and calibrating them.*
- **Opener:** A model marks every answer that an insurer's assistant gives. It passes 90% of them, and 95% once a new version is out. An auditor reads a few hundred, and finds that the wrong ones have doubled. That judge had been tested, and it agreed with the experts 94 times in 100.
- **Primitive:** The calibrated judge: one yes-or-no question, with the evidence beside it, and a third pile for whatever it can't decide. Experts mark 200 of the same answers, and you count its two kinds of mistake, each by itself. Every new version needs fresh marks, and people read some of what the judge passed.
- **Sum:** Of 20,000 answers a day, version 1 gets 2,000 wrong, and the judge passes 3 in 10 of those. Version 2 gets 4,000 wrong in a new way, and it passes 9 in 10. The share that it passes goes up, from 90% to 95%. The share that's right goes down, from 90% to 80%. (It fails 1 right answer in 30, both times.)
- **Exercises:** 1. Choose a pile that a rubber stamp can't pass. 2. Find the bug: a judge's shrug counts as a yes. 3. Fill in the two kinds of mistake, kappa and the correction. 4. Fix the pull request from the review. 5. Build the decision to ship, from 400 marks for two versions, with its margin.
- **Out loud:** Our assistant answers 20,000 policy questions a day, and we ship a new version every two weeks. How do you know that it isn't getting worse? Your judge agrees with your experts 94 times in 100: is that good?
- **In the wild:** Inspect, promptfoo, Ragas, LangSmith, MLflow on Databricks, Google Cloud and Langfuse all have a model judge. They differ in what they do with a verdict that they can't read, and in how much they help you to mark the judge.
- **Paper:** *Judging LLM-as-a-Judge* (Zheng et al., 2023): judges go for the first answer, and for the longer one. It looked for a taste for their own writing as well, and couldn't tell.

### 49. Outcome before path
*Judging retrieval and agents.*
- **Opener:** A retailer tries a cheaper model for its refund agent. The eval falls from 82% to 31%, so the old one stays. Months later an engineer reads the 138 failed runs, and in 112 of them the customer had got the right refund. The test had insisted on the old model's steps.
- **Primitive:** Compare the world before and after the run. A few rules for the path, for what must never happen, and a number for cost. The hole: a strict ending, strict rules and half the tasks refusals all reward an agent that says no, so the score goes up while twice as many customers are turned away. Report the two halves apart, beside an agent that does nothing. Then score the search and the model separately.
- **Sum:** The page is found 80% of the time and used correctly 95% of the time: 76%. Buy a model that never misreads a page, and you get 80%. That's the ceiling. Get the search to 95% and keep the model that you have, and you get 90%.
- **Exercises:** 1. Choose the mix of tasks, so that doing nothing can't pass. 2. Find the bug: a check that insists on one order of steps. 3. Fill in whose fault it was, and what each repair could bring. 4. Fix the pull request from the review. 5. Build a grader for a coding agent: the end of the run, three rules for the path, and the cost.
- **Out loud:** Would you grade an agent on its steps or on its result? How do you test something that moves real money? The score went up and so did the complaints: what happened?
- **In the wild:** Google's ADK, AgentEvals, AgentCore, promptfoo and Ragas compare tool calls for you. τ²-bench compares databases, and SWE-bench runs tests. Your own database is yours to check. Retrieval has its own numbers, from chapter 21.
- **Paper:** *τ-bench* (Yao et al., 2024): marks a support agent by the database that it leaves behind.

### 50. Read a hundred failures
*Error analysis: sorting failures into types.*
- **Opener:** An assistant that reads contracts gets 700 of 1,000 questions right. The team spends a month improving the search, and the score goes from 70% to 72%. Then one engineer reads 100 of the 300 failures. In 60 of them the search had found the right page, and the model had ignored it.
- **Primitive:** Read about a hundred, picked at random. In each, write down the first mistake that was never put right, and not the last. Group the notes afterwards, and give each type a question that decides it. Then the hole: many runs have a second mistake waiting, so the biggest type is worth much less than its count.
- **Sum:** A type of failure that's behind 3 in every 100 has a 95% chance of turning up if you read 100 failed runs. If you read 10, it's 26%. And a type that comes first in 60 of the 100 isn't worth 60 of them: in this chapter, fixing it brings the score from 70% to 78%, and not to 88%.
- **Exercises:** 1. Change how many you read, until the rare types turn up. 2. Read four failed runs, and find the first mistake in each. 3. Fill in a table of failure types against the step where they happened. 4. Fix the pull request from the review. 5. Build a plan that finds two fixes which need each other.
- **Out loud:** 30% of runs fail: walk me through finding out why. The biggest type is 60 of 100: if we fix it, do we go from 70% to 88%?
- **In the wild:** A spreadsheet, or a small page of your own. LangSmith Insights and Braintrust Topics group runs by themselves, Langfuse and Microsoft have guides, and Inspect Scout puts one question to every run.
- **Paper:** *Which Agent Causes Task Failures and When?* (Zhang et al., 2025): the best method for finding the step that decided a failure was right 14% of the time.

### 51. See the test fail first
*Quiet signals, a sample worth reading, and failures that become tests.*
- **Opener:** A power company's team turns 40 real failures a week into tests. After ten weeks all 400 pass before every release, and the same complaints come back. Run on the versions that got those customers wrong, 290 of them pass.
- **Primitive:** Quiet signals (asking again, calling, walking away), which say where to read and are never a score. Some from each group, and some that look fine. A failure that becomes a test for good, with stand-ins that keep the shape of what they replace. And it has to fail on the version that failed.
- **Sum:** 400 tests were made from real failures. In 250 of them, the failure went out with the customer's details. Another 60 only go wrong one time in three, and were run once, so 40 of those passed. That's 290 tests that pass on the version that failed. Run it 8 times, and a failure like that shows up 19 times in 20.
- **Exercises:** 1. Read enough from each group that a common failure can't hide. 2. Find the signal that also fires when people are happy. 3. Replace a customer's numbers, and keep what made them fail. 4. Fix the pull request from the review. 5. Build the weekly number, with what the signals don't show.
- **Out loud:** 10,000 conversations a week, and thumbs-down is at 0.1%: how do you make it better every week? How do you use customers' data for evals, and what mustn't you do?
- **In the wild:** Langfuse, LangSmith, Braintrust and Phoenix can all turn a trace into a test. Some fill in what the assistant said as the right answer. Deciding which traces are worth it is still your job.

### 52. A gate that people trust
*Evals in CI, shadow runs and A/B tests.*
- **Opener:** An energy supplier's test was red two times out of three, usually over nothing, and everybody skipped it. The team mends it, so that it only blocks a version that's clearly worse than the last one. Twelve weekly releases go out, all green, and the share of right answers has gone from 92% to 80%.
- **Primitive:** The eval gate. Run a version against itself to see how far the score moves, and block what's worse than that. A short list of what must never happen. A smoke suite on every change, and the big one at night. The hole: each step is inside the noise, so keep an older version that people have read, and run it every time. Then a shadow run with its tools swapped, and an A/B test with its end fixed beforehand.
- **Sum:** Every release is 1 point worse than the last, and the gate blocks at 3. Twelve of those in a row all pass 70% of the time, and 92% right has become 80%. Compare with January's version as well, and it's caught by the fourth week 94% of the time.
- **Exercises:** 1. Choose the line that's quiet when nothing's wrong and still catches a bad version. 2. Find the shadow run that really sends the email. 3. Fill in what to do next with an A/B test, on any day. 4. Fix the gate from the pull request. 5. Build a shadow run, and choose the chats that people read.
- **Out loud:** Our support assistant changes 25 times a day, and it can give customers money: design what happens between a change and all of our customers. Offline says better and the A/B test says worse: which do you believe?
- **In the wild:** promptfoo, Braintrust, Langfuse, MLflow and LangSmith can all turn a build red, and each means something else by "worse". Istio and SageMaker copy real requests to a second version, and know nothing about its tools. GitHub's Scientist does it in code.

## Part 8. Changing the model

### 53. Train the habit, look up the fact
*What a prompt, a lookup and training each change, LoRA in a page, and a model that remembers June's prices.*
- **Opener:** A supplier trains its quoting model on 4,000 old quotes, so that it writes like the best people on the sales desk. On 1 July the prices go up. For three weeks, 270 quotes a day go out with June's price. July's was in the prompt every time, and the test still says 99%.
- **Primitive:** What each one changes: prompts for what you want, a lookup for what's true, training for how it's done. Guess, measure, nudge. LoRA as two thin matrices beside a frozen one. Then the hole: an old answer with no price row beside it teaches the price as well. Let code write the number, or make up the facts in the examples. The swap test, which changes the fact in the prompt and sees whether the answer follows.
- **Sum:** A model that writes 3,000 quotes a day was trained on old quotes about the best-selling parts, which get 60% of the questions. Then 30% of prices go up. That's 540 quotes a day where it remembers an old price. If it goes by memory in half of them, 270 are wrong, with the right price in the prompt each time. If a third are accepted, at $40 too little, that's $3,600 a day, and $54,000 in 15 working days.
- **Exercises:** 1. Choose the smallest rank that's good enough. 2. Find the bug: it keeps the round that knows the examples by heart. 3. Fill in one LoRA layer that begins by changing nothing. 4. Fix the pull request that turns old quotes into examples. 5. Build the choice between a trained model and a newer one with a prompt.
- **Out loud:** Our sales desk sends 3,000 quotes a day in its own style, and we have all the old ones: should we fine-tune? You fine-tuned, and a better base model came out: now what?
- **In the wild:** OpenAI ended self-serve fine-tuning on 15 December 2026, and Fireworks takes no new managed jobs. Google Cloud, Bedrock (its own Nova models), Microsoft Foundry and Together still do. PEFT and vLLM for doing it yourself.
- **Paper:** *LoRA* (Hu et al., 2021): freeze the model, and train a tiny fraction beside it.

### 54. A smaller model for the same job
*Distillation, synthetic data and small models.*
- **Opener:** A shop sorts a million support tickets a month for $20,000. A small model, trained on the big one's answers, does it for $3,000, and is right more often: 96%, up from 94%. The fraud desk used to get 19,700 of 23,000 fraud reports. Now it gets 7,400.
- **Primitive:** The dull fixes first: caching, and a one-word answer. A cascade: the small model goes first, and passes up what it isn't sure of. Good answers from a big model, filtered by a check, used to train the small one. The filter, the test and the confidence all see the same examples, so count what the filter refuses. The idea behind training against a verifier.
- **Sum:** A million jobs at 2 cents: $20,000. Send them all to a small model at a tenth of a cent, and pass on the 10% it can't do: $3,000.
- **Exercises:** 1. Change how sure the small model must be before it keeps a ticket. 2. Find the bug: the same customers in the training data and the test. 3. Build the filter that keeps count of what it refuses. 4. Fix the script that trains the sorter. 5. Ask several times, and keep only the answers that pass a check.
- **Out loud:** How would you cut the cost of this feature by ten? What can go wrong when you train on a model's own output? Are we allowed to?
- **In the wild:** Read the provider's terms before training on its output. Many don't allow it for a competing model, and one doesn't allow it for replacing its own. OpenAI closed its self-serve fine-tuning in December 2026.
- **Paper:** *DeepSeek-R1* (2025) again: the big model's worked answers, taught to small ones.

## Part 9. The interview

### 55. What each round tests
*The loop mapped, and what the postings ask for.*
- **Opener:** An engineer passes two coding rounds and a system design. Then "tell me about an eval you wrote" gets an answer without a number in it, though they had written one, with 60 questions, and it had stopped a bad prompt. The interviewer writes "no evidence of evals", and it's a no.
- **Primitive:** For each round: what they want to find out, one true story with a number for it, and which chapters it leans on. The average that hides an empty round. What Python alone won't cover, and enough TypeScript to read it. Asking about a visa early, because 32 of the 38 postings we read don't mention any help.
- **Sum:** Five rounds, and you'd pass each of them 80% of the time: 33%, if every round has to be a yes. If the company forgives one weak round, 74%.
- **Exercises:** 1. Match ten questions to their rounds. 2. Find why a script threw away 32 good jobs. 3. Work out the loop, and which round is worth your next ten hours. 4. Fix the script that decides what to say in an interview. 5. Build your own table: each posting's asks against your evidence.
- **Out loud:** Tell me about yourself, in ninety seconds. Why this company?
- **In the wild:** See [the postings and interviews we read](research/postings-and-interviews.md). We found no account of an interview in the Gulf that we could read, so the chapter mustn't claim to know. Dan's own will be the first.

### 56. Every box goes into the sum
*Needs, primitives, failures, evals and cost, in that order.*
- **Opener:** A candidate designs an assistant that answers questions from a company's data warehouse. They agree on an answer within 30 seconds, and then add three sensible fixes. At the end the interviewer asks how long people wait on a Monday morning, and it's an hour.
- **Primitive:** The method. Needs, with four numbers in the corner and an envelope sum for the busiest hour. Primitives, the fewest that carry one job. Failures, by asking at each arrow what if it's slow, dead, twice or wrong. Evals. Cost, and then the corner again. The hole: each fix changes the sum, and the sum was done before them. The way out is to need less: signed numbers for most questions, and care where it counts.
- **Sum:** 12,000 questions a day, and a quarter of them come between nine and ten on a Monday. At 8 seconds for each query, that's 7 at once in a warehouse with room for 10. Ask everything in three ways and it's 20, so the last to come waits for 60 minutes. The average for the day would have fitted exactly.
- **Exercises:** 1. Find how many questions can be asked in three ways. 2. Fill in `at_once` and `last_wait`, for three systems. 3. Find the need that a cache has broken. 4. Fix the pull request: a sum that says the design fits. 5. Build `afford`, which chooses the fixes that catch the most and still fit.
- **Out loud:** Our 20,000 employees ask the data team for numbers, and wait days for them. Build something that they can ask instead. Design an assistant for a bank's call centre: what do you ask first, and what would you leave out of version one?
- **In the wild:** Google's non-abstract design, Amazon's readiness review, Kubernetes' questionnaire, and two guides for candidates. They disagree about doing sums early. OpenAI and LinkedIn have both written about an assistant like this one.
- **Paper:** *A Proof for the Queuing Formula: L = λW* (Little, 1961): how many are inside is how fast they arrive, times how long they stay. *(Proposed: not in either plan.)*

### 57. Settle it before the model reads
*Two designs worked through: a support assistant, and questions over ten million documents.*
- **Opener:** A railway company's assistant answers from 10 million documents. It only searches what each person may open, the newest revision wins, and every answer quotes its source. In its first quarter it gives 2,600 answers from withdrawn work instructions, all of them to contractors, and every quote is real.
- **Primitive:** The method from chapter 56, twice. Ordinary code settles who's asking, what they may see, which version is in force and whether this kind of question is open, before the model reads a word. The hole: filter by person and then take the newest, and "newest" becomes "the newest that you can see". So settle the revision first, for everyone, and ask about the person second. Whoever can't open the one in force gets its owner's name, and never the old text.
- **Sum:** Contractors ask 1,000 questions a day about work instructions, and 4% of those are about one whose newest revision they can't open. That's 40 answers a day from a withdrawn document, and 2,600 in a quarter of 65 working days.
- **Exercises:** 1. Choose how many answers to mark before a kind of question may open. 2. Find the bug: a kept answer goes to a person who may not see it. 3. Fill in `settle`, which decides what the model may read. 4. Fix the pull request from the review. 5. Build the report that asks as each kind of person, and the gate that reads it.
- **Out loud:** Design a support assistant that can give refunds. Design questions over ten million documents, in Arabic and English, for people who may not all see everything.
- **In the wild:** Bedrock's managed knowledge bases filter by a copy of the permissions and then ask the source again. Azure AI Search filters by a copy. A filter outside the vector query runs afterwards in Elasticsearch and OpenSearch. As far as their documentation says, which revision is in force is left to you.

### 58. Hold nothing while you wait
*Three designs: a week-long research agent, a runtime for coding agents, and the workflow engine underneath.*
- **Opener:** There's room for 200 sandboxes, and the busiest hour needs 150. One Monday, 400 tickets arrive at nine. By ten, 200 coding agents have finished writing. By five there have been 800 runs, and not one change has come out.
- **Primitive:** The method from chapter 56, three times: short for the research agent, in depth for the coding agents, and the engine as five tables. Before a job waits it saves its work, gives back what it holds and writes down what it waits for. The deadlock when it doesn't, the answer that comes too early, and the green tick that gets old.
- **Sum:** 800 tickets a day need 83 sandboxes at once if a job gives its sandbox back while it waits for people, and 583 if it holds on. In a room for 200, 199 tickets that hold one sandbox and ask for a second are done in 110 minutes. 200 of them never finish.
- **Exercises:** 1. Choose how long an agent holds on to its sandbox after a question. 2. Find the bug: an answer that comes before the job has gone to sleep. 3. Build a check that reads a design and says whether it can freeze. 4. Fix the pull request: a runtime that holds a sandbox while it waits. 5. Design the tables of a small workflow engine, in SQL.
- **Out loud:** Design a runtime for coding agents that take tickets and work for up to an hour. Design a workflow engine for agents, and tell me why not to use Temporal.
- **In the wild:** Trigger.dev, Airflow, Temporal, Celery, four sandbox products, and an open bug in Hatchet: the call to give a slot back succeeds, and the slot stays taken. `tiny-shop` is the second of these designs.
- **Paper:** *System Deadlocks* (Coffman, Elphick and Shoshani, 1971): the four conditions that a deadlock needs. Holding one thing while waiting for another is one of them.

### 59. Break it before they do
*Forty minutes with a blank file, and two hours with an AI assistant.*
- **Opener:** "Write a rate limiter: ten requests a minute for each customer. You've got 40 minutes." The code works on the first run. The round is lost at minute 35, when they ask what happens with two servers.
- **Primitive:** Ask until there are three examples. Get the smallest version running by about minute 16. Then break it yourself, out loud: the edge of the minute, "no" without a time, the crowd that comes back, two servers. Then the newer kind of round, two hours with an AI assistant: read what it wrote, compare it with a slow version, and list what you checked. The same routine for retry with backoff, replay, BM25, a streaming parser, a context compactor and a worker pool, which are built in their own chapters.
- **Sum:** 1,000 clients are rate-limited in the same second, and all wait exactly 10 seconds: 1,000 come back at once. Spread at random over those 10: 100 a second.
- **Exercises:** 1. Spread a crowd until no second is too full. 2. Find two bugs in a parser for partial JSON. 3. Fix the pull request: a limiter for two servers. 4. The rate limiter, in 40 minutes. 5. Write the tests that catch seven wrong limiters. 6. Prepaid credits, in four levels that change the rules. The two-hour build is under "Your turn", because no machine can mark it.
- **Out loud:** Talk me through this code as if I'd just joined. Which test would you write next?
- **In the wild:** Sierra and Applied Intuition both have a two-hour build followed by a demo. Anthropic and Datadog forbid AI in live rounds unless they've told you otherwise. The rule can change from one round to the next, so ask.

### 60. Show the evidence
*Take-homes, an unfamiliar codebase, stories, CV and portfolio.*
- **Opener:** A take-home's README says that 38 of 40 answers are right. The interviewer types the command from the README and gets 34. The code hasn't changed, and the candidate didn't lie.
- **Primitive:** Something beside each claim that a stranger can open in two minutes. A recording, so that it runs without a key. Several runs, with the run in the key. The hole: an eval, one change at a time and keeping the best turn luck into a claim. The fix: questions held out from the start, asked once. A README with the failures and what was left out, inside the time limit. A check that each number in a CV is in a results file. Then a strange codebase (follow one request, ask what remembers, cut the path in half), six true stories, one CV line and the page behind it.
- **Sum:** 15 prompts are equally good, and each gets 85% of 40 questions right. The best of them scores 38 or more 53% of the time. Run it again and it scores 34.
- **Exercises:** 1. Change the number of questions until luck adds less than 5 points. 2. Repair a recording that passes a gap off as a wrong answer. 3. Fix the pull request that picks the luckiest run and publishes the API key. 4. Find the bug behind two tickets in a small codebase you've never seen. 5. Build `doubts(claims, sources)`, which says what a stranger would doubt in a CV.
- **Out loud:** Walk us through what you built: how do you know that it works? Tell me about something that went wrong, and was your fault.
- **In the wild:** promptfoo and Inspect save a model's answers, and keep each repeat apart. In promptfoo that was a bug until December 2023, and the cache was off for repeats until April 2026. Sierra, Applied Intuition and Datadog say that you'll be asked about what you built.
- **Paper:** *The Leaderboard Illusion* (Singh et al., 2025): testing many versions in private and showing the best one biases a leaderboard. Its operators say that the effect is small and fades.

## The shelf

One page of the site: papers and essays that last, and that a senior interview may touch. Each appears as one optional line in its chapter.

| Chapter | Paper or essay | The one idea, or the number |
| --- | --- | --- |
| 2 | *The Curious Case of Neural Text Degeneration* (Holtzman et al., 2019) | Top-p, under the name nucleus sampling. The likeliest text is bland, and repeats itself |
| 4 | *Attention Is All You Need* (Vaswani et al., 2017) | A model made of attention alone, where every token looks at every other |
| 5 | *Parse, don't validate* (Alexis King, 2019) | Don't only look at the data. Turn it into a type that can't hold the bad value. **Proposed** |
| 8 | *Calibrate Before Use* (Zhao et al., 2021) | Examples push a model towards some answers, and an empty request shows which way. **Proposed** |
| 11, 54 | *DeepSeek-R1* (2025) | Reasoning trained by rewarding answers that check out, then distilled into small models |
| 12 | *Don't Break the Cache* (2026) | Caching cut the cost of agent runs by 41% to 80%, with three providers |
| 13 | *ReAct* (Yao et al., 2022) | Reasoning and acting in turns. It already describes a model that can't get out of its loop |
| 14 | *SWE-bench* (Jimenez et al., 2023) | Real bugs, marked by the project's own tests |
| 15 | *SWE-agent* (Yang et al., 2024) | The same model with commands made for it: 18% of a set of real bugs fixed, against 11% with an ordinary shell |
| 18 | *Lost in the Middle* (Liu et al., 2023) | Recall is U-shaped: the middle of a long context gets missed |
| 20 | *The Probabilistic Relevance Framework: BM25 and Beyond* (Robertson and Zaragoza, 2009) | Rare words count for more, and long pages for less. **Proposed** |
| 21 | *Reciprocal Rank Fusion* (Cormack et al., 2009) | Join lists by adding up 1 / (k + rank). No scores to compare, and nothing to train |
| 22 | *Defeating Prompt Injections by Design* (Debenedetti et al., 2025) | Plan before any hostile text is read, and track where each value came from. 77% of tasks solved, against 84% without protection. **Proposed** |
| 23 | *Conflict-free Replicated Data Types* (Preguiça, Baquero and Shapiro, 2018) | Copies that have had the same updates end up the same, without asking each other. **Proposed** |
| 25 | *Pregel* (Malewicz et al., 2010) | Super-steps and message passing: the model underneath LangGraph |
| 26 | *A first order approximation to the optimum checkpoint interval* (Young, 1974) | How often to save: √(2 × the time a save takes × the time between crashes). **Proposed** |
| 28 | *ACRFence* (Zheng et al., 2026) | Set an agent back to a checkpoint and it does the same thing again under a new ID, so the other side can't tell that it's a repeat. **Proposed** |
| 35 | *Loopjacking* (Kumar, 2026) | A person approves one action, and the system uses the yes for another. **Proposed** |
| 36 | *Sagas* (Garcia-Molina and Salem, 1987) | A long job undone in reverse, one explicit step at a time |
| 39 | *Leases* (Gray and Cheriton, 1989) | Permission that expires by itself. **Proposed** |
| 40 | *Building Effective Agents* (Anthropic, 2024, essay) | Workflows against agents, and the simplest thing that works |
| 41 | *Fairness in Serving Large Language Models* (Sheng et al., 2023) | Count the tokens that each client has had, and serve the one with the fewest |
| 43 | *The Tail at Scale* (Dean and Barroso, 2013) | One slow in a hundred, times 100 machines, is 63% slow. **Proposed** |
| 44 | *PagedAttention / vLLM* (Kwon et al., 2023) | Gaps in the KV cache's memory limit how many you can serve |
| 47 | *Adding Error Bars to Evals* (Miller, 2024) | Questions that come in families can make the honest margin three times as wide |
| 48 | *Judging LLM-as-a-Judge* (Zheng et al., 2023) | Judges favour first place and length |
| 46, 49 | *τ-bench* (Yao et al., 2024) | Mark a support agent by the database that it leaves behind. Over 60% of the tasks right once, and under 25% right eight times in a row |
| 50 | *Which Agent Causes Task Failures and When?* (Zhang et al., 2025) | The step that decides a failure is the earliest one that, put right, would have saved the run. The best method found it 14% of the time. **Proposed** |
| 53 | *LoRA* (Hu et al., 2021) | Freeze the model, train a tiny fraction beside it |
| 56 | *A Proof for the Queuing Formula: L = λW* (Little, 1961) | How many are inside is how fast they arrive, times how long they stay. **Proposed** |
| 58 | *System Deadlocks* (Coffman, Elphick and Shoshani, 1971) | A deadlock needs four things at once, and one is holding something while you wait for more. **Proposed** |
| 60 | *The Leaderboard Illusion* (Singh et al., 2025) | Test many versions, show the best, and the score is partly luck. The leaderboard disputes how much. **Proposed** |

All but one are papers, and the other is an essay. The ones marked **Proposed** weren't in either plan. There's room for one or two more essays, and none has earned it yet.

## The Rosetta page

The other companion page. One table, filled in as chapters are written.

| The primitive | Yours | LangGraph | Temporal | Others |
| --- | --- | --- | --- | --- |
| Joining updates (23) | `apply` | reducers | your own code | |
| Running in parallel (25) | the super-step runner | super-steps, `Send` | `asyncio.gather` in a workflow | Pregel |
| Surviving a crash (26, 30) | checkpointer, `replay` | checkpointer | event history and replay | Restate, DBOS |
| Asking a person (27, 35) | `interrupt`, `signal` | `interrupt`, `Command(resume=...)` | signal, update | |
| Going back (28) | `fork` | `update_state` on an old checkpoint | reset a workflow | |
| Trying again (32) | backoff, and an idempotency key | a node's retry policy | an activity's retry policy | |
| Timeouts (33) | four limits | run and idle timeouts for a node | four timeouts, and a heartbeat | |
| Waiting for days (34) | `sleep_until` | something outside it | timers, Schedules | cron |
| Undoing (36) | `Saga` | your own nodes | `try`, and a list | |
| New code, old jobs (37) | `patched` | your own care | Worker Versioning, patching | |
| Sharing the work out (39) | a queue with leases | its server | task queues | SQS, Postgres |
| Helpers (40) | `spawn` | subgraphs | child workflows | |

## The words

Which chapter explains which word, so that no two explain the same one, and none is used before its time. What they mean is in [book/glossary.txt](book/glossary.txt), for the chapters that are written and for the words that those borrow from the others.

It's a plan like the rest. When a chapter turns out to need another word, or not to need one of these, change its row. `tools/check.py` makes sure that the glossary agrees.

| Chapter | Words |
| --- | --- |
| 1 | model, harness, agent, worker, runtime, eval, AI engineer |
| 2 | token, logit, temperature, softmax, sampling, context window, top-p sampling, greedy decoding, logprobs, top-k |
| 3 | embedding, dot product, cosine similarity, nearest neighbour, floor, vector index |
| 4 | attention, attention head, causal mask, prefill, decode, KV cache |
| 5 | type hint, dataclass, boundary validation, coercion, schema |
| 6 | generator, coroutine, event loop, semaphore |
| 7 | stop reason, streaming, server-sent events, time to first token |
| 8 | system prompt, prompt template, few-shot example, prompt version, ablation |
| 9 | structured output, constrained decoding, repair loop |
| 10 | tool, tool schema, tool result |
| 11 | reasoning model, reasoning token, reasoning effort, router |
| 12 | microdollar, batch API, prompt cache |
| 13 | agent loop, step budget, cycle detection |
| 14 | verifier, verification loop, dry run |
| 15 | actionable error, truncation |
| 16 | Model Context Protocol, namespace, tool search |
| 17 | prefix, cache hit rate, cache breakpoint |
| 18 | offloading, compaction, pinned fact |
| 19 | working memory, thread state, long-term memory |
| 20 | chunking, overlap, inverted index, BM25 |
| 21 | hybrid search, reciprocal rank fusion, recall, precision, reranker, MRR, NDCG |
| 22 | prompt injection, permission gate, workspace, sandbox, audit log |
| 23 | state, lost update, update, reducer |
| 24 | node, edge, conditional edge, cycle, recursion limit |
| 25 | super-step, fan-out, fan-in |
| 26 | checkpoint, thread, checkpointer |
| 27 | interrupt |
| 28 | time travel, fork, subgraph |
| 29 | contract test, durability mode, delta |
| 30 | workflow, activity, event history, replay, durable execution |
| 31 | determinism, non-determinism error, replay test |
| 32 | idempotency key, exponential backoff, jitter, at-least-once |
| 33 | schedule-to-start, start-to-close, schedule-to-close, heartbeat, cancellation |
| 34 | durable timer, schedule, overlap policy, watermark |
| 35 | signal, query, Temporal update, entity workflow |
| 36 | saga, compensation, child workflow, parent close policy |
| 37 | worker versioning, patching, continue-as-new |
| 38 | activity boundary, hybrid runtime |
| 39 | lease, fencing token, dead-letter queue, polling, outbox |
| 40 | orchestrator, subagent, handoff, context isolation |
| 41 | token bucket, back-pressure, fair queuing |
| 42 | event stream, cursor, heartbeat event |
| 43 | trace, span, percentile, cost per success |
| 44 | model gateway, circuit breaker, hedged request, continuous batching, quantization |
| 45 | release bundle, container image, canary rollout, row-level security, tenant isolation |
| 46 | task, trial, grader, pass@k, pass^k |
| 47 | confidence interval, paired comparison, statistical power, bootstrap |
| 48 | model judge, position bias, rubric, calibration, false alarm, false pass, Cohen's kappa, faithfulness |
| 49 | trajectory, outcome grading, component eval |
| 50 | error analysis, failure mode |
| 51 | implicit signal, stratified sample, eval flywheel |
| 52 | eval gate, CI, smoke suite, shadow run, A/B test |
| 53 | fine-tuning, loss, overfitting, LoRA, adapter, rank |
| 54 | teacher, student, distillation, synthetic data, cascade, data leakage |
| 55 | interview loop, scorecard, debrief |
| 56 | design round, envelope sum |
| 57 | pre-filtering |
| 58 | deadlock, merge queue |
| 59 | fixed window, sliding window, test oracle |
| 60 | recording, held-out question, evidence pack |
