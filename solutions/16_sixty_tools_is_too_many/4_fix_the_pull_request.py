# Exercise 16.4: Fix the pull request (about 30 minutes)
#
# This is the toolbox from "Read this code". It worked with two small servers. The checks
# below connect it to four.
#
# Below the line you have `all_tools(server)`, which reads every page of a server's list,
# `words(text)`, `FIND_TOOL` and `CALL_TOOL`. `servers` goes from your own label to a
# server, and `allowed` is the set of full names, like `orders__search`, that this user's
# agent may use. Every label is lower-case letters.
#
# - Every tool on every page is there, under its full name. If a server lists the same
#   name twice, raise a `ValueError`.
# - `self.tools` is what goes at the start of every request. It's `[FIND_TOOL,
#   CALL_TOOL]`, and it never changes.
# - `find_tool` returns the text that the model gets. For the best three at most, that's
#   their full names, their descriptions and their `inputs`. It ranks them by how many
#   words they share with the query. A tool that shares none isn't shown, and neither is
#   one that isn't allowed. If there's nothing left, the text starts with `No tool`, and
#   it names each server that has an allowed tool.
# - `call_tool` runs an allowed tool, with the server's own name for it, and returns
#   what it gives. If the full name is unknown or not allowed, the text says so and has
#   the name in it. If the tool raises an error, the text has the error's words in it.


class Toolbox:
    def __init__(self, servers, allowed):
        self.catalogue = {}
        self.tools = [FIND_TOOL, CALL_TOOL]
        self.allowed = allowed
        for label, server in servers.items():
            for tool in all_tools(server):
                name = f"{label}__{tool['name']}"
                if name in self.catalogue:
                    raise ValueError(f"two tools: {name}")
                self.catalogue[name] = (server, tool)

    def find_tool(self, query):
        scores = []
        for name in self.allowed & self.catalogue.keys():
            _, tool = self.catalogue[name]
            about = words(name + " " + tool["description"])
            if shared := len(words(query) & about):
                scores.append((-shared, name))
        best = [name for _, name in sorted(scores)[:3]]
        if not best:
            usable = self.allowed & self.catalogue.keys()
            areas = {name.split("__")[0] for name in usable}
            return (f"No tool matches {query!r}. Try other words. "
                    "There are tools for: "
                    + ", ".join(sorted(areas)))
        return "\n".join(
            f"{name}: {self.catalogue[name][1]}"
            for name in best)

    def call_tool(self, name, arguments):
        known = name in self.catalogue
        if name not in self.allowed or not known:
            return f"You can't use {name}. Look with find_tool."
        server, tool = self.catalogue[name]
        try:
            return server.call(tool["name"], arguments)
        except Exception as error:
            return f"{name} failed: {error}"


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import re


def words(text):
    return set(re.findall("[a-z0-9]+", text.lower()))


def all_tools(server):
    """Every tool that a server has, from all of its pages."""
    page = server.list()
    tools = list(page["tools"])
    while "nextCursor" in page:
        page = server.list(page["nextCursor"])
        tools += page["tools"]
    return tools


FIND_TOOL = {"name": "find_tool", "description": "Find a tool by what it does", "inputs": ["query"]}
CALL_TOOL = {"name": "call_tool", "description": "Run a tool that find_tool has shown", "inputs": ["name", "arguments"]}


class Server:
    """Gives its list two tools at a time, and writes down what it was asked to run."""

    def __init__(self, **tools):
        self.all = [{"name": n, "description": d, "inputs": i.split()} for n, (d, i) in tools.items()]
        self.ran = []

    def list(self, cursor=None):
        start = int(cursor or 0)
        page = {"tools": [dict(tool) for tool in self.all[start:start + 2]]}
        return page if start + 2 >= len(self.all) else {**page, "nextCursor": str(start + 2)}

    def call(self, name, arguments):
        if name not in [tool["name"] for tool in self.all]:
            raise LookupError(f"unknown tool {name}")
        self.ran.append((name, arguments))
        if arguments.get("payment") == "P0":
            raise RuntimeError("payment P0 was refunded in May")
        return f"{name} did it"


def shop():
    return {
        "orders": Server(search=("Find an order by its number", "query"), cancel=("Cancel an order", "order"), track=("Show where a parcel is", "parcel")),
        "crm": Server(find_customer=("Find a customer by name", "name"), delete_customer=("Delete a customer and all their records", "customer")),
        "billing": Server(find_payment=("Find a payment", "amount"), get_tax=("Show the tax on an invoice", "invoice"), create_refund=("Refund a payment, in full or in part", "payment amount")),
        "help": Server(search=("Search the help pages", "query"), get_page=("Show one help page", "page")),
    }


EVERY = {f"{label}__{tool['name']}" for label, server in shop().items() for tool in server.all}
servers = shop()
box = Toolbox(servers, EVERY)
at_first = [dict(tool) for tool in box.tools]
check("what goes at the start of a request", at_first, [FIND_TOOL, CALL_TOOL])


def names(text):
    """The tools in a text, in the order in which they come."""
    return sorted((name for name in EVERY if name in text), key=text.index)


found = box.find_tool("refund a payment in full")
check("the best match comes first", names(found)[:1], ["billing__create_refund"])
check("it's on the server's second page, and its description is there", "Refund a payment, in full or in part" in found, True)
check("and so are its inputs", "amount" in found.split("in part")[1].split("\n")[0], True)
check("three at most", len(names(box.find_tool("find a customer or an order or a payment or a help page"))), 3)
check("a tool that shares no word isn't shown", names(box.find_tool("parcel")), ["orders__track"])
check("capitals don't matter", names(box.find_tool("PARCEL")), ["orders__track"])
nothing = box.find_tool("zebra")
check("nothing matches, and it says so", nothing.startswith("No tool"), True)
check("it names the servers", [label for label in servers if label not in nothing], [])
check("the start of the request is still the same", box.tools, at_first)

check("search orders", box.call_tool("orders__search", {"query": "5512"}), "search did it")
check("the orders server ran it, and the help server didn't", (servers["orders"].ran, servers["help"].ran), ([("search", {"query": "5512"})], []))
box.call_tool("help__search", {"query": "returns"})
check("and the other way round", servers["help"].ran, [("search", {"query": "returns"})])
failed = box.call_tool("billing__create_refund", {"payment": "P0", "amount": 40})
check("a refund that failed doesn't look like one that worked", "payment P0 was refunded in May" in failed, True)
check("a name that the model made up", "orders__refund" in box.call_tool("orders__refund", {}), True)
check("a name without its server", "track" in box.call_tool("track", {"parcel": "P9"}) and servers["orders"].ran, [("search", {"query": "5512"})])

servers = shop()
few = {"orders__track", "help__search", "orders__gone"}
box = Toolbox(servers, set(few))
check("a tool that isn't allowed isn't shown", names(box.find_tool("delete customer records")), [])
check("and doesn't push out one that is", names(box.find_tool("show find a refund parcel order customer payment")), ["orders__track"])
none = box.find_tool("refund payments")
check("only the servers with an allowed tool are named", [label for label in servers if label in none], ["orders", "help"])
refusal = box.call_tool("crm__delete_customer", {"customer": 7})
check("a tool that isn't allowed doesn't run", servers["crm"].ran, [])
check("and the model hears why", "crm__delete_customer" in refusal and "did it" not in refusal, True)
check("a tool that's allowed and gone doesn't end the job", "orders__gone" in box.call_tool("orders__gone", {}), True)

twice = Server(get=("Show one", "id"), find=("Find one", "id"))
twice.all.append({"name": "get", "description": "Show another", "inputs": []})
try:
    Toolbox({"crm": twice}, {"crm__find"})
    outcome = "accepted"
except ValueError:
    outcome = "refused"
check("a server that lists the same tool twice", outcome, "refused")
