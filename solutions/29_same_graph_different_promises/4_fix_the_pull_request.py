# Exercise 29.4: Fix the pull request (about 35 minutes)
#
# This is the worker from "Read this code". It gives the right answer on a quiet day, and
# the checks below are a bad one.
#
# `handle` gets one message at a time: `{"dispute": "4417", "customer": "C7", "amount":
# 800, "records": [17, 18, 19]}` to start a dispute, or `{"dispute": "4417", "customer":
# "C7", "ok": True}` with a person's answer. Every message can come twice, at any time,
# and a worker that dies is replaced by one that gets the same message again.
#
# These are ready to use, and all of them outlive a worker:
#
# - `bank.record(n)` reads a record. `bank.pay(amount, key)` pays, and ignores a key
#   that it has seen before.
# - `letters.send(dispute, text)` writes to the customer. A second copy does no harm.
# - `archive.put(dispute, notes)` keeps the finished notes for the auditor.
#   `archive.has(dispute)` says whether they're there.
# - `saver.delete_thread(thread_id)` deletes everything that LangGraph saved for a
#   thread.
#
# A finished dispute has its notes in the archive and nothing in the saver, and no late
# message starts it again. A payment has to be saved before the letter is written.

from operator import add
from typing import Annotated, TypedDict

from langgraph.graph import START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict):
    dispute: str
    amount: int
    todo: list
    notes: Annotated[list, add]
    ok: bool


def build(saver, bank, letters):
    def look(state):
        first, *rest = state["todo"]
        return {"todo": rest, "notes": [bank.record(first)]}

    def ask(state):
        return {"ok": interrupt(f"Pay ${state['amount']}?")}

    def pay(state):
        key = f"pay-{state['dispute']}"
        bank.pay(state["amount"], key=key)
        return {"notes": [f"paid ${state['amount']}"]}

    def mail(state):
        letters.send(state["dispute"], state["notes"][-1])
        return {"notes": ["wrote to the customer"]}

    g = StateGraph(State)
    for step in (look, ask, pay, mail):
        g.add_node(step)
    g.add_edge(START, "look")
    g.add_conditional_edges(
        "look", lambda s: "look" if s["todo"] else "ask")
    g.add_conditional_edges(
        "ask", lambda s: "pay" if s["ok"] else "mail")
    g.add_edge("pay", "mail")
    return g.compile(checkpointer=saver)


def handle(message, saver, bank, letters, archive):
    dispute = message["dispute"]
    if archive.has(dispute):
        saver.delete_thread(dispute)
        return
    graph = build(saver, bank, letters)
    job = {"configurable": {"thread_id": dispute}}
    if "ok" in message:
        step = Command(resume=message["ok"])
    elif graph.get_state(job).values:
        step = None
    else:
        step = {"dispute": dispute, "notes": [],
                "amount": message["amount"],
                "todo": message["records"]}
    result = graph.invoke(step, job, durability="sync")
    if "__interrupt__" not in result:
        archive.put(dispute, result["notes"])
        saver.delete_thread(dispute)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import threading
import time

from langgraph.checkpoint.memory import InMemorySaver


class Died(BaseException):
    """The worker's process is gone."""


class Saver(InMemorySaver):
    """Each save takes a moment, as when a disk is busy."""

    def put(self, *what):
        time.sleep(0.02)
        return super().put(*what)

    def delete_thread(self, thread_id):
        super().delete_thread(thread_id)
        self.deleted()

    def threads(self):
        found = self.storage.items()
        return sorted(
            n for n, saves in found if any(saves.values())
        )


class World:
    """The bank, the letters and the archive."""

    def __init__(self):
        (
            self.saver,
            self.paid,
            self.keys,
            self.read,
            self.sent,
            self.kept,
        ) = Saver(), [], set(), [], [], {}
        self.die_in, self.saved_at_letter = "", None
        self.saver.deleted = lambda: self.dies("delete")

    def dies(self, where):
        if self.die_in == where:
            self.die_in = ""
            raise Died

    def record(self, n):
        self.read.append(n)
        return f"record {n}"

    def pay(self, amount, key):
        if key not in self.keys:
            self.keys.add(key)
            self.paid.append(amount)
        self.dies("pay")

    def send(self, dispute, text):
        self.saved_at_letter = False
        for name in self.saver.threads():
            job = {"configurable": {"thread_id": name}}
            saved = self.saver.get_tuple(job).checkpoint
            notes = saved["channel_values"].get("notes", [])
            self.saved_at_letter |= "paid $800" in notes
        self.sent.append(dispute)
        self.dies("letter")

    def put(self, dispute, notes):
        self.kept[dispute] = list(notes)
        self.dies("archive")

    def has(self, dispute):
        return dispute in self.kept

    def tell(self, **message):
        """If the worker dies, the next one gets it again."""
        for _ in range(3):
            try:
                return handle(
                    message, self.saver, self, self, self
                )
            except Died:
                continue
            except Exception as error:
                name = type(error).__name__
                print(
                    f"handle raised {name}: {error}".split(
                        "\n"
                    )[0]
                )
                return


START_1 = {
    "dispute": "4417",
    "customer": "C7",
    "amount": 800,
    "records": [17, 18, 19],
}
START_2 = {
    "dispute": "4418",
    "customer": "C7",
    "amount": 55,
    "records": [20],
}
READ = ["record 17", "record 18", "record 19"]
DONE = READ + ["paid $800", "wrote to the customer"]

w = World()
w.tell(**START_1)
check("nothing is paid before a person says yes", w.paid, [])
w.tell(dispute="4417", customer="C7", ok=True)
check("a quiet day: it's paid", w.paid, [800])
check(
    "the payment was saved before the letter was written",
    w.saved_at_letter,
    True,
)
check("the auditor's copy", w.kept, {"4417": DONE})
check("and nothing is left in the saver", w.saver.threads(), [])

w = World()
w.tell(**START_1)
w.tell(**START_1)
check(
    "the start comes twice: each record is read once",
    w.read,
    [17, 18, 19],
)
w.tell(dispute="4417", customer="C7", ok=True)
check(
    "and the notes are the same as on a quiet day",
    w.kept,
    {"4417": DONE},
)
w.tell(dispute="4417", customer="C7", ok=True)
w.tell(**START_1)
check(
    "both come again after the end: records read",
    w.read,
    [17, 18, 19],
)
check("paid", w.paid, [800])
check("the saver is still empty", w.saver.threads(), [])

w = World()
w.tell(**START_1)
w.tell(**START_2)
w.tell(dispute="4418", customer="C7", ok=False)
check(
    "one customer, two disputes, and a no to the second: paid",
    w.paid,
    [],
)
check(
    "the second one's notes",
    w.kept,
    {"4418": ["record 20", "wrote to the customer"]},
)
w.tell(dispute="4417", customer="C7", ok=True)
check("then a yes to the first: paid", w.paid, [800])
check("the first one's notes", w.kept.get("4417"), DONE)

for where, name in (
    ("pay", "just after it paid"),
    ("letter", "just after the letter"),
    ("archive", "just after the archive"),
    ("delete", "just after it deleted the thread"),
):
    w = World()
    w.tell(**START_1)
    w.die_in = where
    w.tell(dispute="4417", customer="C7", ok=True)
    check(f"the worker dies {name}: paid", w.paid, [800])
    check("and the auditor's copy", w.kept, {"4417": DONE})
    check("and what's left in the saver", w.saver.threads(), [])
