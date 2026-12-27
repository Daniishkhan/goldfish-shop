# Exercise 59.2: Partial JSON chunks
#
# This streaming event reader parses Server-Sent Events arriving in arbitrary byte chunks,
# where one `data:` line can be split across two chunks. Right now it splits on `\n`
# immediately and discards the unfinished tail, losing split JSON objects. Fix
# `StreamBuffer.feed` so unfinished lines stay in `self.buf` until a newline arrives.

import json


class StreamBuffer:
    def __init__(self):
        self.buf = ""

    def feed(self, chunk: str) -> list[dict]:
        self.buf += chunk
        events = []
        lines = self.buf.split("\n")
        self.buf = ""
        for line in lines:
            line = line.strip()
            if line.startswith("data: "):
                events.append(json.loads(line[6:]))
        return events


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


reader = StreamBuffer()
out = []
try:
    for part in ['data: {"tool": "re', 'fund", "amount": 40}\ndata: {"do', 'ne": true}\n']:
        out.extend(reader.feed(part))
except json.JSONDecodeError as err:
    out = [f"error: {err.msg}"]
check("rebuilt both events", out, [{"tool": "refund", "amount": 40}, {"done": True}])
check("buffer empty at end", reader.buf, "")
