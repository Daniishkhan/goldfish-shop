"""Answers to chapter 20's exercises, wrong ones and unusual ones. uv run python tools/try_answers.py 20 tries them all."""

# ---- Exercise 1
for n in (0, 13, 19, 34, 46, 67, 100, 199):
    wrong(1, f"an overlap of {n}", ("OVERLAP = 50", f"OVERLAP = {n}"))
for n in (47, 66):
    right(1, f"an overlap of {n}", ("OVERLAP = 50", f"OVERLAP = {n}"))
wrong(1, "bigger pieces instead", ("SIZE = 200", "SIZE = 400"))

# ---- Exercise 2
LEN = "length = 1 - b + b * len(page) / average"
wrong(2, "no length at all", (LEN, "length = 1"))
wrong(2, "only the length", (LEN, "length = len(page) / average"))
wrong(2, "b the wrong way round", (LEN, "length = b + (1 - b) * len(page) / average"))
wrong(2, "divides by the longest", (LEN, "length = 1 - b + b * len(page) / max(len(p) for p in pages)"))
wrong(2, "divides the count by the length", ("total += rare * times / (times + k1 * length)", "total += rare * times / len(page)"), (LEN, "length = 1"))
wrong(2, "divides the score at the end", (LEN, "length = 1"), ("return total", "return total / len(page)"))
wrong(2, "length above the line", (LEN, "length = 1 - b + b * average / len(page)"), ("total += rare * times / (times + k1 * length)", "total += rare * times * length / (times + k1)"))
wrong(2, "ignores b", (LEN, "length = 0.25 + 0.75 * len(page) / average"))
wrong(2, "counts letters", (LEN, "length = 1 - b + b * len(' '.join(page)) / average"))
wrong(2, "adds the length instead of multiplying", ("k1 * length)", "k1 + length)"))
right(2, "written the long way", (LEN, "length = (1 - b) + b * (len(page) / average)"))
right(2, "turned over below the line", (LEN, "length = 1 + b * (len(page) - average) / average"))
right(2, "with the fraction split", ("total += rare * times / (times + k1 * length)", "total += rare / (1 + k1 * length / times) if times else 0"))

# ---- Exercise 3
wrong(3, "splits at spaces", ("for word in words(text):", "for word in text.lower().split():"))
wrong(3, "the question isn't treated the same", ("for word in words(question):", "for word in question.split():"))
wrong(3, "no 1 in the logarithm", ("math.log(1 + (others", "math.log((others"))
wrong(3, "a plain logarithm", ("math.log(1 + (others + 0.5) / (n + 0.5))", "math.log(len(lengths) / max(n, 1))"))
wrong(3, "every word is worth the same", ("math.log(1 + (others + 0.5) / (n + 0.5))", "1"))
wrong(3, "n counts mentions, not pieces", ("n = len(found)", "n = sum(found.values())"))
wrong(3, "length is ignored", ("size = 1 - B + B * lengths[name] / average", "size = 1"))
wrong(3, "length upside down", ("lengths[name] / average", "average / lengths[name]"))
wrong(3, "length without the brake", ("lengths[name] / average", "lengths[name]"))
wrong(3, "each word of the question once", ("for word in words(question):", "for word in set(words(question)):"))
wrong(3, "lowest first", ("key=lambda s: -s[1]", "key=lambda s: s[1]"))
wrong(3, "ranked by name", ("sorted(scores.items(), key=lambda s: -s[1])", "sorted(scores.items())"))
wrong(3, "always three", ("return ranked[:k]", "return ranked[:3]"))
wrong(3, "all of them", ("return ranked[:k]", "return ranked"))
wrong(3, "names without scores", ("return ranked[:k]", "return [name for name, _ in ranked[:k]]"))
wrong(3, "the index only remembers one mention", ("found[name] = found.get(name, 0) + 1", "found[name] = 1"))
wrong(3, "the length of the text, not of its words", ("lengths[name] = len(words(text))", "lengths[name] = len(text)"))
wrong(3, "only different words count for the length", ("lengths[name] = len(words(text))", "lengths[name] = len(set(words(text)))"))
wrong(3, "an empty collection isn't thought of", ("    if not lengths:\n        return []\n", ""))
wrong(3, "goes through every piece", ("for name, times in found.items():", "for name in lengths:\n            times = found.get(name, 0)"), ("scores[name] = scores.get(name, 0) + credit", "if times: scores[name] = scores.get(name, 0) + credit"))
wrong(3, "pieces with a score of 0 come back too", ("scores = {}", "scores = dict.fromkeys(lengths, 0)"))
wrong(3, "times K1 + 1 on top", ("credit = rare * times /", "credit = rare * times * (K1 + 1) /"))
right(3, "Counter and defaultdict", whole='''import math, re
from collections import Counter, defaultdict
K1, B = 1.2, 0.75
def words(text): return re.findall(r"\\w+", text.lower())
def build(pieces):
    bags = {name: Counter(words(text)) for name, text in pieces.items()}
    index = defaultdict(dict)
    for name, bag in bags.items():
        for word, times in bag.items():
            index[word][name] = times
    return index, {name: bag.total() for name, bag in bags.items()}
def search(built, question, k=3):
    index, lengths = built
    average = sum(lengths.values()) / max(1, len(lengths))
    scores = Counter()
    for word, asked in Counter(words(question)).items():
        found = index.get(word, {})
        rare = math.log((len(lengths) + 1) / (len(found) + 0.5))
        for name, times in found.items():
            scores[name] += asked * rare * times / (times + K1 * (1 - B + B * lengths[name] / average))
    return scores.most_common(k)
''')
right(3, "sorted with reverse", ("sorted(scores.items(), key=lambda s: -s[1])", "sorted(scores.items(), key=lambda s: s[1], reverse=True)"))
right(3, "with heapq", ("ranked = sorted(scores.items(), key=lambda s: -s[1])\n    return ranked[:k]", "import heapq\n    return heapq.nlargest(k, scores.items(), key=lambda s: s[1])"))

# ---- Exercise 4: each fault put back, one at a time, and then the mistakes that a fix can bring
wrong(4, "the pull request itself", whole=unsolved(4))
wrong(4, "fault 1: cuts every 200 words", ("new = [(doc, *found) for found in paragraphs(text)]", "all_ = text.split()\n        new = [(doc, '', ' '.join(all_[i:i + 200])) for i in range(0, len(all_), 200)]"))
wrong(4, "fault 1: every 10 words, with the headings", ("new = [(doc, *found) for found in paragraphs(text)]", "new = [(doc, p, ' '.join(t.split()[i:i + 10])) for p, t in paragraphs(text) for i in range(0, len(t.split()), 10)]"))
wrong(4, "fault 1: keeps the lower case", ("paragraphs(text)]", "paragraphs(text.lower())]"))
wrong(4, "fault 2: never takes the old one out", ("others = [p for p in self.pieces if p[0] != doc]", "others = self.pieces"))
wrong(4, "fault 2: an empty text is ignored", ("others = [", "if not text:\n            return\n        others = ["))
wrong(4, "fault 2: takes everything else out", ("p[0] != doc", "p[0] == doc"))
wrong(4, "fault 3: question.split()", ("for word in words(question):", "for word in question.split():"))
wrong(4, "fault 3: only lower case", ("for word in words(question):", "for word in question.lower().split():"))
wrong(4, "fault 4: no 1 in the logarithm", ("math.log(1 + (len(bags)", "math.log((len(bags)"))
wrong(4, "fault 4: never below 0", ("idf = math.log(1 + (len(bags) - df + 0.5)\n                           / (df + 0.5))", "idf = max(0, math.log((len(bags) - df + 0.5) / (df + 0.5)))"))
wrong(4, "fault 5: always three", ("if scores[i] > 0]", "]"))
wrong(4, "fault 5: zero counts as well", ("scores[i] > 0", "scores[i] >= 0"))
wrong(4, "fault 6: only the paragraph", ("[self.section(*place) for place in sections]", "[dict(doc=self.pieces[i][0], path=self.pieces[i][1], text=self.pieces[i][2]) for i in found[:k]]"))
wrong(4, "fault 6: the whole document", ("if p[:2] == (doc, path))", "if p[0] == doc)"))
wrong(4, "the section by its headings only", ("if p[:2] == (doc, path))", "if p[1] == path)"))
wrong(4, "the same section twice", ("sections = dict.fromkeys(self.pieces[i][:2]\n                                 for i in found[:k])", "sections = [self.pieces[i][:2] for i in found[:k]]"))
wrong(4, "a set loses the order", ("dict.fromkeys(self.pieces[i][:2]\n                                 for i in found[:k])", "sorted({self.pieces[i][:2] for i in found[:k]})"))
wrong(4, "the headings aren't searched", ('words(f"{path} {text}")', "words(text)"))
wrong(4, "the headings are in the text", ('"text": text}', '"text": path + "\\n" + text}'))
wrong(4, "an empty collection isn't thought of", ("        if not bags:\n            return []\n", ""))
wrong(4, "k is ignored", ("found[:k]", "found[:3]"))
wrong(4, "worst first", (", reverse=True)", ")"))
wrong(4, "length no longer counts", ("size = 0.25 + 0.75 * len(bag) / average", "size = 1"))
wrong(4, "counts, without the brake", ("scores[i] += idf * tf / (tf + 1.2 * size)", "scores[i] += idf * tf / size"))
right(4, "a dict of documents", whole='''import math
from collections import Counter


class PolicySearch:
    def __init__(self):
        self.docs = {}

    def add(self, doc, text):
        self.docs.pop(doc, None)
        if text:
            self.docs[doc] = paragraphs(text)

    def find(self, question, k=3):
        rows = [(doc, path, line, Counter(words(path) + words(line))) for doc, found in self.docs.items() for path, line in found]
        if not rows:
            return []
        average = sum(bag.total() for *_, bag in rows) / len(rows)
        ranked = []
        for doc, path, line, bag in rows:
            score = 0
            for word in words(question):
                n = sum(1 for *_, other in rows if word in other)
                score += math.log(1 + (len(rows) - n + 0.5) / (n + 0.5)) * bag[word] / (bag[word] + 1.2 * (0.25 + 0.75 * bag.total() / average))
            if score:
                ranked.append((score, doc, path))
        ranked.sort(key=lambda r: -r[0])
        out = []
        for _, doc, path in ranked[:k]:
            one = {"doc": doc, "path": path, "text": "\\n".join(line for p, line in self.docs[doc] if p == path)}
            if one not in out:
                out.append(one)
        return out
''')
right(4, "stops at the first zero", ("found = [i for i in range(len(bags)) if scores[i] > 0]\n        found.sort(key=scores.__getitem__, reverse=True)", "order = sorted(range(len(bags)), key=lambda i: -scores[i])\n        found = [i for i in order if scores[i]]"))
right(4, "changes the list in place", ("others = [p for p in self.pieces if p[0] != doc]\n        new = [(doc, *found) for found in paragraphs(text)]\n        self.pieces = others + new", "self.pieces[:] = [p for p in self.pieces if p[0] != doc]\n        self.pieces.extend((doc, p, t) for p, t in paragraphs(text))"))

# ---- Exercise 5
wrong(5, "the first program from the chapter", whole='def cut(text, most=200):\n    all_ = text.split()\n    return [{"path": "", "text": " ".join(all_[i:i + most])} for i in range(0, len(all_), most)]\n')
wrong(5, "headings never close", ("path[:] = [p for p in path if p[0] < level]", "pass"))
wrong(5, "a heading closes only deeper ones", ("if p[0] < level]", "if p[0] <= level]"))
wrong(5, "path by position, as in the chapter", ("path[:] = [p for p in path if p[0] < level]", "path[:] = path[:level - 1]"))
wrong(5, "only two levels", ('r"(#+) +(.+)"', 'r"(#{1,2}) +(.+)"'))
wrong(5, "any # is a heading", ('r"(#+) +(.+)"', 'r"(#+) *(.+)"'))
wrong(5, "a heading doesn't close the block", ("        if heading:\n            close()\n", "        if heading:\n"))
wrong(5, "a list loses its line", ('elif block and not block[-1].rstrip().endswith(":"):', "elif block:"))
wrong(5, "the last block is forgotten", ("    close()\n    return pieces", "    return pieces"))
wrong(5, "lines joined with a space", ('fit("\\n".join(block), most)', 'fit(" ".join(block), most)'))
wrong(5, "long blocks aren't cut", ('fit("\\n".join(block), most)', '["\\n".join(block)]'))
wrong(5, "every sentence is a piece", ("if parts and len(longer.split()) <= most:", "if False:"))
wrong(5, "one word too few", ("<= most:", "< most:"))
wrong(5, "one word too many", ("<= most:", "<= most + 1:"))
wrong(5, "counts letters", ("len(longer.split())", "len(longer)"))
wrong(5, "only a full stop ends a sentence", ("(?<=[.!?])", "(?<=[.])"))
wrong(5, "cuts at every full stop", (r"(?<=[.!?])(?=\s)", r"(?<=[.!?])"))
wrong(5, "sentences joined with a space", ("longer = parts[-1] + sentence", 'longer = parts[-1] + " " + sentence.strip()'))
wrong(5, "a long sentence is cut", ("            parts.append(sentence.strip())", "            w = sentence.split()\n            parts += [' '.join(w[i:i + most]) for i in range(0, len(w), most)]"))
wrong(5, "a colon jumps over a heading", ("        if heading:\n            close()\n", "        if heading:\n            if not (block and block[-1].endswith(':')):\n                close()\n"))
wrong(5, "headings are in the text", ('"text": part}', '"text": (titles + "\\n" + part) if titles else part}'))
right(5, "with a loop over the levels", ("path[:] = [p for p in path if p[0] < level]", "while path and path[-1][0] >= level:\n                path.pop()"))
right(5, "cuts at the spaces and keeps them", ('''    for sentence in re.split(r"(?<=[.!?])(?=\\s)", block):
        longer = parts[-1] + sentence if parts else ""
        if parts and len(longer.split()) <= most:
            parts[-1] = longer
        else:
            parts.append(sentence.strip())''', '''    bits = re.split(r"(?<=[.!?])(\\s+)", block)
    for i in range(0, len(bits), 2):
        gap = bits[i - 1] if i else ""
        if parts and len((parts[-1] + gap + bits[i]).split()) <= most:
            parts[-1] += gap + bits[i]
        else:
            parts.append(bits[i])'''))
right(5, "one count for the words so far", ('''        longer = parts[-1] + sentence if parts else ""
        if parts and len(longer.split()) <= most:
            parts[-1] = longer''', '''        used = len(parts[-1].split()) if parts else most
        if used + len(sentence.split()) <= most:
            parts[-1] += sentence'''))
