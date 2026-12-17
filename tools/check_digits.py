"""Compare the coefficient and point-count formulas in the digits chapter.

Run python3 -I tools/check_digits.py from the survey directory.
The one- and two-digit cases use F_3 and F_9, respectively. The latter
is F_3[i], with i^2 = -1. All operations use exact integer arithmetic.
"""

from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from runpy import run_path

arithmetic = run_path(str(Path(__file__).with_name("check_collision.py")))
Polynomial = arithmetic["Polynomial"]
determinant = arithmetic["determinant"]
one = arithmetic["one"]
x, y = arithmetic["coordinates"](2)


def reduce_mod_three(poly):
    return Polynomial((exponent, n % 3) for exponent, n in poly.items())


def digit(poly, q):
    """Take both exponents equal to -1 mod q and remove the last digits."""
    return Polynomial(
        ((i // q, j // q), n % 3)
        for (i, j), n in poly.items()
        if i % q == j % q == q - 1
    )


def operators(P, Q, q, s):
    """Expand each digit on the full space, then pass to the quotient."""
    exponents = [(i, d - i) for d in range(s + 1) for i in range(d + 1)]
    basis = [x**i * y**j for i, j in exponents]
    powers = {(i, j): reduce_mod_three(P**i * Q**j)
              for i, j in product(range(q), repeat=2)}
    result = {}
    reconstructed = [Polynomial([]) for _ in basis]
    for i, j in powers:
        mult = powers[q - 1 - i, q - 1 - j]
        coeffs = [digit(mult * v, q) for v in basis]
        if coeffs[0] != (one(2) if (i, j) == (0, 0) else {}):
            raise ArithmeticError("Unexpected action on constants")
        for a, f in enumerate(coeffs):
            if any(sum(e) > s for e in f):
                raise ArithmeticError("An image left the degree bound")
            frobenius = Polynomial(((q * u, q * v), n) for (u, v), n in f.items())
            reconstructed[a] += frobenius * powers[i, j]
        result[i, j] = tuple(
            tuple(f.get(e, 0) for f in coeffs[1:]) for e in exponents[1:]
        )
    if list(map(reduce_mod_three, reconstructed)) != basis:
        raise ArithmeticError("The digits do not reconstruct the input")
    return result


def compose(A, B):
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) % 3
                       for col in zip(*B)) for row in A)


def mul(z, w):
    a, b = z
    c, d = w
    return ((a * c - b * d) % 3, (a * d + b * c) % 3)


def total(values):
    a = b = 0
    for u, v in values:
        a += u
        b += v
    return (a % 3, b % 3)


@cache
def power(z, n):
    return (1, 0) if n == 0 else mul(z, power(z, n - 1))


def monomial(point, i, j):
    a, b = point
    return mul(power(a, i), power(b, j))


def value(poly, point):
    return total(mul((c, 0), monomial(point, *e)) for e, c in poly.items())


def verify(label, P, Q, expected_sizes):
    if reduce_mod_three(determinant((P, Q))) != one(2):
        raise ArithmeticError("Jacobian is not one")
    s = max(map(sum, P)) + max(map(sum, Q)) - 2
    single = operators(P, Q, 3, s)
    for q, expected in zip((3, 9), expected_sizes, strict=True):
        matrices = single if q == 3 else operators(P, Q, q, s)
        field = list(product(range(3), range(q // 3)))
        plane = list(product(field, repeat=2))
        fibers = Counter((value(P, a), value(Q, a)) for a in plane)
        if len(fibers) != expected:
            raise ArithmeticError("Incorrect image size")
        traces = {}
        for (i, j), matrix in matrices.items():
            if q == 9 and compose(single[i // 3, j // 3], single[i % 3, j % 3]) != matrix:
                raise ArithmeticError("The two-digit and composed matrices disagree")
            traces[i, j] = sum(row[k] for k, row in enumerate(matrix)) % 3
            moment = total(
                mul((fibers[a] - 1, 0), monomial(a, q - 1 - i, q - 1 - j))
                for a in plane
            )
            if moment != (traces[i, j], 0):
                raise ArithmeticError("Trace and fiber counts disagree")
        nonzero = sum(t != 0 for t in traces.values())
        if bool(nonzero) != (expected != q * q):
            raise ArithmeticError("Trace test and permutation test disagree")
        print(f"{label:16} q={q}  image={len(fibers):2}/{q*q}"
              f"  nonzero traces={nonzero:2}/{q*q}  trace(00)={traces[0, 0]}")
        if label == "plus" and q == 9 and traces[0, 0] != 2:
            raise ArithmeticError("Expected trace -1")


if __name__ == "__main__":
    verify("identity", x, y, (9, 81))
    u = x + y**2
    verify("two shears", u, y + u**2, (9, 81))
    verify("plus", x + x**3, y, (9, 27))
    verify("minus", x + (-1) * x**3, y, (3, 27))
