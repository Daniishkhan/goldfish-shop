# Exercise 42.4: Fix the pull request (about 30 minutes)
#
# These are the two functions from "Read this code". The checks below are its first bad
# week.
#
# `db` and `wake` are ready to use, and they're below the line. Read what each method says
# about itself first. They stand in for a real database, with other helpers at work, and
# what a transaction saves can only be seen once its `with` block has ended.
#
# `publish` saves an event, and a draft if there is one, and then tells the open pages to
# look. If saving fails, no page hears of it, and no number is used up.
#
# `watch` serves one open page. It gives `(n, kind, data)`, again and again:
#
# - If the run isn't this user's, it raises `PermissionError`.
# - It gives every event after `seen`, in order, and each of them once. It ends after
#   the one whose kind is `"done"`, also when that one is an old one.
# - If some of the events after `seen` have been deleted, it gives `(n, "state", state)`
#   first, with what `db.state` returns, and goes on from that `n`.
# - After 15 seconds with no news, it gives `(None, "ping", newest)`, with the number of
#   the run's newest event.
# - A wake-up can get lost. So after each wait it looks in the table, whether it was
#   woken or not.


def publish(db, wake, run, kind, data, draft=None):
    with db.begin() as tx:
        if draft is not None:
            tx.save_draft(run, draft)  # it can be long
        n = tx.next_number(run)        # so this comes last
        tx.add(run, n, kind, data)
    wake.tell(run)


def watch(db, wake, user, run, seen):
    if db.owner(run) != user:
        raise PermissionError(run)
    waiting = wake.listen(run)
    while True:
        if seen < db.oldest(run) - 1:
            seen, state = db.state(run)
            yield seen, "state", state
        for n, kind, data in db.events_after(run, seen):
            seen = n
            yield n, kind, data
            if kind == "done":
                return
        if waiting.get(15) is None:
            yield None, "ping", db.newest(run)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Died(Exception):
    """The database is gone, or the worker is."""


class Db:
    """Many helpers use it at the same time."""

    def __init__(self):
        self.events, self.last, self.ids, self.drafts = {}, {}, 0, {}
        self.locked = self.meanwhile = None
        self.queue, self.dies = [], False

    def next_id(self):
        """A number that nobody else gets. It asks for no lock, and it
        doesn't care whether you save anything."""
        self.ids += 1
        return self.ids

    def begin(self):
        """A transaction: with db.begin() as tx. It commits at the end,
        and if there was an error it undoes everything."""
        return Tx(self)

    def events_after(self, run, n):
        """What's committed and not deleted, as (n, kind, data)."""
        rows = self.events.get(run, {})
        return [(i, *rows[i]) for i in sorted(rows) if i > n and rows[i]]

    def oldest(self, run):
        """The number of the oldest event that hasn't been deleted.
        If there are none left, it's the number that comes next."""
        kept = [i for i, row in self.events.get(run, {}).items() if row]
        return min(kept, default=self.last.get(run, 0) + 1)

    def newest(self, run):
        """The number of the run's newest event."""
        return self.last.get(run, 0)

    def state(self, run):
        """The number of the newest event, and how the run stands now."""
        return self.last.get(run, 0), f"how run {run} stands"

    def owner(self, run):
        """Whose run it is."""
        return "Ana"

    # ---- What the checks use to make trouble ----
    def forget(self, run, up_to):
        for i in self.events[run]:
            if i <= up_to:
                self.events[run][i] = None

    def other_helper(self, act):
        """It wants to save something, now. If we hold the lock, it waits for us."""
        self.queue.append(act) if self.locked else act()


class Tx:
    def __init__(self, db):
        self.db, self.rows, self.number, self.draft = db, [], None, None

    def __enter__(self):
        return self

    def save_draft(self, run, draft):
        """Saves the draft of the report. A long one takes a while."""
        self.draft = (run, draft)
        act, self.db.meanwhile = self.db.meanwhile, None
        if act:
            self.db.other_helper(act)
        if self.db.dies:
            raise Died

    def next_number(self, run):
        """The run's next number. Until this transaction is over, other
        helpers that want one for the same run have to wait."""
        self.db.locked = self
        self.number = (run, (self.number or (0, self.db.last.get(run, 0)))[1] + 1)
        return self.number[1]

    def add(self, run, n, kind, data):
        """Adds an event under the number n."""
        self.rows.append((run, n, kind, data))
        if self.db.dies:
            raise Died

    def __exit__(self, error, *_):
        if self.db.locked is self:
            self.db.locked = None
        if error is None:
            for run, n, kind, data in self.rows:
                if n in self.db.events.setdefault(run, {}):
                    raise ValueError(f"there's an event {n} already")
                self.db.events[run][n] = (kind, data)
                self.db.last[run] = max(n, self.db.last.get(run, 0))
            if self.draft:
                self.db.drafts[self.draft[0]] = self.draft[1]
        while self.db.queue and not self.db.locked:
            self.db.queue.pop(0)()
        return False


class Closed(Exception):
    """The reader has closed the page."""


class Wake:
    def __init__(self):
        self.pages, self.before_listening, self.after_telling = [], None, None

    def tell(self, run, news=True):
        """Wakes every page that's listening to this run."""
        for page in self.pages:
            if page.run == run:
                page.news.append(news)
        if self.after_telling:
            self.after_telling()

    def listen(self, run):
        """From now on, a page is woken when `tell` is called. Use .get(seconds) to wait."""
        act, self.before_listening = self.before_listening, None
        if act:
            act()
        self.pages.append(Listener(run))
        self.pages[-1].script = self.script
        return self.pages[-1]


class Listener:
    def __init__(self, run):
        self.run, self.news, self.waits = run, [], []

    def get(self, seconds):
        """Waits until it's woken, and gives what was told. After that many quiet seconds it gives None."""
        self.waits.append(seconds)
        if not self.news:
            if not self.script:
                raise Closed
            self.script.pop(0)()
        return self.news.pop(0) if self.news else None


def quiet():
    pass


def look(db, wake, seen=0, script=(), user="Ana", run=7, most=60):
    """Everything that a page gets, until the script is over."""
    wake.script, got = list(script), []
    try:
        for message in watch(db, wake, user, run, seen):
            got.append(tuple(message))
            if len(got) == most:
                break
    except Closed:
        pass
    return got


def saved(db, run=7):
    return [(n, data) for n, _, data in db.events_after(run, 0)]


def new():
    return Db(), Wake()


db, wake = new()
publish(db, wake, 7, "step", "report 1")
publish(db, wake, 7, "question", "Order it?", draft="So far, so good.")
check("a quiet day: the table has", saved(db), [(1, "report 1"), (2, "Order it?")])
check("and the draft", db.drafts, {7: "So far, so good."})
check("the page gets", look(db, wake), [(1, "step", "report 1"), (2, "question", "Order it?")])
check("a page that has seen 1 gets", look(db, wake, seen=1), [(2, "question", "Order it?")])

db, wake = new()
publish(db, wake, 7, "step", "a")
publish(db, wake, 8, "step", "b")
publish(db, wake, 7, "step", "c")
check("each run has numbers of its own, without holes", (saved(db, 7), saved(db, 8)), ([(1, "a"), (2, "c")], [(1, "b")]))

db, wake = new()
publish(db, wake, 7, "step", "report 1")
db.meanwhile = lambda: publish(db, wake, 7, "step", "report 2")
page = []
wake.after_telling = lambda: page.extend(n for n, *_ in db.events_after(7, max(page, default=1)))
publish(db, wake, 7, "question", "Order it?", draft="A long draft")
wake.after_telling = None
check("another helper saves an event while ours saves a long draft: a page that asks at every wake-up gets", page, [2, 3])
check("and all three are in the table", sorted(data for _, data in saved(db)), ["Order it?", "report 1", "report 2"])

for draft in ("A long draft", None):
    db, wake = new()
    publish(db, wake, 7, "step", "report 1")
    told, db.dies = [], True
    wake.after_telling = lambda: told.append("something")
    try:
        publish(db, wake, 7, "question", "Order it?", draft=draft)
    except Died:
        pass
    db.dies, wake.after_telling = False, None
    check("the database dies while we save: the pages hear", told, [])
    publish(db, wake, 7, "step", "report 2")
    check("and the next event gets the number", saved(db), [(1, "report 1"), (2, "report 2")])

db, wake = new()
seen_by_page = []
wake.after_telling = lambda: seen_by_page.append(len(saved(db)))
publish(db, wake, 7, "step", "report 1")
check("when the page is told, the event is there already", seen_by_page, [1])

db, wake = new()
publish(db, wake, 7, "step", "report 1")
wake.before_listening = lambda: publish(db, wake, 7, "question", "Order it?")
check("an event comes just as the page connects", [n for n, *_ in look(db, wake)], [1, 2])

db, wake = new()
publish(db, wake, 7, "step", "report 1")
news = [lambda: publish(db, wake, 7, "step", "report 2"), lambda: publish(db, wake, 7, "step", "report 3")]
check("two more events, while it's open", [n for n, *_ in look(db, wake, script=news)], [1, 2, 3])


def two_at_once():
    publish(db, wake, 7, "step", "report 2")
    publish(db, wake, 7, "step", "report 3")


db, wake = new()
publish(db, wake, 7, "step", "report 1")
check("two events before it wakes up: each comes once", [m for m in look(db, wake, script=[two_at_once]) if m[1] != "ping"],
      [(1, "step", "report 1"), (2, "step", "report 2"), (3, "step", "report 3")])


def without_a_wake_up():
    silent = Wake()
    publish(db, silent, 7, "question", "Order it?")


db, wake = new()
publish(db, wake, 7, "step", "report 1")
got = look(db, wake, script=[quiet, without_a_wake_up, quiet])
check("a wake-up gets lost: the page still gets the question", (2, "question", "Order it?") in got, True)

db, wake = new()
publish(db, wake, 7, "step", "report 1")
got = look(db, wake, script=[quiet, quiet, lambda: publish(db, wake, 7, "step", "report 2")])
check("a quiet half-minute", got, [(1, "step", "report 1"), (None, "ping", 1), (None, "ping", 1), (2, "step", "report 2")])
check("a wait is this long", set(wake.pages[-1].waits), {15})
check("a ping leaves no hole in the numbers", saved(db), [(1, "report 1"), (2, "report 2")])

db, wake = new()
for i in range(1, 7):
    publish(db, wake, 7, "step", f"report {i}")
db.forget(7, up_to=4)
state = "how run 7 stands"
check("events 1 to 4 are deleted, and the page has seen 2", look(db, wake, seen=2), [(6, "state", state)])
check("it has seen 4, so it needs no state", look(db, wake, seen=4), [(5, "step", "report 5"), (6, "step", "report 6")])
db.forget(7, up_to=6)
check("all are deleted, and it has seen 5", look(db, wake, seen=5), [(6, "state", state)])
check("it has seen all 6", look(db, wake, seen=6), [])
check("and after a state, it goes on from there", look(db, wake, seen=2, script=[lambda: publish(db, wake, 7, "step", "report 7")]),
      [(6, "state", state), (7, "step", "report 7")])

db, wake = new()
publish(db, wake, 7, "step", "report 1")
publish(db, wake, 7, "done", "the report")
check("a run that's already over: the page gets this, and it ends", look(db, wake, script=[quiet] * 3), [(1, "step", "report 1"), (2, "done", "the report")])
db, wake = new()
check("one that ends while the page is open", look(db, wake, script=[lambda: publish(db, wake, 7, "done", "the report"), quiet]), [(1, "done", "the report")])

try:
    look(db, wake, user="Ben")
    said = "the events"
except PermissionError:
    said = "PermissionError"
check("Ben asks for Ana's run, and gets", said, "PermissionError")
