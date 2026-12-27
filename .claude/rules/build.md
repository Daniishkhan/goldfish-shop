---
paths:
  - "book/build.mjs"
  - "book/build/**"
  - "book/web/**"
  - "runner/**"
  - "tools/**"
---

# When you change the build, the page or the runner

Sixty chapters go through this code, so a change for one can reach the other 59.

- Before you start: `cp -r dist` to a scratch folder. Afterwards, `uv run python tools/same_pages.py <that copy> dist` lists every page that reads differently. Only the ones that you meant to change should be on it.
- Run the sample as well: `node book/build.mjs --sample`. It has every part of a page on it. A new part goes in the sample, and in [book/README.md](../../book/README.md).
- Slider maths is checked against real code, over a few hundred settings.
- Nothing from npm. Node, uv, and what's here already.
- If a rule in [STYLE.md](../../STYLE.md) can be checked by a machine, check it in `book/build/deep.mjs`, and say in the message how to put it right.
- After a change to `runner/`: `uv run python tools/check_runner.py`.
