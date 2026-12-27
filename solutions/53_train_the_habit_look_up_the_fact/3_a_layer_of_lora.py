# Exercise 53.3: A layer of LoRA (about 20 minutes)
#
# Write the three functions behind an adapter. A matrix is a list of rows. `times(matrix,
# x)` runs one list of numbers through it, and it's ready to use.
#
# - `start(outputs, inputs, rank, rng)` returns the thin pair, `(A, B)`. `A` has `rank`
#   rows of `inputs` numbers, each of them small and random: `rng.gauss(0, 0.02)`. `B` has
#   `outputs` rows of `rank` zeros.
# - `layer(W, A, B, scale, x)` returns what the frozen `W` makes of `x`, plus what the
#   thin pair makes of it: first through `A`, then through `B`. The second part is
#   multiplied by `scale`, a setting that says how much the adapter counts.
# - `merge(W, A, B, scale)` returns one new matrix that does the work of all three, for
#   when you only need one adapter and want no extra steps. `W` belongs to all the
#   branches, so leave it as it is.


def times(matrix, x):
    return [sum(m * v for m, v in zip(row, x))
            for row in matrix]


def start(outputs, inputs, rank, rng):
    A = [[rng.gauss(0, 0.02) for _ in range(inputs)]
         for _ in range(rank)]
    B = [[0.0] * rank for _ in range(outputs)]
    return A, B


def layer(W, A, B, scale, x):
    extra = times(B, times(A, x))
    return [w + scale * e for w, e in zip(times(W, x), extra)]


def merge(W, A, B, scale):
    columns = list(zip(*A))
    return [[w + scale * sum(b * a for b, a in zip(thin, col))
             for w, col in zip(row, columns)]
            for row, thin in zip(W, B)]


# ---- The checks: leave these as they are ----
def check(what, got, wanted):
    """Compares what you got with what was wanted, and stops at the first difference."""
    if got == wanted:
        print(f"ok       {what}")
    else:
        print(f"not yet  {what}\n           got:    {got!r}\n           wanted: {wanted!r}")
        raise SystemExit(1)


import copy
import random


def near(numbers):
    return [round(float(n), 6) for n in numbers]


rng = random.Random(53)
W = [[rng.uniform(-1, 1) for _ in range(5)] for _ in range(3)]
frozen, x = copy.deepcopy(W), [1.0, -2.0, 0.5, 3.0, 0.25]
A, B = start(3, 5, 2, rng)
check("A is 2 rows of 5", [len(row) for row in A], [5, 5])
check("B is 3 rows of 2", [len(row) for row in B], [2, 2, 2])
check("A has ten different numbers, and none of them is zero", len({n for row in A for n in row} - {0}), 10)
check("they're small", max(abs(n) for row in A for n in row) < 0.2, True)
check("on the first day, the adapter changes nothing", near(layer(W, A, B, 2.0, x)), near(times(frozen, x)))
B[0][0] = 1.0
check("each row of B is a list of its own, and starts as zeros", [row[0] for row in B], [1.0, 0.0, 0.0])

A, B = [[1.0, 0.0, 2.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0, 4.0]], [[0.5, 0.0], [0.0, -1.0], [2.0, 1.0]]
trained = copy.deepcopy((A, B))
base = times(frozen, x)  # A makes [2, -1] of x, and B makes [1, 1, 3] of that
check("after training", near(layer(W, A, B, 1.0, x)), near([base[0] + 1, base[1] + 1, base[2] + 3]))
check("at half the scale", near(layer(W, A, B, 0.5, x)), near([base[0] + 0.5, base[1] + 0.5, base[2] + 1.5]))
one = merge(W, A, B, 0.5)
check("one matrix, as big as W", [len(row) for row in one], [5, 5, 5])
check("it does the work of all three", near(times(one, x)), near(layer(W, A, B, 0.5, x)))
other = [0.0, 1.0, -1.0, 2.0, 7.0]
check("on other numbers too", near(times(one, other)), near(layer(W, A, B, 0.5, other)))
check("and W, A and B are as they were", (W, A, B), (frozen, *trained))
