# Style

How to write this book. The way of teaching comes from *A Harness for a Goldfish*. The story doesn't: Dan cut the island and its cast after the pilot, on 26 December 2026.

## Who's reading

A working software engineer who wants a senior AI engineer's job. They're new to AI and not to engineering. The second reader is a hiring manager who skims one page for two minutes. Neither should have to decode anything: **call every thing by the name it has at work.**

So there are no characters, no made-up world and no running story. A model is *the model*, and *it*.

## The opener

Every chapter opens with something going wrong in production, in 2 to 4 sentences, and never with a definition.

> A 40-step agent starts with a 20,000-token system prompt and tool list. Someone puts the current timestamp on line 1 so the model knows what day it is. Every test passes, the answers look great, and the input bill jumps nearly 9x.

- **It stands alone.** You can paste it into a post on X, and it makes sense to somebody who's never seen the book.
- **It has a number, or a thing that broke.** Preferably both.
- **It's typical, and we don't pretend it's news.** These are the kinds of incident that happen, written as examples. Never say or hint that one happened at a named company, or to Dan, unless it did and there's a public write-up to link to.

## Ten rules for teaching

1. **Open with an incident, never a definition.**
2. **Guess before you're told.** An `ask` box stops the reader: "Guess before you read on." The answer comes straight after.
3. **Idea first, name second.** The bold term arrives once the reader has the idea. It's defined once, and goes on the *Words you've met* page. Nothing is used before it's explained.
4. **Recall at the door.** Each chapter opens with three earlier terms. The build picks them.
5. **Build it in 40 lines, then name the big one.** First a small replay engine. Only then: this is what Temporal does.
6. **A sum that surprises.** 99% a step over 30 steps is 74%. Numbers, not adjectives. Every sum is in `tools/sums.py`, and an assumption is always stated.
7. **Tables of cases.** "The history ends with / It means / So." If the reader has to hold three cases in their head, draw the table.
8. **Where it breaks down.** Every chapter says what its small version leaves out, and when the idea is the wrong one.
9. **Chapters lean on each other.** The last lines raise the problem that the next chapter solves.
10. **Short.** 5 to 8 minutes. One drawing, and at most one interactive piece.

## Sentences

- Short, direct and technical. If a paragraph can't be posted on its own, ask whether it needs to be there.
- Say *you* to the reader. Use contractions.
- Use the real term: *checkpoint*, *event history*, *worker*, *idempotency key*. Explain it once, and then use it.
- An analogy is allowed for one sentence, if it's shorter than the explanation. It never comes back.
- Give numbers with units and assumptions: "at $2 a million input tokens".
- Prices, speeds and versions go out of date, so give them with a date.
- British spelling (*colour*, *behaviour*), except where the reader will search for the term: *tokenizer*, *authorization*, *quantization*.
- No jokes at the reader's expense, and no hype.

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

Four systems turn up all through the book, so that a reader doesn't have to learn a new one each time. They're examples, and they have no story.

| System | Good for |
| --- | --- |
| **A support agent** that can issue refunds | Side effects, approvals, idempotency, evals |
| **A coding agent** that fixes a failing test | Verifiers, tools, sandboxes, context |
| **A research agent** that runs for days | Durability, timers, streaming, helpers |
| **Document Q&A** over contracts and policies | Retrieval, permissions, Arabic and English |

**Checkpoint, event history, trace.** These three are easy to mix up. A *checkpoint* (chapter 26) is a copy of the state after a step. An *event history* (chapter 30) is the append-only list of what happened, and the state is rebuilt from it. A *trace* (chapter 43) is for people to read, and nothing is ever rebuilt from it.

## The shape of a chapter

```text
Chapter N, from part P: <part title>
<Title>                      plain words, and a claim if there is one: "Undo in reverse"
<Sub>                        what it covers, and the minutes
[recall]                     three earlier terms
Opener                       an incident, in 2 to 4 sentences
[ask]                        what's wrong, or what would you do?
The idea, built small        code that runs, with "It prints"
[ask] + the sum              guess, then the number
Table of cases
The name of it               the bold term, once
[drawing] and maybe [play]
In the wild                  2 or 3 lines, with versions, and at most one paper
Where it breaks down
Your turn                    three questions, with answers behind a reveal
Say it out loud              two interview questions, with answers behind a reveal
Hands on                     three exercises
The last lines               the problem that the next chapter solves
```

A blank one is in [book/chapter-template.md](book/chapter-template.md).

### In the wild

Two or three lines that name the primitive in LangGraph, Temporal and others. Check them against the current docs on the day, and stamp them: *(langgraph 1.3.6, temporalio 1.38.0, checked 26 December 2026)*.

Then **at most one** optional line for a paper, and only if that paper coined the primitive or proved the number. The idea and the small build always come first. No summaries of papers, and nothing that's merely new.

### Say it out loud

Two questions that an interviewer might ask. The answer is what you'd say in about a minute: the short answer first, then why, then one thing that goes wrong. Not an essay.

## Exercises

Three for each chapter, and they rise:

1. **Change one line.** Nearly always a number. Nobody can get stuck on syntax.
2. **Find the bug**, or **fill it in**.
3. **Build it.** A small function, from its description and its checks.

Each has:

- a title that says what's wrong, or what you'll make ("Written down too late")
- two or three lines that set it up, and say what's wanted
- one marked place to change
- checks below `# ---- The checks: leave these as they are ----`
- a hint that helps without giving it away
- one answer
- a *done* line that says what was learned, in a sentence: "'Scheduled, and not completed' is something you can act on. An empty history isn't."

The file looks like this:

```python
# Exercise 30.2: Written down too late
#
# The server dies just after the refund is sent. When the job is picked up, its history
# is empty, so nothing knows that a refund was under way. Record the decision first.


def refund(history: list[str], sent: list[str], dies: bool) -> None:
    sent.append("$40")
    if dies:
        return  # everything after this is lost
    history.append("scheduled: refund")
    history.append("completed: refund")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Payments(list):
    def append(self, amount):  # also notes what the history said
        super().append((amount, list(history)))


history, sent = [], Payments()
refund(history, sent, dies=True)
check("refunds sent", len(sent), 1)
check("the history, as the money went", sent[0][1], ["scheduled: refund"])
```

`check` is copied into each file on purpose, so that a file runs by itself, in the page or in a terminal. An exercise must fail before it's solved, and with `not yet` rather than a traceback, unless the traceback is the lesson. Try the wrong answers too: a check that lets one through is a bug.

Exercises never call a real model. They use `FakeModel`, which follows a script, so they're free and give the same answer twice.

## Look

The type, the colours and the parts of a page come from the Rust book. The scenery doesn't.

- **Type:** Literata for text, Familjen Grotesk for headings, Spline Sans Mono for code.
- **Colour:** teal and orange, in `light-dark()` pairs. Page `#f4faf9` / `#0d2731`, ink `#14313b` / `#dceaea`, teal `#2a8592` / `#58b4bf`, orange `#ef6c2b` / `#ff9150`. In a drawing, orange means "this is new, or costs you", and teal means "this is saved".
- **Drawings:** inline SVG of the real thing (requests, histories, workers), with a caption that states the point.
- **Parts of a page:** `.recall`, `.ask`, `.drawing`, `.play`, `.ex`, `.hint`, `.answers`, `.wild` and `.aloud`.

Every page works in light and dark, at phone width, from the keyboard, and with the largest text. If a page is read without JavaScript, only the interactive piece is missing.
