# Exercise 18.3: Write a note worth reading (about 20 minutes)
#
# Write `shorten`, which decides what the conversation gets to see of a result.
#
# - At `limit` tokens or fewer, return the text as it is, and save nothing.
# - Anything bigger goes into `files`, whole, under `name`. If there's a file with that
#   name already, don't write over it. Try `name-2`, then `name-3`, and so on.
# - Then return a note. It names the file that was used, and says how many lines it has
#   and how many of them have `ERROR` in them. It shows the first line, the last line and
#   the first five `ERROR` lines, each with its line number, like `612: the text`.
# - In the note, cut every line after 100 characters. Some logs put a whole table on one
#   line.
#
# Apart from that, the wording of the note is yours.


def tokens(text):
    return len(text) // 4  # a rough count


def shorten(name, text, files, limit=2_000):
    if tokens(text) <= limit:
        return text
    used, n = name, 1
    while used in files:
        n += 1
        used = f"{name}-{n}"
    files[used] = text
    lines = [f"{n}: {line[:100]}"
             for n, line in enumerate(text.splitlines(), 1)]
    bad = [line for line, whole in zip(lines, text.splitlines())
           if "ERROR" in whole]
    return "\n".join([
        f"[{len(lines)} lines, saved in {used}]", lines[0],
        f"{len(bad)} ERROR lines. The first of them:", *bad[:5],
        lines[-1],
        "To see more: read_lines(file, first, last)"])


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re


def log(count, errors=(), wide=60):
    return "\n".join(f"{'ERROR' if n in errors else 'INFO'} batch {n * 7919} " + "x" * wide for n in range(1, count + 1))


def numbers(note):
    """The line numbers that the note shows."""
    return [int(n) for n in re.findall(r"(?m)^\s*(\d+): ", note)]


files = {}
check("a small result stays as it is", shorten("a.txt", "3 rows", files), "3 rows")
check("so does one that's exactly at the limit", shorten("a.txt", "x" * 400, files, limit=100), "x" * 400)
check("and nothing was saved", files, {})

big = log(1000, errors=(612, 613))
note = shorten("fx.txt", big, files)
check("the whole log is in the file", files == {"fx.txt": big}, True)
check("the note names the file", "fx.txt" in note, True)
check("it says how many lines there are", "1000" in note.replace(",", ""), True)
check("it shows the first line, the errors and the last", sorted(set(numbers(note))), [1, 612, 613, 1000])
check("with what they say", f"612: ERROR batch {612 * 7919}" in note, True)
check("and it's short", tokens(note) < 250, True)

many = log(800, errors=range(101, 338))
note = shorten("many.txt", many, files)
check("of 237 errors it shows five", sorted(set(numbers(note))), [1, 101, 102, 103, 104, 105, 800])
check("and says that there are 237", "237" in note, True)

again = log(500, errors=(9,))
note = shorten("fx.txt", again, files)
check("the same name again: the old file is still there", files["fx.txt"] == big, True)
check("the new one is beside it", files.get("fx.txt-2") == again, True)
check("and the note says which", "fx.txt-2" in note, True)
shorten("fx.txt", big, files)
check("and a third time", files.get("fx.txt-3") == big, True)

wide = shorten("wide.txt", log(3, errors=(2,), wide=40_000), files)
check("three very long lines: the note is still short", tokens(wide) < 250, True)
late = "INFO " + "y" * 9_000 + " ERROR at the end\nINFO done"
check("an ERROR far into a long line counts too", re.search(r"\b1\b\D{0,12}ERROR", shorten("late.txt", late, {})) is not None or "1 lines with ERROR" in shorten("late.txt", late, {}), True)
