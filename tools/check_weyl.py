"""Verify two sets of preprint formulas using only rational arithmetic.

See routes/operators/operators.md for conventions and the scope of the checks.
The input formulas are Long (arXiv:2608.23777v1, (12)-(19)) and Kiselev
(doi:10.5281/zenodo.24897505, pp. 1-3). No coefficient tables are needed.

Use x, y = 2-3*x*q and V = 3*x^2*d_x + (2-6*x*q)*d_q, with x and y
inverted. We also use the symbol V = 3*x^2*p + (2-6*x*q)*z in the
commutative calculation. The bracket is oriented by [d_x,x] = {p,x} = 1.
Terms are x^i y^j V^k with coefficients on the left. Since V(x) = 3*x^2
and V(y) = -3*x*y, the derivative of x^i y^j has coefficient 3*(i-j).
"""

from fractions import Fraction as Q
from functools import lru_cache
from math import comb


class Symbols(dict):
    """Laurent polynomials in x,y and an ordinary polynomial variable V."""

    def __init__(self, terms=()):
        super().__init__()
        for key, coefficient in terms:
            if not isinstance(coefficient, (int, Q)) or key[2] < 0:
                raise ArithmeticError((key, coefficient))
            self[key] = self.get(key, 0) + coefficient
            if not self[key]:
                del self[key]

    @classmethod
    def term(cls, i=0, j=0, k=0, c=1):
        return cls([((i, j, k), c)])

    def __add__(self, other):
        if isinstance(other, (int, Q)):
            other = self.term(c=other)
        return type(self)((*self.items(), *other.items()))

    __radd__ = __add__

    def __neg__(self):
        return type(self)((e, -c) for e, c in self.items())

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if isinstance(other, (int, Q)):
            return type(self)((e, c * other) for e, c in self.items())
        if type(self) is not type(other):
            raise TypeError("Mixed products are undefined")
        return type(self)(self.products(other))

    def __rmul__(self, other):
        if not isinstance(other, (int, Q)):
            return NotImplemented
        return self * other

    def __truediv__(self, scalar):
        return self * Q(1, scalar)

    def __pow__(self, n):
        if n < 0:
            ((i, j, k), c), = self.items()
            if k:
                raise ArithmeticError("Only Laurent monomials may be inverted")
            return self.term(i * n, j * n, c=Q(c) ** n)
        result = self.term()
        for _ in range(n):
            result = result * self
        return result

    def products(self, other):
        for (i, j, k), c in self.items():
            for (u, v, w), d in other.items():
                yield (i + u, j + v, k + w), c * d

    def bracket(self, other):
        """On symbols the bracket is determined by {V,x}, {V,y}, {x,y}."""
        def terms():
            for (i, j, k), c in self.items():
                for (u, v, w), d in other.items():
                    factor = 3 * (k * (u - v) - w * (i - j))
                    if factor:
                        yield (i + u + 1, j + v, k + w - 1), factor * c * d

        return type(self)(terms())


class Operators(Symbols):
    """Ordered differential operators. Multiplication uses Leibniz's rule."""

    def products(self, other):
        for (i, j, k), c in self.items():
            for (u, v, w), d in other.items():
                coeff = c * d
                for h in range(k + 1):
                    yield (i + u + h, j + v, k + w - h), comb(k, h) * coeff
                    coeff *= 3 * (u - v + h)
                    if not coeff:
                        break

    def bracket(self, other):
        return self * other - other * self


def variables(ring):
    x, y, V = ring.term(i=1), ring.term(j=1), ring.term(k=1)
    return x, y, V, (2 - y) * x**-1 / 3


def derivative_D0(f):
    """Bracket with D0 = (1+3*x*q)/2 * d_x - 3*q^2 * d_q.

    Direct differentiation gives D0(x)=(3-y)/2, D0(y)=(2-y)(1-y)/(2x)
    and [D0,V]=9*q*V/2, including for symbols with the chosen orientation.
    """
    ring = type(f)
    x, y, V, q = variables(ring)
    dx = (3 - y) / 2
    dy = (2 - y) * (1 - y) * x**-1 / 2
    dV = 9 * q * V / 2

    @lru_cache(None)
    def power(k):
        if not k:
            return ring()
        return power(k - 1) * V + V**(k - 1) * dV

    result = ring()
    for (i, j, k), c in f.items():
        term = ring.term(i, j, c=c)
        result += term * (i * dx * x**-1 + j * dy * y**-1) * V**k
        result += term * power(k)
    return result


def poisson_map():
    """Return R,T,S and the correction to D0 in Long's notation.

    The variable w below is the y in Long (13). The script's y = 2-3*x*q
    is Kiselev's auxiliary variable throughout both calculations.
    """
    x, y, V, q = variables(Symbols)
    beta = V - 9 * q**2
    w = q - x * beta / 3
    u = x * w
    R = 2 * x - 3 * x**2 * w - x**3 * beta
    S = w + 3 * x * (1 + u)**2 * beta + 3 * x * w**2 * (4 + 3 * u)
    T = -((1 + u)**3 * beta + w**2 * (1 + u) * (4 + 3 * u)) / 2
    H = (w**4 * (18 * u**2 + 78 * u + 125) / 20
         + 3 * beta * w**2 * (u**3 + 5 * u**2 + 10 * u - 5) / 10
         - beta**2 * (9 * u + 2) / 6 - x**2 * beta**3 / 6)
    return R, T, S, H


def weyl_map():
    """Return r,T,S,P in Kiselev's notation, with D = D0 + P."""
    x, y, V, _ = variables(Operators)
    r = x * y
    b = 1 - 15 * y**2 / 4 + 9 * y**3 / 8 - 99 * y**2 * (y - 2)**2 / 32
    integral = Operators(((0, j + 1, 0), Q(c, j + 1)) for (_, j, _), c in b.items())
    K0 = b - r**2 * V / 3
    H = K0 - r**3 * y**-1 / 2
    Z = y**-1 * (H**2 - 1)
    A = Z**2 + 24 * K0
    B = Z * A + 12 * H * Z + 216 * y
    S = r**-2 * (A - 24)
    T = r**-1 * B / 5184
    f = 9 * y - 5 * r * derivative_D0(y)
    P = r**-4 * (-r**2 * f * V / 3 + 9 * y * b - 15 * integral - Z
                 - 4 * r**3 * S * T + 144 * r * T + 4 * r**3) / 5
    return r, T, S, P


def polynomial_coefficients(f):
    """Substitute y=2-3*x*q in each left coefficient, leaving V to the right."""
    def terms():
        for (i, j, k), c in f.items():
            if j < 0:
                raise ArithmeticError("A denominator in y remains")
            for n in range(j + 1):
                yield (i + n, n, k), c * comb(j, n) * 2**(j - n) * (-3)**n

    # The middle exponent now belongs to q. No further multiplication in this basis.
    expanded = Symbols(terms())
    if any(i < 0 for i, _, _ in expanded):
        raise ArithmeticError("A denominator in x remains")
    return expanded


def check(data, orders):
    r, T, S, correction = data
    cls = type(r)
    x, y, V, q = variables(cls)
    one, zero = cls.term(), cls()
    if r != x * (2 - 3 * x * q):
        raise ArithmeticError("The split coordinate does not match")
    if V.bracket(q) != 2 - 6 * x * q or V.bracket(x) != 3 * x**2:
        raise ArithmeticError("Wrong sign on a coordinate bracket")
    if derivative_D0(q) != -3 * q**2:
        raise ArithmeticError("Wrong derivative of q")

    def with_D(f):
        return derivative_D0(f) + correction.bracket(f)

    for name, value, expected in (
        ("T,r", T.bracket(r), zero), ("S,r", S.bracket(r), zero),
        ("D,r", with_D(r), one), ("S,T", S.bracket(T), one),
        ("D,T", with_D(T), zero), ("D,S", with_D(S), zero),
    ):
        if value != expected:
            raise ArithmeticError(f"Bracket {name} has {len(value - expected)} wrong terms")
    degrees = tuple(max(k for _, _, k in polynomial_coefficients(f))
                    for f in (r, T, correction, S))
    if orders != degrees or degrees[2] <= 1:
        raise ArithmeticError(f"Unexpected momentum degrees {degrees}")
    print(f"{cls.__name__}: polynomial coefficients, six brackets and split coordinate verified."
          f" Orders {degrees}.")


if __name__ == "__main__":
    check(poisson_map(), (0, 3, 5, 2))
    check(weyl_map(), (0, 6, 10, 4))
