# Exercise 60.4: A codebase you've never seen (about 30 minutes)
#
# This is a small service that you've just been handed. It answers questions from the
# staff handbook. Two tickets are open:
#
# - "A warehouse worker asked about the bonus and was shown a page that only managers
#   may see. It happens now and then, and never when I try it."
# - "We changed the page about leave on Monday. On Tuesday it still gave the old number
#   of days."
#
# Find the cause and fix it. Set a timer and don't read from top to bottom. Two people in
# the same groups who ask the same thing should still cost one call to the model, whatever
# order their groups are listed in.

# ==== pages.py ====
class Pages:
    def __init__(self):
        self.rows = {}
        self.version = 0

    def put(self, number, text, groups):
        self.rows[number] = {"text": text,
                             "groups": set(groups)}
        self.version += 1

    def visible_to(self, groups):
        return {n: row["text"] for n, row in self.rows.items()
                if row["groups"] & set(groups)}


# ==== search.py ====
STOP = {"the", "a", "is", "how", "what", "do", "much"}


def words(text):
    cleaned = "".join(c if c.isalnum() else " " for c in text)
    return {w for w in cleaned.lower().split()
            if w not in STOP}


def search(pages, question, limit=2):
    wanted = words(question)
    scored = [(len(wanted & words(text)), -n)
              for n, text in pages.items()]
    best = sorted((s for s in scored if s[0]), reverse=True)
    return [-n for _, n in best[:limit]]


# ==== cache.py ====
class Cache:
    def __init__(self, size=100):
        self.size, self.items = size, {}

    def get(self, key):
        return self.items.get(key)

    def put(self, key, value):
        if len(self.items) >= self.size:
            del self.items[next(iter(self.items))]
        self.items[key] = value


# ==== service.py ====
class Service:
    def __init__(self, pages, model):
        self.pages, self.model = pages, model
        self.cache = Cache()

    def ask(self, user, question):
        key = (" ".join(sorted(words(question))),
               frozenset(user["groups"]), self.pages.version)
        found = self.cache.get(key)
        if found:
            return found
        allowed = self.pages.visible_to(user["groups"])
        numbers = search(allowed, question)
        if not numbers:
            return {"text": "It isn't in the handbook.",
                    "pages": []}
        text = self.model([allowed[n] for n in numbers],
                          question)
        reply = {"text": text, "pages": numbers}
        self.cache.put(key, reply)
        return reply


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


calls = []


def model(texts, question):
    calls.append(question)
    return texts[0]


def service():
    calls.clear()
    pages = Pages()
    pages.put(4, "Annual leave is 25 days.", ["staff"])
    pages.put(9, "The bonus for managers is 12% of salary.", ["managers"])
    pages.put(11, "The bonus for staff is $500 in December.", ["staff", "warehouse"])
    return pages, Service(pages, model)


noor = {"name": "Noor", "groups": ["staff", "managers"]}
sam = {"name": "Sam", "groups": ["warehouse"]}
lee = {"name": "Lee", "groups": ["managers", "staff"]}

pages, app = service()
check("Sam asks first, and sees", app.ask(sam, "What is the bonus?")["pages"], [11])
check("then a manager asks, and sees", app.ask(noor, "What is the bonus?")["pages"], [9, 11])
pages, app = service()
check("a manager asks first, and sees", app.ask(noor, "What is the bonus?")["pages"], [9, 11])
check("then Sam asks the same, and sees", app.ask(sam, "What is the bonus?")["pages"], [11])
check("in other words, with other capitals, Sam sees", app.ask(sam, "bonus?")["text"], "The bonus for staff is $500 in December.")

pages, app = service()
check("Kim is in staff, and asks about leave", app.ask({"name": "Kim", "groups": ["staff"]}, "Annual leave?")["pages"], [4])
check("Sam isn't, and gets", app.ask(sam, "Annual leave?")["pages"], [])

pages, app = service()
app.ask(noor, "How much annual leave?")
app.ask(noor, "Annual leave?")
check("the same question twice costs this many calls", len(calls), 1)
app.ask(lee, "How much annual leave?")
check("and a colleague in the same groups costs no more", len(calls), 1)

check("before the change", app.ask(noor, "Annual leave?")["text"], "Annual leave is 25 days.")
pages.put(4, "Annual leave is 27 days.", ["staff"])
check("the page has changed, so now it's", app.ask(noor, "Annual leave?")["text"], "Annual leave is 27 days.")
app.ask(noor, "Annual leave?")
check("and the new answer is kept too, so calls in all are", len(calls), 2)
pages.put(4, "Annual leave is 27 days.", ["managers"])
check("the page is for managers now, so staff see", app.ask({"name": "Kim", "groups": ["staff"]}, "Annual leave?")["pages"], [])
pages, app = service()
app.ask({"name": "Kim", "groups": ["staff"]}, "Annual leave?")
pages.put(4, "Annual leave is 25 days.", ["managers"])
check("the same words, and only the groups changed", app.ask({"name": "Kim", "groups": ["staff"]}, "Annual leave?")["pages"], [])
