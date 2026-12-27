# Exercise 7.3: Reassemble broken stream chunks
#
# Write `read_events(chunks)`, which takes a list of partial string chunks from an SSE
# stream and returns `(events, remainder)`. Events are separated by `"\n\n"`. Within each
# completed frame, take any line starting with `"data: "`, strip that 6-character prefix,
# and append it to `events` unless the payload is `"[DONE]"`. Return any trailing
# incomplete text as `remainder`.


def read_events(chunks: list[str]) -> tuple[list[str], str]:
    buffer = ""
    events = []
    for chunk in chunks:
        buffer += chunk
        while "\n\n" in buffer:
            frame, buffer = buffer.split("\n\n", 1)
            for line in frame.splitlines():
                if line.startswith("data: "):
                    payload = line[6:]
                    if payload != "[DONE]":
                        events.append(payload)
    return (events, buffer)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


chunks = [
    "data: hel",
    "lo\n\ndata: wor",
    "ld\n\ndata: [DONE]\n\ndata: tail",
]
events, remainder = read_events(chunks)
check("complete events", events, ["hello", "world"])
check("unclosed trailing buffer", remainder, "data: tail")

events2, rem2 = read_events(["event: ping\n: keepalive\n\ndata: ok\n\n"])
check("ignores non-data lines", events2, ["ok"])
check("nothing left over", rem2, "")
