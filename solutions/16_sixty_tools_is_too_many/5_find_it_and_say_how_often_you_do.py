# Exercise 16.5: Find it, and say how often you do (about 30 minutes)
#
# Build the search from this chapter, and the number that tells you whether it's any good.
# A `catalogue` goes from a tool's full name to its description.
#
# - `find_tool(query, catalogue, limit)` returns the names of the best tools, best
#   first, `limit` at most. A tool's words are the words in its name and its description.
#   A word is a run of letters or digits, and capitals don't matter. An underscore isn't
#   part of a word. For each different word that the tool shares with the query, it scores
#   1 divided by the number of tools in the catalogue that have that word. Two tools with
#   the same score come in alphabetical order. A tool that scores 0 is left out.
# - `coverage(searches, catalogue, limit)` gets a list of `(query, right_tool)` and
#   returns the share of them where the right tool was among those shown, from 0 to 1.
# - `smallest_limit(searches, catalogue, share)` returns the smallest `limit` that
#   reaches a coverage of at least `share`, or `None` if no limit does.

import re


def words(text):
    return set(re.findall("[^\\W_]+", text.lower()))


def find_tool(query, catalogue, limit):
    about = {name: words(name + " " + description)
             for name, description in catalogue.items()}
    scores = []
    for name, its_words in about.items():
        score = 0
        for word in words(query) & its_words:
            have_it = sum(word in w for w in about.values())
            score += 1 / have_it
        if score:
            scores.append((-score, name))
    return [name for _, name in sorted(scores)[:limit]]


def coverage(searches, catalogue, limit):
    shown = sum(right in find_tool(query, catalogue, limit)
                for query, right in searches)
    return shown / len(searches)


def smallest_limit(searches, catalogue, share):
    for limit in range(1, len(catalogue) + 1):
        if coverage(searches, catalogue, limit) >= share:
            return limit
    return None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


shop = {
    "orders__track": "Show where a parcel is",
    "orders__cancel": "Cancel an order",
    "help__search": "Search the help pages",
    "billing__create_refund": "Refund a payment, in full or in part",
    "billing__find_payment": "Find a payment by amount or card",
    "billing__cancel_refund": "Stop a refund that has not been paid out",
    "billing__change_card": "Change the card that a plan is paid with",
    "orders__search": "Find an order by its number, email or date",
}
check("one word that only one tool has", find_tool("parcel", shop, 3), ["orders__track"])
check("capitals and punctuation", find_tool("Parcel?!", shop, 3), ["orders__track"])
check("words from the name count too", find_tool("track", shop, 3), ["orders__track"])
check("nothing fits", find_tool("give the money back", {"a__b": "Do it"}, 3), [])
check("an empty query", find_tool("", shop, 3), [])
check("a rare word beats two common ones", find_tool("billing refund amount", shop, 1), ["billing__find_payment"])
check("the same score, so by the alphabet", find_tool("cancel", shop, 5), ["billing__cancel_refund", "orders__cancel"])
check("no more than the limit", find_tool("a", shop, 2), ["billing__cancel_refund", "billing__change_card"])
check("saying a word twice changes nothing", find_tool("order order order parcel", shop, 1), ["orders__track"])
check("a word is a whole word", find_tool("car", shop, 3), [])
check("a number is a word", find_tool("form 1099", {"tax__w2": "Form W2", "tax__f": "Form 1099"}, 1), ["tax__f"])
check("other alphabets work", find_tool("استرداد", {"b__x": "Refund, استرداد", "b__y": "Pay"}, 3), ["b__x"])
thirds = {"t__a": "red blue", "t__b": "red green", "t__c": "red green", "t__d": "blue", "t__e": "green", "t__f": "green blue one", "t__g": "green blue two", "t__h": "green blue"}
check("a tool that shares two words beats one that shares one", find_tool("red green", thirds, 2), ["t__b", "t__c"])

searches = [
    ("where is the parcel", "orders__track"),
    ("refund a payment", "billing__create_refund"),
    ("give their money back", "billing__create_refund"),
    ("cancel an order", "orders__cancel"),
    ("cancel", "orders__cancel"),
]
check("three of five are at the top", coverage(searches, shop, 1), 0.6)
check("four of five are in the first two", coverage(searches, shop, 2), 0.8)
check("and one is never found", coverage(searches, shop, 8), 0.8)
check("the smallest limit for 60%", smallest_limit(searches, shop, 0.6), 1)
check("for 70%", smallest_limit(searches, shop, 0.7), 2)
check("exactly 80% is enough", smallest_limit(searches, shop, 0.8), 2)
check("no limit gets to 90%", smallest_limit(searches, shop, 0.9), None)
check("the last place counts too", smallest_limit([("a", "z__z")], {"b__b": "a", "c__c": "a", "z__z": "a"}, 1), 3)
