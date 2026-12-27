# Exercise 42.2: Sent twice after a retry
#
# A worker emits token events `"Hello "`, `"world"`, crashes, and a second worker retries
# the same step and emits `"Hello "`, `"world"` again. Because `StreamClient.apply`
# ignores `attempt` and blindly appends every `id`, the user sees `"Hello worldHello
# world"`. Fix `apply` so each new `attempt` discards uncommitted chunks from an older
# failed attempt, and ignores duplicate event IDs already seen.


class StreamClient:
    def __init__(self):
        self.cursor = 0
        self.attempt = 0
        self.chunks = []

    def apply(self, event: dict) -> None:
        if event["id"] <= self.cursor:
            return
        if event["attempt"] > self.attempt:
            self.chunks.clear()
            self.attempt = event["attempt"]
        self.chunks.append(event["text"])
        self.cursor = event["id"]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


client = StreamClient()
for ev in [
    {"id": 1, "attempt": 1, "text": "Hello "},
    {"id": 2, "attempt": 1, "text": "wor"},
    # reconnect replays id 2 on the same attempt
    {"id": 2, "attempt": 1, "text": "wor"},
]:
    client.apply(ev)

check("no duplicate on same-attempt replay", "".join(client.chunks), "Hello wor")

for ev in [
    {"id": 3, "attempt": 2, "text": "Hello "},
    {"id": 4, "attempt": 2, "text": "world!"},
    {"id": 4, "attempt": 2, "text": "world!"},
]:
    client.apply(ev)

text = "".join(client.chunks)
print("rendered:", text)
check("no duplicate text", text, "Hello world!")
check("cursor tracks latest", client.cursor, 4)
