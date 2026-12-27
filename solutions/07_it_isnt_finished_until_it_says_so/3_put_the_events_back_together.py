# Exercise 7.3: Put the events back together (about 20 minutes)
#
# Write `events(chunks)`. `chunks` gives you bytes, cut wherever the network liked. Yield
# each event as soon as it's whole.
#
# - An event ends with a blank line, so with `b"\n\n"`. This server only ever ends its
#   lines with `\n`.
# - The line that starts with `data: ` holds the event, as JSON. Yield it as a Python
#   value.
# - An event also has a line like `event: ping`, and there may be comments, which start
#   with a colon. Skip both. A block without a `data: ` line yields nothing.
# - If the stream ends in the middle of an event, throw that piece away.
#
# A cut can come anywhere: inside a word, inside a `€`, or between the two `\n`. And the
# model may write any character. One of them is `\u2028`, which Python's
# `str.splitlines()` takes for the end of a line. The server doesn't.

import json


def events(chunks):
    waiting = b""
    for chunk in chunks:
        waiting += chunk
        while b"\n\n" in waiting:
            whole, waiting = waiting.split(b"\n\n", 1)
            for line in whole.decode().split("\n"):
                if line.startswith("data: "):
                    yield json.loads(line[6:])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def frame(value, name="content_block_delta"):
    return f"event: {name}\ndata: {json.dumps(value, ensure_ascii=False)}\n\n".encode()


def cut(wire, size):
    return [wire[i:i + size] for i in range(0, len(wire), size)]


def read(chunks):
    try:
        return list(events(iter(chunks)))
    except (ValueError, UnicodeError) as error:
        return f"{type(error).__name__}: {error}"


said = [{"text": "The fee is €4,100"}, {"type": "ping"}, {"text": "كل شهر"}, {"text": "data: one\n\ndata: two"}]
wire = b"".join(frame(value) for value in said)
check("one event in one piece", read([frame(said[0])]), said[:1])
check("four events in one piece", read([wire]), said)
for size in (1, 2, 3, 7, 50):
    check(f"pieces of {size}", read(cut(wire, size)), said)

odd = [{"text": "clause 4\u2028clause 5"}, {"text": "and\u0085on"}]
check("characters that only look like a new line", read([b"".join(map(frame, odd))]), odd)
check("comments, and an event with no data", read([b": still here\n\nevent: ping\n\n" + frame(said[0])]), said[:1])
check("it breaks in the middle of the second event", read([frame(said[0]) + frame(said[2])[:-9]]), said[:1])
check("it breaks between the two line ends", read([frame(said[0]) + frame(said[2])[:-1]]), said[:1])

taken = []


def network():
    for n, piece in enumerate((frame(said[0]) + frame(said[1])[:5], frame(said[1])[5:])):
        taken.append(n)
        yield piece


first = next(iter(events(network())), None)
check("the first event is there before the second piece", (first, taken), (said[0], [0]))
