# Exercise 31.2: Three things that won't replay
#
# This workflow reads the wall clock, picks a random shard and creates a trace ID directly
# instead of going through `do(...)`. On replay with a different clock, seed and ID
# counter, all three diverge. Fix the three marked lines so every one comes from
# `do(...)`.


def process_ticket(do, wall_clock, rand_shard, make_id):
    hour = wall_clock()  # <- fix 1
    shard = rand_shard()  # <- fix 2
    trace = make_id()  # <- fix 3
    bucket = "morning" if hour < 12 else "afternoon"
    return do(f"{bucket}:{shard}:{trace}")


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


def replay(history, clock_val, shard_val, id_val):
    pos = 0

    def do(what):
        nonlocal pos
        if pos < len(history):
            rec, res = history[pos]
            if rec != what:
                print(f"not yet  history had {rec!r}, code asked for {what!r}")
                raise SystemExit(1)
            pos += 1
            return res
        table = {"clock": clock_val, "shard": shard_val, "id": id_val}
        res = table.get(what, f"done:{what}")
        history.append((what, res))
        pos += 1
        return res

    return process_ticket(do, lambda: clock_val, lambda: shard_val, lambda: id_val)


history = []
first = replay(history, 9, "s1", "id-1")
second = replay(history[:3], 17, "s9", "id-99")
check("morning result", first, "done:morning:s1:id-1")
check("afternoon replay", second, "done:morning:s1:id-1")
