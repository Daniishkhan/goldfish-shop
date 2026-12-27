# Exercise 19.3: Customer-isolated memory store
#
# Build `MemoryStore` with three methods: - `write(customer, key, value, day)`: stores
# `{"value": value, "day": day}` under `(customer, key)`, overwriting any earlier note
# with the same `customer` and `key`. - `find(customer, query)`: returns a list of `(key,
# value)` pairs for that `customer` only where `query.lower()` appears in `f"{key}
# {value}".lower()`, ordered newest (`day`) first, breaking ties alphabetically by `key`.
# - `forget(customer)`: deletes all notes belonging to `customer` without affecting any
# other customer.


class MemoryStore:
    def __init__(self):
        self._data: dict[str, dict[str, dict]] = {}

    def write(self, customer: str, key: str, value: str, day: int) -> None:
        self._data.setdefault(customer, {})[key] = {"value": value, "day": day}

    def find(self, customer: str, query: str) -> list[tuple[str, str]]:
        q = query.lower()
        bucket = self._data.get(customer, {})
        hits = [
            (-rec["day"], key, rec["value"])
            for key, rec in bucket.items()
            if q in f"{key} {rec['value']}".lower()
        ]
        hits.sort()
        return [(key, val) for _, key, val in hits]

    def forget(self, customer: str) -> None:
        self._data.pop(customer, None)


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


s = MemoryStore()
s.write("c1", "plan", "Basic", day=10)
s.write("c1", "plan", "Pro", day=50)
s.write("c1", "notes", "Pro invoice format: PDF", day=60)
s.write("c2", "plan", "Enterprise secret", day=90)

check("c1 never sees c2", s.find("c1", "Enterprise"), [])
check("c1 overwrites old key and sorts newest first", s.find("c1", "pro"), [
    ("notes", "Pro invoice format: PDF"),
    ("plan", "Pro"),
])

s.forget("c1")
check("c1 forgotten", s.find("c1", "pro"), [])
check("c2 untouched", s.find("c2", "enterprise"), [("plan", "Enterprise secret")])
