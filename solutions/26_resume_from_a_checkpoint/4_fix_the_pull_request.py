# Exercise 26.4: Fix the pull request (about 35 minutes)
#
# This is the runner from "Read this code". The checks below kill it at every moment there
# is, and each time a new server carries on, with an empty disk and no login.
#
# You get these to work with:
#
# - `put(db, thread, step, state, node)` and `latest(db, thread)`, as in the chapter.
#   `latest` returns `None` when there's no such thread.
# - `server.login()` gives you a login that only works on this server.
# - `server.fetch(node, login)` returns the name of a filing and its text.
# - `server.disk` and `server.store` are both dicts. The disk is this server's own, and
#   the store is shared by all of them.
# - `server.model.suggest_limit(lawsuits)` may give another answer each time.
# - `server.credit.file(thread, limit, key)` ignores a key that it has seen before.
#
# What has to be true at the end: every run reads three filings, files one limit, and that
# limit is the one in its state. No login is ever saved. If a filing is missing,
# `run_report` raises an error, and nothing is filed. If a checkpoint names a step that
# isn't in `NEXT`, it raises `LookupError`, and does and saves nothing. A run that's
# finished returns its state.
#
# You may change `NEXT` as well.

NEXT = {
    "fetch_1": "fetch_2",
    "fetch_2": "fetch_3",
    "fetch_3": "search",
    "search": "limit",
    "limit": "file",
    "file": "end",
}


def run_report(db, thread, server):
    row = latest(db, thread)
    step, state, node = row or (0, {"files": []}, "fetch_1")
    if node != "end" and node not in NEXT:
        raise LookupError(f"there's no step called {node}")
    login = server.login()
    while node != "end":
        if node.startswith("fetch"):
            name, text = server.fetch(node, login)
            server.store[name] = text
            state["files"].append(name)
        elif node == "search":
            texts = [server.store[name]
                     for name in state["files"]]
            state["lawsuits"] = sum(
                "lawsuit" in text for text in texts)
        elif node == "limit":
            state["limit"] = server.model.suggest_limit(
                state["lawsuits"])
        elif node == "file":
            server.credit.file(
                thread, state["limit"], key=f"{thread}/limit")
        step, node = step + 1, NEXT[node]
        put(db, thread, step, state, node)
    return state


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import json
import sqlite3


class Died(BaseException):
    """The server is gone, with its disk."""


def put(db, thread, step, state, node):
    db.world.moment()
    db.execute("INSERT INTO checkpoints VALUES (?, ?, ?, ?)", (thread, step, json.dumps(state), node))
    db.world.moment()


def latest(db, thread):
    row = db.execute("SELECT step, state, node FROM checkpoints WHERE thread = ? ORDER BY step DESC LIMIT 1", (thread,)).fetchone()
    return row and (row[0], json.loads(row[1]), row[2])


class Table(sqlite3.Connection):
    world = None


class Files(dict):
    """A disk, or the shared store. The server can die just before a file is written, or just after."""

    def __init__(self, world):
        super().__init__()
        self.world = world

    def __setitem__(self, name, text):
        self.world.moment()
        super().__setitem__(name, text)
        self.world.moment()


class World:
    """What's still there after a crash: the table, the shared store and the credit system."""

    TEXTS = {"fetch_1": "Sales rose by 4%.", "fetch_2": "The company faces a lawsuit over its pipes.", "fetch_3": "A new plant opened."}

    def __init__(self, dies_at=()):
        self.dies_at, self.now, self.servers = set(dies_at), 0, 0
        self.store, self.filed, self.keys, self.fetched, self.asked, self.calls = Files(self), [], set(), [], 0, 0
        self.db = sqlite3.connect(":memory:", isolation_level=None, factory=Table)
        self.db.world = self
        self.db.execute("CREATE TABLE checkpoints (thread TEXT, step INTEGER, state TEXT, node TEXT, PRIMARY KEY (thread, step))")

    def moment(self):
        self.now += 1
        if self.now in self.dies_at:
            raise Died

    def rows(self):
        return self.db.execute("SELECT thread, step, state, node FROM checkpoints ORDER BY thread, step").fetchall()


class Server:
    def __init__(self, world):
        world.servers += 1
        self.world, self.name = world, f"login-{world.servers}"
        self.disk, self.store, self.model, self.credit = Files(world), world.store, self, self

    def login(self):
        return self.name

    def fetch(self, node, login):
        if login != self.name:
            raise PermissionError("this login has expired")
        self.world.moment()
        self.world.fetched.append(node)
        return node.replace("fetch", "filing"), self.world.TEXTS[node]

    def suggest_limit(self, lawsuits):
        self.world.moment()
        self.world.asked += 1
        return f"${1.5 + self.world.asked / 2}M"

    def file(self, thread, limit, key):
        self.world.moment()
        self.world.calls += 1
        if key not in self.world.keys:
            self.world.keys.add(key)
            self.world.filed.append((thread, limit))
        self.world.moment()


def until_done(world, thread="acme"):
    for _ in range(9):
        try:
            return run_report(world.db, thread, Server(world))
        except Died:
            pass


def said(world, thread="acme"):
    """What went wrong, in words, or "fine"."""
    try:
        state = until_done(world, thread) or {}
    except Exception as error:
        return f"it stopped with {type(error).__name__}: {error}"
    if sorted(state.get("files", [])) != ["filing_1", "filing_2", "filing_3"]:
        return f"the state has these filings: {state.get('files')}"
    if state.get("lawsuits") != 1:
        return f"lawsuits found: {state.get('lawsuits')}, and there's 1"
    if world.filed != [(thread, state.get("limit"))]:
        return f"the state has {state.get('limit')}, and the credit system has {world.filed}"
    if len(world.fetched) > 3 + len(world.dies_at):
        return f"these were fetched: {world.fetched}"
    if "login" in "".join(row[2] for row in world.rows()):
        return "there's a login in the table"
    return "fine"


quiet = World()
check("a quiet night", said(quiet), "fine")
rows = len(quiet.rows())
check("called again when it's finished, it returns the same state", until_done(quiet).get("limit"), "$2.0M")
check("and does nothing more", (len(quiet.rows()), len(quiet.fetched), quiet.asked, quiet.calls), (rows, 3, 1, 1))
until_done(quiet, "birch")
check("a second company gets a limit of its own", quiet.filed, [("acme", "$2.0M"), ("birch", "$2.5M")])

for moment in range(1, quiet.now // 2 + 1):
    check(f"the server dies at moment {moment}", said(World([moment])), "fine")
for moment in range(1, quiet.now // 2 + 1):
    check(f"two servers die, at moments {moment} and {moment + 3}", said(World([moment, moment + 3])), "fine")

world = World()
put(world.db, "acme", 3, {"files": ["filing_1", "filing_2", "filing_3"]}, "search")
world.store.update(filing_1="Sales rose by 4%.", filing_3="A new plant opened.")  # and filing_2 has been lost
try:
    until_done(world)
    result = "it finished"
except Exception:
    result = "an error"
check("a filing is missing", (result, world.filed), ("an error", []))

world = World()
put(world.db, "acme", 3, {"files": ["filing_1", "filing_2", "filing_3"]}, "look_for_lawsuits")
try:
    until_done(world)
    result = "no error"
except Exception as error:
    result = "LookupError" if isinstance(error, LookupError) else type(error).__name__
check("a step that this version doesn't know", (result, len(world.rows()), world.fetched, world.filed), ("LookupError", 1, [], []))
