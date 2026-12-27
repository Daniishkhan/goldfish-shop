---
paths:
  - "book/chapters/**"
  - "book/exercises/**"
  - "book/glossary.txt"
  - "book/sample/**"
---

# When you change the book's words

Read [STYLE.md](../../STYLE.md) before you change a sentence, and [chapter 39](../../book/chapters/39.md) before you write a new one. For a whole chapter, use the `write-chapter` skill.

What goes wrong most often:

1. **The fix comes before the problem.** Show it breaking first. Then the idea, a few lines, and what still goes wrong.
2. **Something is used before it's introduced:** a word, a column, a function, a number.
3. **It explains how the thing works, and stops there.** The reader wants the job. When would they reach for it, what breaks first, what would they say in a review?
4. **A definition describes the idea of the thing.** Say what it is and what it saves you from, in words that a friend who builds websites would know.
5. **It could be about any system.** Put the file, the number or the money back in.
6. **A claim about a real product, with no link,** or with a link to a page that doesn't say it.
7. **An exercise accepts a wrong answer.** Write a dozen, and run them with `tools/try_answers.py`.

Then build: `node book/build.mjs`. It stops at dashes, "somebody", "simply", abstract definitions, and code that's too wide for the page.

`exercises/`, `solutions/`, `dist/` and `runner/list.json` are made by the build. Never edit them by hand.
