# Style

How to write *The Goldfish Opens a Shop*. The rules come from reading *A Harness for a Goldfish*, and the examples are from there.

## The world

One world, one cast, one job. Gull Island has a quay, a workshop, a café, a lighthouse, a harbour and a post boat to the mainland. In the first book the job was to find the treasure in the lighthouse. In this one, the workshop has opened its door and **customers bring in jobs**.

| Who | What they're like | What they stand for |
| --- | --- | --- |
| **Juno** | Runs the workshop. Practical, dry, wants to go home at six. | The engineer, and the person in the loop |
| **Biscuit** | A goldfish who has read everything and remembers nothing. | The model |
| **The suit** | A walking machine with a bowl for a head. | The harness |
| **The workshop** | Keeps a hundred suits going at once. | The runtime |
| **Otto** | The apprentice. Never tired, and does exactly what you say. | Ordinary code. In this book he also stands at the counter and checks: tests, types, sums. |
| **Mr Pell** | From the tourist board. Very polite, asks the hard question. | The customer: requests, questions about progress, changes of mind |
| **Crumb** | A very small, very quick fish who came on a postcard. | The small, cheap model |
| **Tench** *(new)* | A slow old fish who thinks for a long time and is usually right. | The reasoning model |
| **The harbourmaster** *(new)* | Signs for anything that leaves the island. Only in on Thursdays. | Approvals and signals from outside |

Helper fish have no names. They get a clean bowl and a brief, and they're gone by the evening.

Don't add anybody else without a reason that a reader would notice.

### What goes wrong on Gull Island

Each kind of trouble has one picture, and it's always the same one.

| On the island | In the runtime |
| --- | --- |
| A power cut | A process crash |
| The phone line goes dead in the middle of a sentence | A lost reply |
| The second ferry ticket | A side effect done twice |
| A bottle on the beach with a note in it | Prompt injection |
| A suit that's gone quiet, and may only be slow | A lost worker, an expired lease |
| Saturday's queue | Load near capacity |
| The harbourmaster's day off | A job waiting on a person |
| New rules pinned up while a job's half done | Changing code under a running workflow |

## Ten rules for teaching

1. **Open with a scene, never a definition.** "The lights go out. In the dark, two hundred suits stop with one foot in the air." (Chapter 25.) A scene is two to five sentences, and something in it is odd.
2. **Guess before you're told.** An `ask` box stops the reader: "Guess a number before you go on." Then the answer comes straight after, and says what most people guess.
3. **Idea first, name second.** The bold term arrives once the reader already has the idea. "To know where you are, start from nothing and go through them. That's called **replay**." It's defined once, and goes on the *Words you've met* page. Nothing is used before it's explained.
4. **Recall at the door.** Each chapter opens with three earlier terms: "Say it in your own words, and then look." Take one from the last chapter, one from about five back, and one from much earlier.
5. **Build it small, then name the big one.** First a write-ahead log in 40 lines. Only then: there are ready-made systems for it.
6. **A sum that surprises.** 95% a step over 20 steps is 36%. Numbers, not adjectives. Every sum is in `tools/sums.py`, and an assumption is always said out loud.
7. **Tables of cases.** "The log ends with / It means / So." If the reader has to hold three cases in their head, draw the table.
8. **Where the comparison stops.** Every chapter says honestly where its picture fails.
9. **Chapters lean on each other.** "That's the second ferry ticket from chapter 32." The last lines ask a question that the next chapter answers.
10. **Short.** 7 to 9 minutes. One drawing, and at most one interactive piece.

## Sentences

- Short ones, in plain British words. Read it aloud. If you run out of breath, cut it.
- Say *you* to the reader. Use contractions. *We* means the reader and the writer, building something.
- Biscuit is *she*. She "says", "asks" and "wants", and chapter 1 explains what that really means. Suits are *it*.
- Say what a thing does before what it's called.
- One joke at most in a scene, and never at the reader's expense.
- Prices, speeds and versions go out of date. Give them with a date, or as "say, 3 dollars a million".
- British spelling (*colour*, *behaviour*, *judgement*), but technical terms keep the spelling that the reader will search for: *tokenizer*, *authorization*, *quantization*.
- Commas and full stops do the work. Go easy on dashes, brackets and exclamation marks.

### Words

| Say | Rather than |
| --- | --- |
| job | task, workload, use case |
| suit | agent instance (until *agent* has been met) |
| the diary | event history, the first time |
| a bookmark | checkpoint, the first time |
| what it cost | spend, cost profile |
| about, roughly | approximately |
| use | leverage, utilise |
| goes wrong | failure mode (fine once met) |
| strong, or a number | robust, powerful, seamless, production-grade |
| *(leave it out)* | simply, just, obviously, of course, note that |

**Diary, bookmark, logbook.** These three are easy to mix up, so they're fixed. The *bookmark* (chapter 26) is a copy of the state after a step. The *diary* (chapter 30) is the list of what happened, which nobody may change. The *flight recorder* (chapter 43) is for people to read, and nothing is ever rebuilt from it.

## The shape of a chapter

```text
Chapter N, from part P: <part title>
<Title>                      a thing or a moment, not a topic: "A bookmark after every step"
<Sub>                        what it really covers, and the minutes
[recall]                     three earlier terms
Scene                        2 to 5 sentences
[ask]                        what would you do?
The idea, built small        code that runs, with "It prints"
[ask] + the sum              guess, then the number
Table of cases
The name of it               the bold term, once
[drawing] and maybe [play]
In the wild                  2 or 3 lines, with versions, and at most one paper
Where the comparison stops
Your turn                    three questions, with answers behind a reveal
Say it out loud              two interview questions, with answers behind a reveal
Hands on                     three exercises
The last lines               a question that the next chapter answers
```

A blank one is in [book/chapter-template.md](book/chapter-template.md).

### In the wild

Two or three lines that name the primitive in LangGraph, Temporal and others. Check them against the current docs on the day, and stamp them: *(langgraph 1.3.6, temporalio 1.38.0, checked 26 December 2026)*.

Then **at most one** optional line for a paper, and only if that paper coined the primitive or proved the number. The idea and the small build always come first. No summaries of papers, and nothing that's merely new.

### Say it out loud

Two questions that a real interviewer might ask. The answer is what you'd say in about a minute: the short answer first, then why, then one thing that goes wrong. Not an essay.

## Exercises

Three for each chapter, and they rise:

1. **Change one line.** Nearly always a number. Nobody can get stuck on syntax.
2. **Find the bug**, or **fill it in**.
3. **Build it.** A small function, from its description and its checks.

Each has:

- a title that's a small story of its own ("Written down too late")
- two or three lines of story, saying what's wanted
- one marked place to change
- checks below `# ---- The checks: leave these as they are ----`
- a hint that helps without giving it away
- one answer
- a *done* line that says what was learned, in a sentence: "'Decided, and not done' is a clue that you can act on. An empty page isn't."

The file looks like this:

```python
# Exercise 30.2: Written down too late
#
# The power goes just after the ticket is bought. When it comes back, the diary is empty,
# so nobody knows that anything was going on. Write the decision down first.


def buy(diary: list[str], tickets: list[str], power_fails: bool) -> None:
    tickets.append("ferry")
    if power_fails:
        return  # everything after this is lost
    diary.append("decided: buy ticket")
    diary.append("done: buy ticket")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


diary, tickets = [], []
buy(diary, tickets, power_fails=True)
check("tickets bought", len(tickets), 1)
check("what the diary says", diary, ["decided: buy ticket"])
```

`check` is copied into each file on purpose, so that a file runs by itself, in the page or in a terminal. An exercise must fail before it's solved, and with `not yet` rather than a traceback, unless the traceback is the lesson.

Exercises never call a real model. They use a pretend fish, so that they're free and give the same answer twice.

## Look

Taken from the Rust book's stylesheet, unchanged.

- **Type:** Literata for text, Familjen Grotesk for headings, Spline Sans Mono for code.
- **Colour:** teal water and an orange fish, in `light-dark()` pairs. Page `#f4faf9` / `#0d2731`, ink `#14313b` / `#dceaea`, water `#2a8592` / `#58b4bf`, fish `#ef6c2b` / `#ff9150`.
- **Drawings:** inline SVG, in the same colours, with a caption that states the point.
- **Parts of a page:** `.recall`, `.ask`, `.drawing`, `.play`, `.ex`, `.hint`, `.answers`. New for this book: `.wild` and `.aloud`.

Every page works in light and dark, at phone width, from the keyboard, and with the largest text. If a page is read without JavaScript, only the interactive piece is missing.
