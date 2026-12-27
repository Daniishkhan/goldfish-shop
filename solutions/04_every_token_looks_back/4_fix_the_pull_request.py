# Exercise 4.4: Fix the pull request (about 30 minutes)
#
# This is `answers.py` from "Read this code". In the test it had four contracts and one
# lawyer for each. The checks below are the rest of the firm.
#
# `card.read(words)` reads a contract and gives you its notes. It takes ten seconds, so do
# it as seldom as you can. `card.write(notes, question)` gives you the reply, and longer
# notes that have this question and its answer in them. `card.notes` is an `OrderedDict`
# of what's kept on that card, and `free(card)` is how many more tokens it has room for.
# `len(notes)` is a number of tokens.
#
# What the firm wants:
#
# - A contract with more than `LIMIT` tokens is refused with `TooLong`, and nothing is
#   read.
# - A question is answered from exactly the text that came with it, whatever the file is
#   called. Two clients never share notes, even if their texts are the same.
# - If a card has the notes, that card gets the question. If none has them, the card
#   with the most room free reads the contract.
# - Before it reads, there has to be room for the contract and 1,000 tokens more, for
#   the question and its answer. If there isn't, throw away the notes that have been
#   unused for longest, and only as many as you have to.
# - A question and its answer never turn up in the notes for the next question.
#
# One request comes at a time.

LIMIT = 110_000  # tokens: the longest contract
SPARE = 1_000    # for the question and its answer


def answer(cards, turn, client, contract, question):
    words = tokens(contract.text)
    if len(words) > LIMIT:
        raise TooLong(f"{len(words):,} tokens, not {LIMIT:,}")
    key = (client, contract.text)
    card = next((c for c in cards if key in c.notes), None)
    if card is None:
        card = max(cards, key=free)
        while free(card) < len(words) + SPARE:
            card.notes.popitem(last=False)
        card.notes[key] = card.read(words)
    card.notes.move_to_end(key)  # the last to be thrown away
    reply, _ = card.write(card.notes[key], question)
    return reply


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


from collections import OrderedDict, namedtuple

Contract = namedtuple("Contract", "name text")


class TooLong(ValueError):
    """Tell the lawyer, and don't answer from half a contract."""


class OutOfMemory(Exception):
    """The server is down, for everybody."""


def tokens(text):
    return text.split()  # a stand-in: one word is one token


class Card:
    """A graphics card with a stand-in for a model on it. It answers from its notes, and from nothing else."""

    def __init__(self, room=430_000):
        self.room, self.notes, self.readings = room, OrderedDict(), 0

    def used(self, *extra):
        kept = list(self.notes.values())
        return sum(map(len, kept)) + sum(len(e) for e in extra if not any(e is k for k in kept))

    def read(self, words):
        if self.used(words) > self.room:
            raise OutOfMemory
        self.readings += 1
        return list(words)

    def write(self, notes, question):
        longer = notes + tokens(question) + ["."] * 300
        if self.used(notes) + len(longer) - len(notes) > self.room:
            raise OutOfMemory
        if question.startswith("What did"):
            return " ".join(w for w in notes if w.startswith("secret")) or "I don't know", longer
        return next((w for w in notes if w.startswith("fee:")), "there's no fee"), longer


def free(card):
    """How many more tokens the card has room for."""
    return card.room - card.used()


def lease(fee, size=100_000, name="lease.pdf"):
    return Contract(name, f"fee:{fee} " + "word " * (size - 1))


def ask(cards, *requests):
    """Sends (client, contract) or (client, contract, question), one after another. Gives the replies."""
    replies = []
    for turn, (client, contract, *question) in enumerate(requests):
        try:
            replies.append(answer(cards, turn, client, contract, question[0] if question else "What's the fee?"))
        except OutOfMemory:
            return "out of memory"
        except TooLong:
            replies.append("too long")
    return replies


def readings(cards):
    return sum(card.readings for card in cards)


four = [("bank", lease(n, name=f"{n}.pdf")) for n in range(4)]
cards = [Card()]
check("the colleague's own test: four lawyers, two questions each", ask(cards, *four, *four), ["fee:0", "fee:1", "fee:2", "fee:3"] * 2)
check("each contract was read once", readings(cards), 4)

cards = [Card()]
check("a contract that's over the limit", ask(cards, ("bank", lease(7, 110_001))), ["too long"])
check("and nothing was read", readings(cards), 0)
check("one that's just under it", ask(cards, ("bank", lease(7, 110_000))), ["fee:7"])

cards = [Card()]
check("two clients, and each has a lease.pdf", ask(cards, ("bank", lease(100)), ("airline", lease(900))), ["fee:100", "fee:900"])
cards = [Card()]
check("a new version with the same name", ask(cards, ("bank", lease(100)), ("bank", lease(250))), ["fee:100", "fee:250"])
cards = [Card()]
ask(cards, ("bank", lease(100)), ("airline", lease(100)))
check("the same text from two clients is read twice", readings(cards), 2)

cards = [Card()]
check(
    "a colleague asks what was asked before",
    ask(cards, ("bank", lease(100), "Can we sue them? secret-plan"), ("bank", lease(100), "What did they ask?")),
    ["fee:100", "I don't know"],
)
check("two lawyers with one contract: it's read once", readings(cards), 1)

seven = [("bank", lease(n, name=f"{n}.pdf")) for n in range(7)]
cards = [Card(), Card()]
replies = ask(cards, *seven * 10)
check("seven lawyers, two cards: the first seven replies", replies[:7], [f"fee:{n}" for n in range(7)])
check("70 questions, and this many readings", readings(cards), 7)

cards = [Card()]
long = [("bank", lease(n, 109_000, name=f"{n}.pdf")) for n in range(4)]
check("four contracts of 109,000 tokens on one card", ask(cards, *long), ["fee:0", "fee:1", "fee:2", "fee:3"])
cards = [Card(room=300_200)]
check("a card with room for three, but not for the question as well", ask(cards, *seven[:3], seven[2]), ["fee:0", "fee:1", "fee:2", "fee:2"])

cards = [Card()]
short = [("bank", lease(n, 20_000, name=f"{n}.pdf")) for n in range(20)]
ask(cards, *short * 5)
check("20 short contracts on one card, and 100 questions: readings", readings(cards), 20)

cards = [Card()]
a, b, c, d, e = seven[:5]
ask(cards, a, b, c, d, a, e)
ask(cards, a, c, d, e)
check("A was used just before E came in, so only B is gone: readings", cards[0].readings, 5)
ask(cards, b)
check("and when B comes back it has to be read again", cards[0].readings, 6)

cards = [Card(), Card()]
small = [("bank", lease(50 + n, 20_000, name=f"s{n}.pdf")) for n in range(3)]
ask(cards, a, *small)
check("one long contract, and three short ones go to the other card", [len(card.notes) for card in cards], [1, 3])
