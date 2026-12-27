"""Answers to chapter 21's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 21 tries them all."""

# ---- Exercise 1
for n in (5, 10, 50, 0, 30, 100):
    wrong(1, f"top {n}", ("TOP = 20", f"TOP = {n}"))
right(1, "a sum", ("TOP = 20", "TOP = 2 * 10"))

# ---- Exercise 2
FLIP = "ranked(vector_hits, best_is_high=False)"
NUMBER = '''    ids = [str(id).removeprefix("p-") for id, _ in ordered]
    return [int(id) for id in ids]'''
KEEP = "    return [{} for id, _ in ordered]"
wrong(2, "only the numbers are fixed", (FLIP, "ranked(vector_hits)"))
wrong(2, "only the order is fixed", (NUMBER, KEEP.format("id")))
wrong(2, "both lists are turned round", ("reverse=best_is_high", "reverse=False"))
wrong(2, "the word search is turned round", ("ranked(word_hits)", "ranked(word_hits, best_is_high=False)"))
wrong(2, "the numbers are text", (NUMBER, KEEP.format('str(id).removeprefix("p-").lstrip("0")')))
wrong(2, "the prefix is gone, the zeros aren't", (NUMBER, KEEP.format('str(id).removeprefix("p-")')))
wrong(2, "names in place of numbers", (NUMBER, KEEP.format('(id if isinstance(id, str) else f"p-{id:04}")')))
wrong(2, "sorted by id", ("key=lambda hit: hit[1]", "key=lambda hit: str(hit[0])"))
wrong(2, "no sorting", ("sorted(hits, key=lambda hit: hit[1],\n                     reverse=best_is_high)", "hits"))
wrong(2, "sorts the lists it was given", ("sorted(hits, key=lambda hit: hit[1],\n                     reverse=best_is_high)", "hits\n    ordered.sort(key=lambda hit: hit[1], reverse=best_is_high)"))
right(2, "similarity in place of distance", (FLIP, "ranked([(id, 1 - far) for id, far in vector_hits])"))
right(2, "splits at the dash", (NUMBER, KEEP.format('int(str(id).split("-")[-1])')))
right(2, "minus the distance", (FLIP, "ranked([(id, -far) for id, far in vector_hits])"))

# ---- Exercise 3
TOPS = "    first = [id for ids in lists for id in ids[:n]]\n    return list(dict.fromkeys(first))"
LOOP = """        seen = set()
        for rank, id in enumerate(ids, start=1):
            if id not in seen:
                seen.add(id)
                scores[id] = scores.get(id, 0) + 1 / (k + rank)
"""
wrong(3, "a passage that's there twice counts twice", (LOOP, "        for rank, id in enumerate(ids, start=1):\n            scores[id] = scores.get(id, 0) + 1 / (k + rank)\n"))
wrong(3, "duplicates close up", (LOOP, "        for rank, id in enumerate(dict.fromkeys(ids), start=1):\n            scores[id] = scores.get(id, 0) + 1 / (k + rank)\n"))
wrong(3, "the worst place counts", (LOOP, "        for id in set(ids):\n            scores[id] = scores.get(id, 0) + 1 / (k + len(ids) - ids[::-1].index(id))\n"))
wrong(3, "always 60", ("1 / (k + rank)", "1 / (60 + rank)"))
wrong(3, "ranks from 0", ("start=1", "start=0"))
wrong(3, "adds the ranks", ("1 / (k + rank)", "k + rank"))
wrong(3, "worst first", ("key=scores.get, reverse=True", "key=scores.get"))
wrong(3, "ties by number", ("sorted(scores, key=scores.get, reverse=True)", "sorted(scores, key=lambda id: (-scores[id], id))"))
wrong(3, "seen is shared by the lists", ("    for ids in lists:\n        seen = set()", "    seen = set()\n    for ids in lists:"))
wrong(3, "tops of the joined list", (TOPS, "    return join(lists)[:n]"))
wrong(3, "tops, cut after they're put together", (TOPS, "    return list(dict.fromkeys(id for ids in lists for id in ids))[:n]"))
wrong(3, "tops with doubles", (TOPS, "    return [id for ids in lists for id in ids[:n]]"))
wrong(3, "recall of those that found something", ("sum(found) / len(right)", "sum(found) / len([r for r in results if r])"))
wrong(3, "recall looks at the whole list", ("id in ids[:n] for", "id in ids for"))
wrong(3, "mrr looks at the whole list", ("if id in ids[:n]:", "if id in ids:"))
wrong(3, "mrr from place 0", ("(ids.index(id) + 1)", "(ids.index(id) + 2)"))
wrong(3, "mrr of the ones that it found", ("return total / len(right)", "return total / sum(id in ids[:n] for ids, id in zip(results, right))"))
right(3, "join with index", (LOOP, "        for id in dict.fromkeys(ids):\n            scores[id] = scores.get(id, 0) + 1 / (k + 1 + ids.index(id))\n"))
right(3, "tops with a set", (TOPS, "    return {id for ids in lists for id in ids[:n]}"))
right(3, "mrr with sum", ("    total = 0\n    for ids, id in zip(results, right):\n        if id in ids[:n]:\n            total += 1 / (ids.index(id) + 1)\n    return total / len(right)", "    return sum(1 / (ids.index(id) + 1) for ids, id in zip(results, right) if id in ids[:n]) / len(right)"))

# ---- Exercise 4: each fault of the pull request, put back by itself
FINDS = """            for p in find(question, limit=20, user=user):
                passages[p.id] = p
"""
JOINED = """    names = {"by_words": by_words, "by_meaning": by_meaning}
    lists, passages = [], {}
    for name, find in names.items():
        try:
            lists.append(find(question, limit=50, user=user))
        except TimeoutError:
            count(f"{name} timed out")
    scores = {}
    for found in lists:
        for place, p in enumerate(found):
            scores[p.id] = scores.get(p.id, 0) + 1 / (60 + place)
            passages[p.id] = p
    passages = {id: passages[id] for id in sorted(scores, key=scores.get, reverse=True)[:CUT]}
    if not passages:
        return []
"""
START = answer(4).index("    names = {")
END = answer(4).index("    passages = list(")
for cut in (10, 20, 40):
    wrong(4, f"the joined list is cut at {cut}", whole=answer(4)[:START] + JOINED.replace("CUT", str(cut)) + answer(4)[END:])
wrong(4, "the permission comes last", ("limit=20, user=user", "limit=20"), ("return [passages[i] for i in order[:10]]", "return [passages[i] for i in order[:10] if user.may_read(passages[i])]"))
wrong(4, "the permission comes after the reranker", ("limit=20, user=user", "limit=20"), ("return [passages[i] for i in order[:10]]", "return [passages[i] for i in order if user.may_read(passages[i])][:10]"))
wrong(4, "no permission at all", ("limit=20, user=user", "limit=20"))
wrong(4, "nobody sorts by the marks", ("order = sorted(range(len(marks)), key=marks.__getitem__,\n                   reverse=True)", "order = list(range(len(marks)))"))
wrong(4, "worst first", ("key=marks.__getitem__,\n                   reverse=True)", "key=marks.__getitem__)"))
wrong(4, "the floor for cosine is still there", ("return [passages[i] for i in order[:10]]", "return [passages[i] for i in order[:10] if marks[i] > 0.7]"))
wrong(4, "a floor at 0", ("return [passages[i] for i in order[:10]]", "return [passages[i] for i in order[:10] if marks[i] > 0]"))
wrong(4, "a timeout is silent", ('            count(f"{name} timed out")', "            pass"))
wrong(4, "a timeout stops the search", ('            count(f"{name} timed out")', '            count(f"{name} timed out")\n            return []'))
wrong(4, "it asks the reranker about nothing", ("    if not passages:\n        return []\n", ""))
wrong(4, "the top 50 of each go to the reranker", ("limit=20", "limit=50"))
wrong(4, "the top 5 of each", ("limit=20", "limit=5"))
wrong(4, "the tests run as the admin", ("search(question, user)]", "search(question, ADMIN)]"))
wrong(4, "empty results are left out", ("        hits.setdefault(kind, []).append(right in ids)", "        if ids:\n            hits.setdefault(kind, []).append(right in ids)"))
wrong(4, "one number for all", ("return {kind: sum(h) / len(h) for kind, h in hits.items()}", "every = sum(hits.values(), [])\n    return {kind: sum(every) / len(every) for kind in hits}"))
right(4, "sorts pairs", ("order = sorted(range(len(marks)), key=marks.__getitem__,\n                   reverse=True)\n    return [passages[i] for i in order[:10]]", "pairs = sorted(zip(marks, passages), key=lambda pair: -pair[0])\n    return [p for _, p in pairs[:10]]"))
right(4, "loads them by id", ("passages[p.id] = p", "passages[p.id] = load(p.id)"))
right(4, "20 is a cut of its own", ("find(question, limit=20, user=user)", "find(question, limit=50, user=user)[:20]"))

# ---- Exercise 5
wrong(5, "the best order of what was found", ("ideal = dcg(sorted(grades.values(), reverse=True))", "ideal = dcg(sorted([grades.get(id, 0) for id in ids], reverse=True))"))
wrong(5, "log2(rank)", ("math.log2(rank + 1)", "math.log2(max(rank, 1.5))"))
wrong(5, "natural log", ("math.log2(rank + 1)", "math.log(rank + 2)"))
wrong(5, "2 to the grade", ("sum(grade / math", "sum((2 ** grade - 1) / math"))
wrong(5, "the best order isn't cut", ("ideal = dcg(sorted(grades.values(), reverse=True))", "ideal = sum(g / math.log2(r + 1) for r, g in enumerate(sorted(grades.values(), reverse=True), 1))"))
wrong(5, "nothing to find is 0", ("    if ideal == 0:\n        return None", "    if ideal == 0:\n        return 0"))
wrong(5, "always ten", ("gained[:n]", "gained[:10]"))
wrong(5, "any grade counts as found", ("if grades[id] == 3}", "if grades[id]}"))
wrong(5, "tests without a 3 are counted", ("        if not right:\n            continue\n", ""))
wrong(5, "the whole list, and not ten", ("old(question)[:10], new(question)[:10]", "old(question), new(question)"))
wrong(5, "all right passages are needed", ("bool(right & {*before})", "right <= {*before}"), ("bool(right & {*after})", "right <= {*after}"))
wrong(5, "only the first right one", ("bool(right & {*before})", "min(right) in before"), ("bool(right & {*after})", "min(right) in after"))
wrong(5, "fixed and broken are swapped", ('row["fixed"].append', 'row["other"].append'), ('row["broken"].append', 'row["fixed"].append'), ('row["other"].append', 'row["broken"].append'))
wrong(5, "a 0 counts as not graded", ("if id not in grades]", "if not grades.get(id)]"))
wrong(5, "counts the old one's ungraded", ("for id in after if", "for id in before if"))
wrong(5, "one row for everything", ('kind, question = test["kind"], test["question"]', 'kind, question = "how", test["question"]'))
right(5, "any() in place of sets", ("bool(right & {*before})", "any(i in right for i in before)"), ("bool(right & {*after})", "any(i in right for i in after)"))
right(5, "a dict of the best order", ("ideal = dcg(sorted(grades.values(), reverse=True))", "ideal = dcg([grades[i] for i in sorted(grades, key=grades.get, reverse=True)])"))
right(5, "lengths", ("len(unknown)", "len({*after} - {*grades})"))
