"""Reconstruct the 12-to-18 variable example in the matrices chapter.

Run python3 -I tools/check_cubic.py from the survey directory.
Only the standard library and the survey's own polynomial arithmetic are used.
The expansion of the final determinant uses minors of a sparse matrix.
"""

from functools import cache
from pathlib import Path
from runpy import run_path

arithmetic = run_path(str(Path(__file__).with_name("check_collision.py")))
Polynomial = arithmetic["Polynomial"]
coordinates = arithmetic["coordinates"]
one = arithmetic["one"]


def jacobian_det(polys):
    """Compute the polynomial determinant, expanding sparse rows first."""
    n = len(polys)
    rows = [{j: v for j in range(n) if (v := f.derivative(j))} for f in polys]
    order = sorted(range(n), key=lambda i: len(rows[i]))
    inversions = sum(order[i] > order[j] for i in range(n) for j in range(i + 1, n))

    @cache
    def expand(cols):
        if not cols:
            return one(n)
        row = rows[order[n - len(cols)]]
        total = Polynomial([])
        for k, j in enumerate(cols):
            if j in row:
                cofactor = expand(cols[:k] + cols[k + 1:])
                if cofactor:
                    total += (-1) ** k * row[j] * cofactor
        return total

    return (-1) ** inversions * expand(tuple(range(n)))


def initial():
    """The map F and the two inputs on page 26 of arXiv:2610.24889v1."""
    x = (None, *coordinates(12))
    a, b, c = x[1:4]
    v = one(12) + 2 * a * b
    y = (
        a + (-3) * a**2 * b + (-1) * a**3 * c,
        3 * v**2 * a * c + (9 * v**2 + (-6) * v + (-2) * one(12)) * b,
        v**3 * c + (6 * v**2 + 2 * v) * b**2,
        x[4] + a**2 * c + 3 * a * b,
        x[5] + b**3,
        x[6] + a**2,
        x[7] + a * c,
        x[8] + b**2,
        x[9] + a * x[5],
        x[10] + a * x[8],
        x[11] + a * x[9],
        x[12] + a * b + a * x[10],
    )
    points = (
        (0, 1, -8, 0, -1, 0, 0, -1, 0, 0, 0, 0),
        (-1, 1, 4, -1, -1, -1, 4, -1, -1, -1, -1, 0),
    )
    return y, points


def reduce_degree(outputs):
    """Apply the displayed E on page 26 before collecting terms by degree."""
    y = (None, *outputs)
    return (
        y[1] + y[6] * y[7],
        y[2] + 12 * y[1] * y[8] + 12 * y[4] * y[10] + (-12) * y[7] * y[12],
        y[3] + 8 * y[1] * y[5] + (-12) * y[4] * y[8] + 8 * y[4] * y[9]
        + 12 * y[7] * y[10] + (-8) * y[7] * y[11],
        *y[4:],
    )


def part(f, degree):
    return Polynomial((e, c) for e, c in f.items() if sum(e) == degree)


def check_map(name, polys, points):
    n = len(polys)
    if any(len(e) != n for f in polys for e in f):
        raise ArithmeticError(f"Wrong number of variables at {name}")
    if jacobian_det(polys) != one(n):
        raise ArithmeticError(f"Jacobian determinant is not one at {name}")
    values = {tuple(f.evaluate(point) for f in polys) for point in points}
    expected = (0, 1) + (0,) * (n - 2)
    if n == 18:
        expected = expected[:-1] + (1,)
    if len(set(points)) != 2 or values != {expected}:
        raise ArithmeticError(f"Collision failed at {name} with values {values}")
    print(f"{name} in {n} variables, determinant one, common output {expected}")


def scaled_input(h, lifts):
    """Conjugate by the diagonal change x_11 -> x_11/2 in van Rijn's (S1)."""
    def term(i, e, c):
        q, r = divmod(c * (2 if i == 10 else 1), 2**e[10])
        if r:
            raise ArithmeticError("Expected integral coefficients after scaling")
        return e, q

    scaled = tuple(Polynomial(term(i, e, c) for e, c in g.items()) for i, g in enumerate(h))
    points = tuple(p[:10] + (2 * p[10],) + p[11:] for p in lifts)
    return scaled, points


def multiply(left, right):
    """Sparse polynomial matrices indexed by (row, column)."""
    product = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            if j == k:
                product[i, l] = product.get((i, l), Polynomial([])) + a * b
    return {ij: f for ij, f in product.items() if f}


def check_power(h, lifts):
    scaled, points = scaled_input(h, lifts)
    if sum(map(len, scaled)) != 45:
        raise ArithmeticError("Incorrect number of cubic terms")
    x = coordinates(18)
    check_map("Scaled map", tuple(a + g for a, g in zip(x, scaled, strict=True)), points)
    derivative = {(i, j): v for i, g in enumerate(scaled) for j in range(18)
                  if (v := g.derivative(j))}
    power = derivative
    for _ in range(15):
        power = multiply(power, derivative)
    witness = 288 * x[0]**10 * x[1]**4 * x[2]**3 * x[17]**15
    if power.get((3, 17)) != witness or len(power) != 5 or sum(map(len, power.values())) != 10:
        raise ArithmeticError("Unexpected sixteenth power")
    if multiply(power, derivative):
        raise ArithmeticError("Nonzero seventeenth power")
    print("Nilpotency index 17, witness at (4, 18) in power 16", witness)
    return scaled, points


def main():
    y, points = initial()
    check_map("Extended map", y, points)
    f = reduce_degree(y)
    check_map("Cubic map", f, points)
    q = tuple(part(g, 2) for g in f)
    c = tuple(part(g, 3) for g in f)
    if f != tuple(x + a + b for x, a, b in zip(coordinates(12), q, c, strict=True)):
        raise ArithmeticError("Expected a normalized cubic map")
    rows = [j for j, g in enumerate(c) if g]
    if rows != list(range(5)):
        raise ArithmeticError(f"Unexpected rows with a cubic term {rows}")

    for n in (17, 18):
        def embed(g):
            return Polynomial((e + (0,) * (n - 12), t) for e, t in g.items())

        x = coordinates(n)
        w = x[17] if n == 18 else one(n)
        h = [w * embed(g) for g in q]
        for j, i in enumerate(rows):
            h[i] += (-1) * w**2 * x[12 + j]
            h.append(embed(c[i]))
        if n == 18:
            h.append(Polynomial([]))
            if any(sum(e) != 3 for g in h for e in g):
                raise ArithmeticError("The last perturbation must be homogeneous cubic")
        polys = tuple(a + b for a, b in zip(x, h, strict=True))
        lifts = tuple(
            p + tuple(-c[i].evaluate(p) for i in rows) + ((1,) if n == 18 else ())
            for p in points
        )
        check_map("Stabilized map", polys, lifts)
        if n == 18:
            print("Lifts at w = 1", lifts)
            return check_power(h, lifts)


if __name__ == "__main__":
    main()
