# Exercise 53.3: One LoRA layer
#
# Write `init_lora(d_in, d_out, rank)` and `lora_forward(x, W, A, B)` using plain Python
# lists. `init_lora` returns `(A, B)` where `A` has `rank` rows of `d_in` values (`0.1`
# each) and `B` has `d_out` rows of `rank` zeros (`0.0`). `lora_forward` returns `[W @ x +
# B @ (A @ x)]` as a list of floats.


def init_lora(d_in: int, d_out: int, rank: int):
    A = [[0.1 for _ in range(d_in)] for _ in range(rank)]
    B = [[0.0 for _ in range(rank)] for _ in range(d_out)]
    return A, B


def lora_forward(x: list[float], W: list[list[float]], A: list[list[float]], B: list[list[float]]) -> list[float]:
    def matvec(M, v):
        return [sum(m * vi for m, vi in zip(row, v)) for row in M]
    base = matvec(W, x)
    delta = matvec(B, matvec(A, x))
    return [b + d for b, d in zip(base, delta)]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


W = [[1.0, 2.0], [3.0, 4.0], [0.5, -0.5]]
x = [2.0, -1.0]
A, B = init_lora(2, 3, 2)
check("A shape", (len(A), len(A[0]) if A else 0), (2, 2))
check("B shape", (len(B), len(B[0]) if B else 0), (3, 2))
check("B starts at zero", all(v == 0.0 for row in B for v in row), True)
check("starts by changing nothing", lora_forward(x, W, A, B), [0.0, 2.0, 1.5])

B[0][0] = 10.0
B[2][1] = -5.0
changed = [round(v, 6) for v in lora_forward(x, W, A, B)]
check("after nudging B", changed, [1.0, 2.0, 1.0])
