# Exercise 32.2: A fresh key every time
#
# Attempt 1 succeeds on the payment server, then drops the reply. When the caller retries,
# it creates a new key on every iteration, so the customer gets charged twice. Move one
# line so the whole retry loop shares one key.


class DroppedReply(Exception):
    pass


def send_with_retries(charge_fn, order_id, amount, make_key):
    for attempt in range(1, 4):
        key = make_key(order_id)  # <- move this before the loop
        try:
            return charge_fn(key, amount, drop=(attempt == 1))
        except DroppedReply:
            continue


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


used_keys = []

def fake_charge(key, amount, drop=False):
    used_keys.append(key)
    if drop:
        raise DroppedReply("reply lost")
    return f"ok:{key}:{amount}"

counter = 0
def next_key(order_id):
    global counter
    counter += 1
    return f"{order_id}-{counter}"

res = send_with_retries(fake_charge, "ord-812", 40, next_key)
print("result:", res, "keys sent:", used_keys)
check("retried twice", len(used_keys), 2)
check("same key on every retry", len(set(used_keys)), 1)
