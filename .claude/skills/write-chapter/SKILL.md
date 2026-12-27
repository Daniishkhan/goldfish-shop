---
name: write-chapter
description: Write one chapter of this book in the shape of chapter 39 - a pattern card, failures built one at a time, sliders, when to reach for it, a pull request to review, interview follow-ups and timed exercises. Use when asked to write, redo or roll out a chapter, or to bring one "up to chapter 39".
argument-hint: "[chapter number]"
---

# Write a chapter

The chapter: $ARGUMENTS

If no number was given, ask which one. Write that chapter, and change no others.

**If several are being written at the same time,** each writer needs a copy of the repo of its own. Change only your chapter's files: `book/chapters/48.md`, `book/exercises/48.txt` and `48_tries.py`, `book/build/figures/ch48.mjs`, `book/web/play/48.js`, `tools/chapter_sums/48.py`, and in `CURRICULUM.md` and `book/glossary.txt` your chapter's own entry and rows. `tools/take_chapter.py` brings in exactly those. If something shared has to change, say so in your report and don't change it.

## Before you touch anything

```bash
node book/build.mjs                         # is it clean before you start?
cp -r dist /path/to/scratch/dist-before     # to see later which other pages you changed
```

If the build already complains, say so before you write a word. Otherwise you can't tell your mistakes from the ones that were there.

## Read first

1. [STYLE.md](../../../STYLE.md), all of it. It has the voice, the shape and the reasons.
2. [Chapter 39](../../../book/chapters/39.md) and [its exercises](../../../book/exercises/39.txt). It's the model. Copy its way of thinking, and not its sentences.
3. This chapter's entry in [CURRICULUM.md](../../../CURRICULUM.md), and the entries before and after it. The one after tells you where your last lines have to lead. If those chapters are written, read them as pages too.
4. The table of words at the end of CURRICULUM.md, which says what the reader has met by now, and what it's your job to explain.
5. [book/README.md](../../../book/README.md) for the markup, the drawings and the sliders.

There's an earlier version of nearly every chapter in git. Leave it there. Dan wants this one written fresh.

## 1. Find out what's true

You need five things before you can design the chapter. Look in `research/` first, and then outside. It's strong on postings, LangGraph and Temporal. It has few interview questions, and no eval tool has been checked for it yet.

- **What the real systems do.** Defaults, limits and names, from each product's own documentation. For LangGraph and Temporal, at the versions in `pyproject.toml`. For anything else, note the version or the commit that you looked at, and put it beside the name.
- **Where it went wrong in public.** One or two write-ups with a number in them. If two good sources disagree, that's worth more than either: give both, and say how the reader can find out for their own case.
- **Real code with this pattern in it,** and best of all a real bug. Search the issues of well-known projects for the failure, not for the pattern's name. Note the link to the exact lines at a fixed commit.
- **What interviewers ask,** and how they push. If you can't find it, the chapter mustn't claim it.
- **The numbers for the sum:** sizes, prices, speeds, with a date.

This is good work for subagents, one for each. Their reports are leads and not facts: open the page yourself before anything from it goes into the book. For a paper that's its abstract page, because some have been withdrawn. Keep a copy of each page that you cite in your scratch folder. You'll need it again in step 8.

Two kinds of claim slip through:

- **What the plan says.** The curriculum's one-line summary of a paper was wrong for chapter 48. Check it like any other.
- **What sounds like common sense.** "No judge can do better than your experts agree with each other" sounds wise, and a paper had measured the opposite. If a sentence says how the world is, find out.

Search GitHub without signing in, for example with `curl` at `api.github.com` (10 searches a minute). `gh` is signed in as the book's owner, so every search would carry their name.

## 2. Fill in the design sheet

Copy [design-sheet.md](design-sheet.md) to your scratch folder and fill in every row. It has chapter 39's answers beside each one.

**Don't start writing while a row is weak.** Two rows decide whether the chapter works:

- **The chain.** Each failure has to be left over from the fix before it. If two could swap places, it isn't a chain yet, and the reader will feel a jump there.
- **The hole.** Sensible pieces, or sensible decisions, that go wrong together. If you can't find one, you haven't found the senior half of the subject.

**Do the sum now,** in a small script, and not when the text is written. Pages, tokens, seconds and dollars are all one sum, and a reader will redo it from what's on the page. The opening story and the hole hang on it, so if the numbers don't fit each other, it's the story that has to change. A page of plain text is about 600 tokens, and a PDF page is several times that.

**What's the dull fix?** Nearly every clever idea has a dull one beside it: a time limit, a bigger number, a person who looks. Show it first and say when you'd stop there.

**Would the opening story be better solved in some other way?** With a cheaper service, or with nothing? Then the chapter has to say so, and say what stays true all the same. An interviewer will ask it first.

If something on the sheet is a real choice and there's a person to ask, show them the sheet now. It's cheaper than a finished chapter.

## 3. Write the programs before the words

In one scratch file, write every program in order and run it. The story has to follow what's printed, and not the other way round. The pull request for "Read this code" is a program too. Write it now, together with the exercise that fixes it, because the review points at its lines.

Then put the sum in `tools/chapter_sums/48.py`, with its assumptions, and the chapter's other numbers in `ALSO` in the same file. Chapter 39's shows how. Copy the sum's sentence to this chapter's entry in `CURRICULUM.md` straight away, because `tools/check.py` compares the two.

- Each program shows only what's new. About 12 lines is good, and 24 is the most. A line has 64 characters at most, and 60 in the code to review.
- Real code, and never pseudocode. Named arguments and plain names, so that it reads aloud.
- Time, chance and the model are passed in, so that it prints the same thing twice.
- **Put the opening story's bad example through your own check.** Chapter 39's first check passed the very misreading that the chapter was about.
- **Measure at the real size.** If the text says that something is fast enough, fill the table with as many rows as the story has, and time it.
- **Simulate what you advise.** If the text gives a formula, does it hold in a thousand made-up runs? If it names a sample size, how often would that sample have caught the failure in the opening story?
- **When it's the model that fails,** a program can't show it, because no program here calls one. Use a stand-in, and say on the page that it is one. Take its faults from a published measurement, with the link. The real part is the code around it, which catches them.
- **Take each new piece out again, and run it.** If two conditions guard the same line, the reader will ask what each one is for. Know what breaks without it, and say so. In chapter 39, a reader couldn't tell what the token stopped that `state = 'running'` didn't.

## 4. Write the text

Copy [the template](../../../book/chapter-template.md), and write from top to bottom. For each step: the problem, the idea, a few lines, and what still goes wrong. The few lines are usually code, but a prompt or a small table can do the same job. The first of them comes within about 500 words.

`uv run python tools/page_text.py 48` prints the chapter as a reader sees it. Read that out loud, and cut:

- the first sentence of a paragraph, if it only says what's coming
- the last sentence, if it only says what was said
- any word that you'd have to explain to a friend who builds websites
- any aside that comes between a question and its answer

Then check each paragraph against the voice table in STYLE.md. If it could be about any system, it isn't finished: put the file, the number or the money back in.

What a source says goes in your own words, with the link beside it.

## 5. Drawings and sliders

- **A drawing** for what's hard to say: who had it when, or which states there are. They're in `book/build/figures/ch48.mjs`.
- **Sliders** for a number that the reader should feel. The default is the chapter's own story, and a line underneath says in words what just happened. They're in `book/web/play/48.js`. Keep the sum in a function of its own, and compare it with the chapter's Python over a few hundred settings.

Look at what's there before you make a new one.

## 6. The exercises

Four to six, from 5 minutes to an hour, and they rise. One of them you have already: the pull request from step 3, with its faults to fix.

**Then break them.** For each, write a dozen wrong answers of the kind that a tired engineer would write, and three right ones that look different. They go in `book/exercises/48_tries.py`, and this runs them all in a second or two:

```bash
uv run python tools/try_answers.py 48
```

Run it after every change. A check that lets a wrong one through is a bug, and STYLE.md lists the four ways in which it happens. For the pull request, put each of its faults back into the right answer, one at a time, and see that a check catches it.

Then read the instructions against the checks. Each thing that a check insists on has to be in there: what a helper returns, how long to wait, where an answer goes.

## 7. The words

Every word in the plan is in `book/glossary.txt` already. Check your chapter's own against what you wrote, and add what's missing, as `chapter|name|what it means|how it appears in the text`. Say what it is, in everyday words, and then what it saves you from, in 50 words at most. Read it to somebody who doesn't know it, or pretend to. Every term that's bold in your text needs a row. The build can't tell a term from an ordinary bold word, so check that yourself.

**The words that you borrow are on your page too.** Leave their rows alone. If one is wrong, say so in your report.

The glossary feeds every page, so a new wording also shows up in later chapters that quote it.

## 8. Build, and look

Bring the rest of the chapter's entry in `CURRICULUM.md` up to date first. If you changed its paper, that's also in "The shelf" there, and its words are in the table at the end.

```bash
node book/build.mjs
node book/build.mjs browser 48      # every program and slider, in Chrome
node tools/look.mjs 48              # what runs off the edge, what the keyboard can't reach, and pictures
uv run python tools/check.py
uv run python tools/check_runner.py # not while a build is running
uv run python tools/same_pages.py --show /path/to/scratch/dist-before dist
```

If you added to `book/web/` or `book/build/`, the other chapters share that code. So build the sample as well, with `node book/build.mjs --sample`, and run `browser` without a number.

The build tells you what's missing, and lists it while the chapter is a draft. Take `!draft` out when the list is empty.

**Open every source once more.** Rewording drifts. Take each sentence that has a link in it, and read it against your copy of the page.

Then look at the pictures yourself: light and dark, at phone width, with the largest text. A tool can say that nothing runs off the edge. It can't say that a drawing makes sense. If the site is already being served on port 4180, leave that server alone. It serves the new build by itself.

## 9. Have it read

Follow [review-chapter](../review-chapter/SKILL.md). Four fresh readers find what you can't, because you know what you meant. Fix what they're right about. If the fixes were large, have it read again.

## 10. Hand it over

- Say what changed on *other* pages. There's often something, because of the glossary.
- Say what you couldn't check.
- Don't commit or push, unless you were asked to.
- Give the link, and stop. One chapter at a time.
