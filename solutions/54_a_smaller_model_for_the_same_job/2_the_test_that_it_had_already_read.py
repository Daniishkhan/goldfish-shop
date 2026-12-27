# Exercise 54.2: The test that it had already read (about 15 minutes)
#
# `split` deals tickets out at random, so a customer who wrote twice can be on both sides.
# Fix it. It returns two lists, `(training, test)`.
#
# - All of a customer's tickets are on the same side.
# - About one customer in ten is in the test. Anything from 5% to 20% is fine.
# - A customer stays on the same side when you run it again with next month's tickets
#   added, or with the tickets in another order.
# - Some messages are word for word the same from different customers. If a training
#   ticket has the same text as a test ticket, leave it out of the training list. Capitals
#   and extra spaces don't make a text different.
# - Every ticket of a test customer stays in the test, and nothing else is left out.
#
# A ticket looks like this: `{"customer": 4031, "text": "Where is it?"}`. Customers are
# numbered one after the other.


def tidy(text):
    return " ".join(text.lower().split())


def split(tickets):
    test = [t for t in tickets if t["customer"] % 10 == 0]
    seen = {tidy(t["text"]) for t in test}
    training = [t for t in tickets
                if t["customer"] % 10 != 0
                and tidy(t["text"]) not in seen]
    return training, test


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def month(first, last):
    """Two customers in three write once, and the others twice. Neighbours often send the same words, and every seventh customer sends a very common message."""
    out = []
    for c in range(first, last):
        text = ["Where is  my order?", "where is my order?"][c % 2] if c % 7 == 0 else f"The box for house {c // 2} is late"
        out.append({"customer": c, "text": text})
        if c % 3 == 0:
            out.append({"customer": c, "text": f"Any news on order {c}?"})
    return out


def customers(tickets):
    return {t["customer"] for t in tickets}


def key(t):
    return t["customer"], t["text"]


may = month(4000, 5000)
before = [dict(t) for t in may]
training, test = split(may)
check("your tickets are still as they were", may == before, True)
check("customers who are on both sides", len(customers(training) & customers(test)), 0)
share = len(customers(test)) / 1000
check(f"the share of customers in the test is {share:.0%}, and 5% to 20% is fine", 0.05 <= share <= 0.2, True)
check("every ticket of a test customer is in the test", sorted(map(key, test)), sorted(key(t) for t in may if t["customer"] in customers(test)))


def same(text):
    return " ".join(text.lower().split())


texts = {same(t["text"]) for t in test}
check("training tickets with the same text as a test ticket", sum(same(t["text"]) in texts for t in training), 0)
wanted = [key(t) for t in may if t["customer"] not in customers(test) and same(t["text"]) not in texts]
check("nothing else was left out", sorted(map(key, training)), sorted(wanted))

june = may + month(5000, 5400)
_, later = split(june[::-1])
check("next month, in another order: May's test customers", customers(later) & customers(may) == customers(test), True)
new = len(customers(later) - customers(may)) / 400
check(f"and {new:.0%} of June's new customers are in the test", 0.05 <= new <= 0.2, True)
