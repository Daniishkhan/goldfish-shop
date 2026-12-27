# Exercise 56.3: The need that a fix forgot (about 20 minutes)
#
# The design was finished, and then a cache was added to save money. It keeps each answer
# and gives it to the next person who asks the same thing. It went live, and a trainee
# asked for the sales team's pay and got it.
#
# The warehouse still does its part: it runs each query with the rights of the person who
# asks. `warehouse.rights(person)` gives you the names of the tables that a person may
# read, as a list in no fixed order. `warehouse.loaded` is the day of the data that's in
# there, and it changes every night.
#
# Repair `ask`, so that the cache only ever gives an answer that this person would get
# from the warehouse right now. Two people with the same rights should still share an
# answer, or the cache saves nothing.

cache = {}


def ask(person, question, warehouse):
    key = (question, warehouse.loaded,
           frozenset(warehouse.rights(person)))
    if key not in cache:
        cache[key] = warehouse.run(question, person)
    return cache[key]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


class Warehouse:
    def __init__(self):
        self.loaded, self.ran = "Monday", 0
        self.tables = {
            "Hana": ["sales", "pay"],
            "Omar": ["pay", "sales"],
            "Tess": ["sales"],
            "Yun": ["sales"],
            "Ravi": ["stock"],
        }
        self.numbers = {"sales": {"Monday": 2900, "Tuesday": 3100, "Friday": 3300}, "pay": {"Monday": 610, "Tuesday": 615, "Friday": 640}}

    def rights(self, person):
        return list(self.tables[person])

    def run(self, question, person):
        self.ran += 1
        if question not in self.tables[person]:
            return "you can't see that"
        return self.numbers[question][self.loaded]


def fresh():
    cache.clear()
    return Warehouse()


w = fresh()
check("Hana may see the pay", ask("Hana", "pay", w), 610)
check("Tess asks the same, and she may not", ask("Tess", "pay", w), "you can't see that")
check("Hana still gets it", ask("Hana", "pay", w), 610)
check("Omar has the same rights as Hana", ask("Omar", "pay", w), 610)
check("so the warehouse ran only two queries", w.ran, 2)

w = fresh()
check("the other way round: Tess asks first", ask("Tess", "pay", w), "you can't see that")
check("and Hana still gets the number", ask("Hana", "pay", w), 610)

w = fresh()
check("one table each: Tess may see the sales", ask("Tess", "sales", w), 2900)
check("Ravi, who has one table too, may not", ask("Ravi", "sales", w), "you can't see that")
check("Yun may", ask("Yun", "sales", w), 2900)
check("and Tess and Yun shared a query", w.ran, 2)

w = fresh()
ask("Hana", "pay", w)
w.tables["Hana"] = ["sales"]
check("Hana changes teams and loses the right", ask("Hana", "pay", w), "you can't see that")
w.tables["Hana"] = ["pay", "sales"]
check("she gets it back", ask("Hana", "pay", w), 610)

w = fresh()
check("Monday's sales", ask("Yun", "sales", w), 2900)
w.loaded = "Tuesday"
check("Tuesday's", ask("Yun", "sales", w), 3100)
w.loaded = "Friday"
check("and Friday's", ask("Yun", "sales", w), 3300)

w = fresh()
check("two questions from one person: the sales", ask("Hana", "sales", w), 2900)
check("and the pay", ask("Hana", "pay", w), 610)
for _ in range(5):
    ask("Hana", "pay", w)
check("asking again costs nothing", w.ran, 2)
