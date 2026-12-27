---
name: review-chapter
description: Have one chapter of this book read by four fresh readers - a cold reader, an interviewer, a fact checker and someone who tries to break the exercises - then check, merge and rank what they found. Use after a chapter is written or changed, or when asked whether a chapter is any good.
argument-hint: "[chapter number] [fix]"
---

# Review a chapter

The chapter, and maybe the word "fix": $ARGUMENTS

Without "fix", you report and change nothing.

## 1. Build it

```bash
node book/build.mjs
uv run python tools/page_text.py 39
```

Use the chapter's own number. The second command prints what a reader sees. If the build has problems, they come first.

## 2. Send four readers, at the same time

They're in `.claude/agents/`. Start each as a subagent of that type, all in one message:

| Reader | Finds |
| --- | --- |
| [cold-reader](../../agents/cold-reader.md) | Where it jumps, and what turns up unexplained |
| [interviewer](../../agents/interviewer.md) | Whether it would get the reader through the round |
| [fact-checker](../../agents/fact-checker.md) | What's wrong, out of date, or too strong |
| [exercise-breaker](../../agents/exercise-breaker.md) | Wrong answers that pass, and right ones that fail |

**Give each one the chapter's number and nothing else.** Don't say what changed, what you're worried about, or that you wrote it. A reader who knows what you meant can't tell you what you said.

If you can't start subagents, take the four roles yourself, one at a time, with the cold read first. Say in the report that you did, because it's a weaker test.

## 3. Check what they say

A report is a lead. Before you act on one:

- **Wrong facts:** open the source yourself.
- **Exercises:** run the wrong answer yourself, and see it pass.
- **Confusion:** you can't argue with it. If a reader was lost, the text lost them. You can disagree about the cure.
- **An interviewer's opinion:** it's an opinion. Weigh it against `research/`.

What two readers found by themselves goes to the top.

## 4. Report

| | What | Who found it | The fix |
| --- | --- | --- | --- |

Three groups: **fix now**, **worth doing**, and **I disagree**, with your reason. Then the things that worked, so that they survive the next edit.

## 5. With "fix"

Fix the first group, and whatever in the second is cheap. Follow [STYLE.md](../../../STYLE.md). Build, and run every check again. If you changed the order of things, or more than a page or so, send the cold reader once more. It has to be a new one, because the old one knows the chapter by now.
