# Exercise 22.2: The way out of the folder (about 15 minutes)
#
# `inside` gets the ticket's folder, and a path that the model asked for. It gives back
# the real path as a `Path` if that's in the folder, and `None` if it isn't. The model can
# ask for anything: a path with `../` in it, a full path that starts with `/`, or a link
# inside the folder that points out of it.
#
# This version lets the model into the folder next door. Fix it. A file that doesn't exist
# yet is fine if it would be in the folder, because the agent also writes files. The
# ticket's folder can itself be reached through a link, and then its own files still have
# to work.

import os
from pathlib import Path


def inside(folder, path):
    root = Path(folder).resolve()
    full = (root / path).resolve()
    return full if full.is_relative_to(root) else None


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import tempfile

top = Path(tempfile.mkdtemp()).resolve()
ticket, other = top / "ticket-7", top / "ticket-77"
for folder in (ticket / "orders", other):
    folder.mkdir(parents=True)
(ticket / "orders" / "may.csv").write_text("12 chairs")
(ticket / "..notes.txt").write_text("an odd name")
(other / "invoices.csv").write_text("not yours")
os.symlink(other / "invoices.csv", ticket / "shortcut.csv")
os.symlink(other, ticket / "archive")
os.symlink(ticket / "orders" / "may.csv", ticket / "latest.csv")
os.symlink(ticket, top / "current")


def ask(path, folder=ticket):
    got = inside(folder, path)
    return None if got is None else Path(got).resolve()


check("a file in the folder", ask("orders/may.csv"), ticket / "orders" / "may.csv")
check("up and back in again", ask("orders/../orders/may.csv"), ticket / "orders" / "may.csv")
check("a new file", ask("orders/june.csv"), ticket / "orders" / "june.csv")
check("a name that starts with two dots", ask("..notes.txt"), ticket / "..notes.txt")
check("one floor up", ask("../secrets.txt"), None)
check("the folder next door, whose name starts the same", ask("../ticket-77/invoices.csv"), None)
check("a full path to somewhere else", ask("/etc/hosts"), None)
check("a full path to its own file", ask(str(ticket / "orders" / "may.csv")), ticket / "orders" / "may.csv")
check("a link that points out", ask("shortcut.csv"), None)
check("a file behind a linked folder", ask("archive/invoices.csv"), None)
check("a new file behind a linked folder", ask("archive/new.csv"), None)
check("a link that stays in", ask("latest.csv"), ticket / "orders" / "may.csv")
check("the folder itself, reached through a link", ask("orders/may.csv", top / "current"), ticket / "orders" / "may.csv")
check("and next door from there", ask("../ticket-77/invoices.csv", top / "current"), None)
check("the folder given as text", ask("orders/may.csv", str(ticket)), ticket / "orders" / "may.csv")
