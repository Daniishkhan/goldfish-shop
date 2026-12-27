# N. A claim, in plain words

!draft
!needs worker, heartbeat, idempotency key

<!-- Fill in the sheet first: .claude/skills/write-chapter/design-sheet.md. Each part below comes from a row of it. -->

<!-- The opener: something goes wrong in production, in 2 to 4 sentences. It has to make sense as a post on its own, and it has a number in it. -->

?> How can that happen?

<!-- One short paragraph: what the reader is about to build, and the sides they'll look at it from. -->

::: pattern the name of it
The problem: What goes wrong without it, in two sentences.
The idea: What you do about it, in three short ones. No technology yet.
Think of it when: the sign that you're looking at one of these. Two or three examples.
You don't need it when: the honest answer. Most of the time you don't need it.
You've met it as: the names that it has in systems that the reader has used.
:::

## Build it until it breaks

### The first thing that goes wrong

<!-- The problem, the idea, a few lines, and what still goes wrong. Then the next heading. -->

```python
#~ hidden = "lines that start like this run, but aren't shown. They come first"
print("ok")
```

It prints:

```text
ok
```

### The next thing, which that fix left behind

?> Ask before you tell. The answer comes straight after.

!figure job_states

## The hole

<!-- Pieces that are each sensible, and go wrong together. Then the sum, from tools/chapter_sums/. -->

!play lease

## Is it right?

<!-- One check on every answer, what it can't catch, and the eval that would. -->

## When to reach for it

<!-- The question that decides it, in a sentence. Then the options. -->

| You could use | Good when | What it costs you |
| --- | --- | --- |
| | | |

::: pick One thing | Another | Nothing at all
?? A situation, with the numbers that matter
= Another
Why, and what would change your mind.
:::

::: wild langgraph 1.3.6, temporalio 1.38.0, checked 27 December 2026
<!-- What real systems call it, their defaults, and what they leave to you. At most one paper, in a paragraph that starts with "Paper:" -->
:::

## Where it breaks down

<!-- Roughly in the order you'll meet them. Bold the first sentence of each. -->

## Read this code

<!-- Who wrote it, what it has survived so far, and what happens on Friday. -->

::: review 4 worker.py
@ must `the first line's words` to `the last line's words` | What's wrong
Why it matters, and what to do instead.

@ later `one line` | What can wait
When it stops being able to wait.

@ fine `one line` | What looks wrong and isn't
Why you'd leave it.
:::

### Now read a real one

<!-- A link to the exact lines, at a fixed commit. Two or three questions, and the answers behind a reveal. -->

## In the interview

> The whole pattern, in under a minute, as you'd say it.

::: interview "The design question, as they'd ask it"
?? What they push on next
Checking: what they want to find out.
The short answer first, then why, then one thing that goes wrong.
Weaker: what falls flat.
:::

## Your turn

1.
2.
3.

::: answers
:::

!exercises

<!-- The last lines: the problem that the next chapter solves. -->
