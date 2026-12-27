# Style

How to write this book. The way of teaching comes from *A Harness for a Goldfish*. The story doesn't: Dan cut the island and its cast after the pilot, on 26 December 2026.

**[Chapter 39](book/chapters/39.md) is the model.** On 27 December 2026 Dan asked for a deeper kind of chapter, and that's the first one. Read it before you write anything. The other 59 still have the older, shorter shape, and they change only when Dan says so.

## Who's reading

A working software engineer who wants a senior AI engineer's job. They're new to AI and not to engineering. The second reader is a hiring manager who skims one page for two minutes. Neither should have to decode anything: **call every thing by the name it has at work.**

The job they want is most likely at a large company with a great deal of data, which is putting language models to work on it. So reach for the situations that such a company has: millions of documents, systems older than the team, a report that goes to a director, an auditor, a person who has to approve, and rules about where data may go. Models make things up, and somewhere in the chapter the reader should learn how they'd find out.

So there are no characters, no made-up world and no running story. A model is *the model*, and *it*.

**A chapter isn't finished when the reader knows how the thing works.** It's finished when they can close the page and say:

- what the pattern is, and what goes wrong without it
- where they'd use it, and where they wouldn't
- what breaks first, and what that costs
- what's wrong with a colleague's version of it
- what they'd say when an interviewer pushes

## The opener

Every chapter opens with a concrete production situation or failure in 2 to 4 sentences, never with a textbook definition or a trick riddle.

> A 40-step agent starts with a 20,000-token system prompt and tool list. Someone puts the current timestamp on line 1 so the model knows what day it is. Every test passes, the answers look great, and the input bill jumps nearly 9x.

- **It stands alone.** You can paste it into a post on X and it makes sense to an engineer who has never seen the book.
- **It has a number, or a thing that broke.** Preferably both—and every number used in the first code block must be stated in the prose first.
- **Orient before puzzling.** On chapter 1 or any multi-component overview, establish what the system is before asking the reader to guess or calculate.
- **It's typical, and we don't pretend it's news.** These are realistic incidents, written as examples. Never hint that one happened at a named company, or to Dan, unless it did and there's a public write-up to link to.

## Ten rules for teaching

1. **Open with a concrete production incident, never a definition or a cute riddle.**
2. **Guess before you're told.** An `ask` box stops the reader on a genuinely non-obvious question: "Guess before you read on." The answer comes straight after.
3. **Idea first, name second—for the chapter's main primitive.** When contrasting three or four components side by side (like model, harness, runtime, eval), name each piece up front so the reader isn't decoding stacked riddles. Every bold term is defined once and goes on the *Words you've met* page.
4. **The words you need, at the door.** Two to four terms from earlier chapters that this one really leans on. You choose them.
5. **Build it a few lines at a time, then name the big one.** First a queue in one table. Only then: this is what SQS does, and here's what it leaves to you.
6. **A sum that surprises.** 99% a step over 30 steps is 74%. Numbers, not adjectives. Every sum is in `tools/sums.py`, and an assumption is always stated.
7. **Tables of cases.** "The history ends with / It means / So." If the reader has to hold three cases in their head, draw the table.
8. **Where it breaks down.** Every chapter says what its small version leaves out, and when the idea is the wrong one.
9. **Chapters lean on each other.** The last lines raise the problem that the next chapter solves.
10. **As long as it needs.** Reading time isn't a limit. Cut whatever breaks the flow, and never cut depth to save minutes. One to three things to play with, each for something that the reader should find out for themselves.

## Sentences

- Short, direct and technical—like a staff engineer explaining it to a colleague at a whiteboard, not a storybook narrator. If a paragraph can't be posted on its own, ask whether it needs to be there.
- Say *you* to the reader. Use contractions naturally.
- Name the actor plainly (*a developer*, *the worker*, *the engine*, *the team*) instead of vague storybook subjects (*Somebody*, *Nobody*).
- Use normal modern punctuation: skip choppy commas before *and* in short two-part clauses ("checks it and moves on", not "checks it, and moves on").
- Use the real term: *checkpoint*, *event history*, *worker*, *idempotency key*. Explain it once, then use it.
- An analogy is allowed for one sentence if it's shorter than the explanation. It never comes back.
- Give numbers with units and assumptions: "at $2 a million input tokens".
- Prices, speeds and versions go out of date, so give them with a date.
- No teasing riddles, no jokes at the reader's expense, and no hype.
- British spelling (*colour*, *behaviour*), except where the reader will search for the term: *tokenizer*, *authorization*, *quantization*.

### Voice

Say what happens, to what, and what it costs. Then say what you think.

| Instead of | Write |
| --- | --- |
| Leases provide time-bounded ownership semantics. | Lend the file for 30 seconds. If the worker goes quiet, the file comes back. |
| It is important to consider workers becoming unresponsive. | The worker dies. What does the row say? |
| This significantly increases cost. | That's $18,000, and not one answer. |
| There are trade-offs around lease duration. | The price is that after a crash the file waits for six minutes. Over a weekend that's nothing, and I'd stop right there. |
| Tokens ensure that stale writes are rejected. | A never had to work out that it was late. It showed an old number, and no row matched. |

- **Take a side,** and say what would change your mind. "I'd use a table. I'd change my mind if a file turned into several steps."
- **An opinion is fine. An invented experience isn't.** Never write "when I ran this in production".
- **One idea to a sentence.** If a sentence has two new things in it, it's two sentences.
- **Leave out the sentence that says what the next sentence will say.** No "let's look at", no "as we saw".

### Flow

Dan's first complaint about the old chapters was that they jump: "suddenly, there's the jump, and I see some code in there which I have to read, and I don't know the sequence." These rules are the answer.

- **A problem, an idea, a few lines, and what still goes wrong.** In that order, every time. What still goes wrong is the next step's problem.
- **Never explain a fix before the reader has seen the thing break.**
- **The sentence before a program says what to look for. The sentence after it says what it showed.**
- **A program shows only what's new.** Lines that the reader has already seen are still run, but hidden (`#~`). 24 lines is the most, and about 12 is better.
- **Nothing is used before it's introduced:** not a word, not a column, not a number.
- **A heading says what happens.** "The worker dies", not "Lease semantics".

### Definitions

A definition says what the thing is, in everyday words, and then **what it saves you from**. If the reader has to look up a word in it, it isn't finished.

> **idempotency key.** An ID that you send with a request, to make sure that sending it twice only counts once. If the first try did go through, the other side knows the ID, and gives you the first result again instead of charging the card twice.

It used to say "A key created once per logical intention and sent on every retry". Dan's answer: "Per logical intention, what does it even mean?"

Try it on a friend who builds websites. Words like *semantics*, *mechanism*, *primitive* and *logical* are a sign that you're describing the idea of the thing, and not the thing.

### Words

| Say | Rather than |
| --- | --- |
| the model | the AI, *he*, *she* |
| job, run, step | task (which means an eval task, from chapter 46) |
| what it cost | spend, cost profile |
| use | leverage, utilise |
| strong, or a number | robust, powerful, seamless, production-grade |
| *(leave it out)* | simply, just, obviously, of course, note that |

### Examples to reuse

Five systems turn up all through the book, so that a reader doesn't have to learn a new one each time. They're examples, and they have no story.

| System | Good for |
| --- | --- |
| **A support agent** that can issue refunds | Side effects, approvals, idempotency, evals |
| **A coding agent** that fixes a failing test | Verifiers, tools, sandboxes, context |
| **A research agent** that runs for days | Durability, timers, streaming, helpers |
| **Document Q&A** over contracts and policies | Retrieval, permissions, Arabic and English |
| **Claim files** at an insurer, 2 million of them | Queues, cost, extraction, made-up values, reports that leave things out |

**Checkpoint, event history, trace.** These three are easy to mix up. A *checkpoint* (chapter 26) is a copy of the state after a step. An *event history* (chapter 30) is the append-only list of what happened, and the state is rebuilt from it. A *trace* (chapter 43) is for people to read, and nothing is ever rebuilt from it.

## The shape of a chapter

```text
Chapter N, from part P: <part title>
<Title>                      a claim, in plain words: "Lend the job, don't give it away"
<Sub>                        what it covers
[words you need first]       two to four, from earlier chapters
Opener                       an incident, in 2 to 4 sentences
[ask]                        how can that happen?
[the pattern]                a card: the problem, the idea, when to think of it, when not to,
                             and where you've met it
Build it until it breaks     one failure at a time. Each fix leaves the next problem
The hole                     sensible pieces that go wrong together, the sum, and sliders
Is it right?                 how you'd know that the model made something up
When to reach for it         the options and what each costs, then situations to choose for
[in the wild]                what real systems call it, and what they leave to you
Where it breaks down         roughly in the order you'll meet it
Read this code               a pull request to review, and then a real one
In the interview             the pattern in a minute, then a design question with follow-ups
Your turn                    from memory, with answers behind a reveal
Hands on                     four to six exercises
The last lines               the problem that the next chapter solves
```

The middle part (from *Build it until it breaks* to *Is it right?*) can have other headings, and more or fewer of them. The rest is the same in every chapter, so that a reader can find their way back. A blank one is in [book/chapter-template.md](book/chapter-template.md), and how to write each part is in [book/README.md](book/README.md).

### The pattern

Five lines, and always the same five, so that one pattern can be compared with another. A reader who sees only the card should know when to think of it. Name everyday systems where they've met it already.

### Build it until it breaks

List the failures before you write a word, and put them in an order where each one is left over from the fix before it. If two steps could swap places, the chain is broken, and the reader will feel a jump there.

Then look for **the hole**: pieces that are each sensible, and go wrong together. That's what a senior engineer is paid to see, and it's usually where the sum that surprises comes from.

**Show the dull fix before the clever one,** and say when you'd stop there. In chapter 39 that's a time limit and a longer lease. Renewing comes second, for the work that needs it. A candidate who only knows the clever one sounds as if they've read about it.

### Is it right?

If there's a model in the chapter, its answers can be wrong. Show one check that runs on every answer, say what it can't catch, and point to the eval that would. If there's a number that a manager would see, ask what it's a percentage *of*. In a chapter that's about checking from start to finish, that number is the whole of this part.

- **Put the chapter's own bad example through the chapter's own check.** Chapter 39's first check only looked for the quote, and it passed the very misreading that the chapter was about.
- **A check only helps if it can see something that the model couldn't.** If both read the same bad scan, they'll agree.
- **If something goes to a person, say how many people.** "What fails goes to a person" was four people for a year.

### When to reach for it

Start with the question that decides it, in a sentence. Then a table of real options, with what each one costs you, and "nothing" is always one of them. Then four to six situations to choose for. At least three different answers have to be right somewhere, and one of them should be a surprise.

### In the wild

What the pattern is called in real systems, their defaults, and what they leave to you. Check each one against its own documentation on the day, link to it, and stamp it: *(langgraph 1.3.6, temporalio 1.38.0, checked 26 December 2026)*.

Then **at most one** line for a paper, and only if that paper coined the primitive or proved the number. The small build always comes first. No summaries of papers, and nothing that's merely new.

### Read this code

Reading code is a large part of the interview, and of the job. Two parts:

1. **A colleague's pull request.** It's the unsolved version of a later exercise, so whatever the reader finds, they then fix. The faults are the chapter's own failures, dressed as reasonable code that passes its tests. Rank them: *fix before merging*, *can wait*, *leave it alone*. At least one thing should look wrong and be fine. Then ask which two they'd fix if there were only time for two. What can't be undone comes first.
2. **A real one.** Link to the exact lines of a real project, at a fixed commit, and ask two or three questions that send the reader looking. A real bug in a well-known project is worth more than anything you can make up. Link to the code, and don't copy it.

### In the interview

First the whole pattern in under a minute, as you'd say it. It starts with the problem, and not with the parts. Then one design question of the kind that a large company asks, and as many follow-ups as it needs, in the order that they'd come up. Each has:

- *Checking:* what they want to find out
- the answer, as you'd say it: the short answer first, then why, then one thing that goes wrong
- *Weaker:* what falls flat, where there's an answer that many people give

**Pick a side in every answer.** "I'd send most of it by batch", and then what would change your mind. A list of options isn't an answer.

A large company pushes on things that a start-up doesn't, so look for the ones that fit the chapter. Nothing may leave our network. The people who write these documents want something from us. How many people will review that? When would you have found out? Convince me that the new prompt is better.

What interviewers ask has to come from somewhere: [research/](research/), or a link. If it's your opinion, say so.

## Exercises

Four to six for each chapter. They rise, and each says how many minutes it takes. Together they come to between one and two hours.

1. **Change one line.** Nearly always a number, so that syntax can't get in the way. *5 minutes*
2. **Find the bug**, or **fill it in**. Small, and one idea each. *10 to 20 minutes*
3. **Fix the pull request** that they reviewed. *30 minutes*
4. **Build it.** A function or two, from a description and its checks. *30 to 60 minutes*

Each has:

- a title that says what's wrong, or what you'll make ("The outage that killed healthy files")
- a few lines that set it up, and say what's wanted
- one marked place to change
- checks below `# ---- The checks: leave these as they are ----`
- a hint that helps without giving it away
- one answer
- a *done* line that says what was learned, in a sentence or two: "Before you count a try, ask whether another one would help."

`check` is copied into each file on purpose, so that a file runs by itself, in the page or in a terminal. An exercise must fail before it's solved, and with `not yet` rather than a traceback, unless the traceback is the lesson.

**Try the wrong answers.** Write a dozen that a tired, capable engineer might write, and run them. A check that lets one through is a bug, and there's nearly always one. In chapter 39, 12 of the first 40 got through. This is how:

- **Right by luck.** Every outage in the check lasted 60 seconds, so `now + 60` passed. Use a different number each time.
- **Only one thing in the list.** With one file, every order is the right one. Put a second behind it, and don't put them in order.
- **Nothing else is going on.** A worker that's alone never meets a race. Let another one act between the reader's two steps.
- **It looks at what came back, and not at what was left behind.** Read the row again afterwards.

Then write the right answer in three other ways, and see that they pass. A check that refuses lower-case SQL is testing the typing. And whatever a check insists on, the instructions have to say.

Exercises never call a real model. They use `FakeModel`, or a small stand-in below the line, which follows a script. So they're free, and give the same answer twice.

## Facts

People will repeat this book in interviews, so one wrong default can cost them the job.

- **Open the source on the day.** A link goes next to every claim about a real product, company or incident, and the page behind it has to say what the text says.
- **Every sum is in `tools/sums.py`**, with its assumptions. The assumptions are in the text as well. A deep chapter's other numbers go there too, and `tools/check.py` looks for each one in the text.
- **Every program is run by the build.** If something couldn't be run, say so on the page, or leave it out.
- **Measure a speed at its real size.** Chapter 39 said that 15 claims a second were easy. With 2 million rows in the table it managed 12, until there was an index.
- **Say how sure you are.** "As far as I can tell from the code" is a good sentence.
- **When good sources disagree, say so,** with both links, and tell the reader how to find out for their own case.

## Look

The type, the colours and the parts of a page come from the Rust book. The scenery doesn't.

- **Type:** Literata for text, Familjen Grotesk for headings, Spline Sans Mono for code.
- **Colour:** teal and orange, in `light-dark()` pairs. Page `#f4faf9` / `#0d2731`, ink `#14313b` / `#dceaea`, teal `#2a8592` / `#58b4bf`, orange `#ef6c2b` / `#ff9150`. In a drawing, orange means "this is new, or costs you", and teal means "this is saved".
- **Drawings:** inline SVG of the real thing (requests, histories, workers), with a caption that states the point.
- **Things to play with:** sliders for a number that the reader should feel, with the default set to the chapter's own story. A line of text underneath says what just happened, in words.
- **Parts of a page:** `.recall`, `.ask`, `.pattern`, `.drawing`, `.play`, `.pick`, `.review`, `.interview`, `.ex`, `.hint`, `.answers`, `.wild` and, in the older chapters, `.aloud`.

Every page works in light and dark, at phone width, from the keyboard, and with the largest text. If a page is read without JavaScript, only the interactive piece is missing.
