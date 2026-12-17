"""Check examples from the survey, including the characteristic-two pair.

Run with python3 -I tools/check_collision.py from this survey directory.
A polynomial is a dictionary from exponent tuples to exact coefficients.
All products are expanded exactly. This file requires only the standard library.
"""

from fractions import Fraction
from itertools import permutations
from math import prod


class Polynomial(dict):
    """Integer polynomials with zero coefficients removed."""

    def __init__(self, terms):
        super().__init__()
        for exponent, coefficient in terms:
            self[exponent] = self.get(exponent, 0) + coefficient
            if not self[exponent]:
                del self[exponent]

    def __add__(self, other):
        return Polynomial((*self.items(), *other.items()))

    def __mul__(self, other):
        if isinstance(other, int):
            return Polynomial((e, other * c) for e, c in self.items())
        return Polynomial(
            (tuple(i + j for i, j in zip(e, f, strict=True)), c * d)
            for e, c in self.items()
            for f, d in other.items()
        )

    __rmul__ = __mul__

    def __pow__(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("A nonnegative integer power is required")
        if n == 0:
            if not self:
                raise ValueError("Dimension needed for the constant polynomial")
            return one(len(next(iter(self))))
        return prod([self] * (n - 1), start=self)

    def derivative(self, axis):
        return Polynomial(
            (tuple(a - (j == axis) for j, a in enumerate(e)), c * e[axis])
            for e, c in self.items()
            if e[axis]
        )

    def evaluate(self, point):
        return sum(
            c * prod(a**i for a, i in zip(point, e, strict=True)) for e, c in self.items()
        )


def one(n):
    return Polynomial([((0,) * n, 1)])


def coordinates(n):
    return tuple(Polynomial([(tuple(int(i == j) for j in range(n)), 1)]) for i in range(n))


def determinant(components):
    total = Polynomial([])
    n = len(components)
    matrix = [[f.derivative(j) for j in range(n)] for f in components]
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
        partials = [matrix[i][j] for i, j in enumerate(perm)]
        # Multiply sparse entries first to limit intermediate expansions.
        total += (-1) ** inversions * prod(sorted(partials, key=len), start=one(n))
    return total


def restrict_to_lift(polynomial):
    """Collect Laurent coefficients after x=1/s, y=-3s/2, z=13s^2/2."""
    powers = {}
    for (i, j, k), coefficient in polynomial.items():
        power = -i + j + 2 * k
        term = coefficient * Fraction(-3, 2) ** j * Fraction(13, 2) ** k
        powers[power] = powers.get(power, 0) + term
    return {power: value for power, value in powers.items() if value}


def check_dilation(components, a, b):
    """Dilation of H at a, with the uniformizer treated as an indeterminate."""
    x, y, z = coordinates(3)
    shifted = z + Polynomial([((0, 0, 0), a[2])])

    def translate(f):
        moved = sum(
            (c * x**i * y**j * shifted**k for (i, j, k), c in f.items()),
            start=Polynomial([]),
        )
        return Polynomial((e, c) for e, c in moved.items() if any(e))

    first, second, third = map(translate, components)
    normalized = (
        Polynomial((e, c * Fraction(1, 2)) for e, c in third.items()),
        second + Polynomial((e, c * Fraction(3, 8)) for e, c in third.items()),
        first,
    )
    if determinant(normalized) != one(3):
        raise ArithmeticError("The normalized determinant is not one")
    for axis, component in enumerate(normalized):
        # Substitute sX and divide by s, with s=32T. A degree j term has
        # T-degree j-1. Derivatives in the three variables commute with
        # this operation up to substitution, preserving determinant one.
        scaled = Polynomial(
            (e + (sum(e) - 1,), c * 32 ** (sum(e) - 1)) for e, c in component.items()
        )
        if any(c.denominator != 1 for c in scaled.values()):
            raise ArithmeticError("The dilation has nonintegral coefficients")
        reduction = Polynomial((e[:3], c) for e, c in scaled.items() if e[3] == 0)
        if reduction != (x, y, z)[axis]:
            raise ArithmeticError("The reduction is not the identity")
        # At (b-a)/(32T) all surviving terms must have T-degree -1.
        difference = tuple(Fraction(j - i, 32) for i, j in zip(a, b, strict=True))
        if any(e[3] - sum(e[:3]) != -1 for e in scaled):
            raise ArithmeticError("Incorrect power in the Laurent evaluation")
        if scaled.evaluate((*difference, 1)):
            raise ArithmeticError("The Laurent coefficient at the extra zero is nonzero")
    print("The dilation at (0, 0, -1/4) is integral, reduces to X and has an extra zero.")


def check_three():
    ONE = one(3)
    x, y, z = coordinates(3)
    c = ONE + x * y
    b = 4 * ONE + 3 * x * y
    components = (
        c**3 * z + y**2 * c * b,
        y + 3 * x * c**2 * z + 3 * x * y**2 * b,
        2 * x + (-3) * x**2 * y + (-1) * x**3 * z,
    )
    if determinant((x, y, z)) != ONE or determinant((x, x, z)):
        raise ArithmeticError("Determinant checks on two linear maps failed")
    det = determinant(components)
    if det != {(0, 0, 0): -2}:
        raise ArithmeticError(f"Unexpected determinant {det}")
    points = (
        (0, 0, Fraction(-1, 4)),
        (1, Fraction(-3, 2), Fraction(13, 2)),
        (-1, Fraction(3, 2), Fraction(13, 2)),
    )
    values = {tuple(f.evaluate(p) for f in components) for p in points}
    if len(set(points)) != 3 or values != {(Fraction(-1, 4), 0, 0)}:
        raise ArithmeticError(f"Collision check failed for {points} with values {values}")
    print("The determinant is -2. Three distinct inputs map to (-1/4, 0, 0).")
    lifted = tuple(restrict_to_lift(f) for f in components)
    if lifted != ({2: Fraction(-1, 4)}, {}, {}):
        raise ArithmeticError(f"Unexpected Laurent coefficients {lifted}")
    print("On the lift the image is (-s^2/4, 0, 0), where s^2 = 1 - t.")
    check_dilation(components, *points[:2])


def check_five():
    """Expand Meng and Yang, arXiv:2607.22198v2, pp. 5–6, Theorem 6.1."""
    variables = coordinates(5)
    x, y, u, v, w = variables
    c = one(5) + x * y
    b = 4 * one(5) + 3 * x * y
    A = u * c**3 + 3 * x * v * c**2 + (-1) * x**3 * w
    B = u * y**2 * c * b + v * (y + 3 * x * y**2 * b) + w * (2 * x + (-3) * x**2 * y)
    potential = A**2 + 13 * A + 2 * B
    if (max(map(sum, potential)), len(potential)) != (14, 42):
        raise ArithmeticError("Unexpected degree or number of monomials")
    grad = tuple(potential.derivative(i) for i in range(5))
    if determinant(variables) != one(5) or determinant(grad) != 128 * one(5):
        raise ArithmeticError("Unexpected Hessian determinant")
    points = ((1, Fraction(-3, 2), 0, 0, 0), (-1, Fraction(3, 2), 0, 0, 0))
    values = {tuple(f.evaluate(p) for f in grad) for p in points}
    if len(set(points)) != 2 or values != {(0, 0, Fraction(-1, 2), 0, 0)}:
        raise ArithmeticError(f"Gradient collision check failed for {points} with values {values}")
    print("The degree-14 potential has 42 terms, Hessian determinant 128 and a gradient collision.")


def check_mod_four():
    """Compare two printed formulas and the first obstruction to lifting."""
    x, y = coordinates(2)
    z = x + x**2 * y
    U = z + (x * z)**2
    V = y + (x * z)**2 * z
    P = x + x**2 * y + x**4 + x**6 * y**2
    Q = y + x**5 + x**6 * y + x**7 * y**2 + x**8 * y**3

    def reduce_two(f):
        return Polynomial((e, c % 2) for e, c in f.items())

    if (reduce_two(U), reduce_two(V)) != (P, Q):
        raise ArithmeticError("The characteristic-two expansion differs from Mondello's pair")
    for point in ((0, -1), (1, -1)):
        if (P.evaluate(point) % 2, Q.evaluate(point) % 2) != (0, 1):
            raise ArithmeticError("The collision modulo two was lost")
    printed = Q + x**6 * y**2 + (-1) * x**7 * y**2
    if reduce_two(determinant((P, printed))) != one(2) + x**8 * y**2:
        raise ArithmeticError("Unexpected determinant for BGV v1, Example 28.8")
    for pair in ((U, V), (P, Q)):
        error = determinant(pair) + (-1) * one(2)
        if reduce_two(error):
            raise ArithmeticError("The determinant is not one modulo two")
        # Exact forms miss just the odd-odd exponents in characteristic two.
        obstruction = Polynomial(
            ((i, j), (c // 2) % 2) for (i, j), c in error.items() if i % 2 and j % 2
        )
        if obstruction != x * y + x**7 * y + x**9 * y**3:
            raise ArithmeticError("Unexpected mod-four obstruction class")
    print("Both representatives give the obstruction xy + x^7 y + x^9 y^3 modulo two.")


if __name__ == "__main__":
    check_three()
    check_five()
    check_mod_four()
