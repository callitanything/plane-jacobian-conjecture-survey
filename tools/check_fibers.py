"""Exact substitutions for the example in Cassou-Noguès (2007), §4.

Run python3 -I tools/check_fibers.py in the survey directory.
Rational coefficients and negative exponents are allowed between stages.
"""

from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

arithmetic = run_path(str(Path(__file__).with_name("check_collision.py")))
Polynomial = arithmetic["Polynomial"]
x, y = arithmetic["coordinates"](2)
one = arithmetic["one"](2)
inverse = Polynomial([((-1, 0), F(1))])


def multiple(p, c):
    return Polynomial((e, F(c) * a) for e, a in p.items())


def substitute(p, a, b):
    result = Polynomial([])
    for (i, j), c in p.items():
        result += multiple(a**i * b**j, c)
    if any(min(e) < 0 for e in result):
        raise ArithmeticError("A pole survived the substitution")
    return result


def on_axis(p):
    return {j: F(c) for (i, j), c in p.items() if not i}


def gcd_degree(p, q):
    """Euclidean algorithm for the partials restricted to the exceptional line."""
    while q:
        while p and max(p) >= max(q):
            n, m = max(p), max(q)
            scale = p[n] / q[m]
            for j, c in q.items():
                k = j + n - m
                p[k] = p.get(k, 0) - scale * c
                if p[k] == 0:
                    del p[k]
        p, q = q, p
    if not p:
        raise ArithmeticError("Both partials vanish identically")
    return max(p)


def check():
    f = y**2 + (x**2 + x + multiple(one, F(-1, 2))) * y + multiple(x, F(1, 4))
    b = multiple(x, F(-1, 4)) + x**2 * y
    # In the intermediate coordinates (x,y) denotes (v,w).
    second = substitute(f, inverse + b, b)
    if on_axis(second) != {0: F(-1, 4), 1: 1}:
        raise ArithmeticError("Wrong extension to v = 0")
    line = multiple(x, F(-5, 36)) + multiple(y, F(512, 45)) + (-1) * one
    for v, w in [(F(8, 5), F(55, 512)), (F(-4, 5), F(5, 64))]:
        if line.evaluate((v, w)) or any(second.derivative(i).evaluate((v, w)) for i in (0, 1)):
            raise ArithmeticError("Expected a critical point on the specified line")
    printed = F(8, 5), F(55, 112)
    if not all(second.derivative(i).evaluate(printed) for i in (0, 1)):
        raise ArithmeticError("Recheck the printed coordinate on page 245")

    w = multiple(x, F(-5, 144)) + x**2 * y
    v = multiple(inverse + one + multiple(w, F(-512, 45)), F(-36, 5))
    last = substitute(second, v, w)
    if gcd_degree(*(on_axis(last.derivative(i)) for i in (0, 1))) != 0:
        raise ArithmeticError("Critical point on x = 0")
    a = F(2**66, 5**12)
    for weight, face in [
        ((1, -1), x**9 * (x * y + multiple(one, F(-5, 144)))**9),
        ((-1, 3), y**3 * (x**3 * y + multiple(one, F(-45, 512)))**6),
    ]:
        degrees = {e: weight[0] * e[0] + weight[1] * e[1] for e in last}
        leading = {e: c for e, c in last.items() if degrees[e] == max(degrees.values())}
        if max(degrees.values()) != 9 or leading != multiple(face, a):
            raise ArithmeticError("Wrong Newton face")
    print("The first substitution gives w - 1/4 at v = 0.")
    print("Both critical points lie on the line with the corrected ordinate 55/512.")
    print(f"The final polynomial has {len(last)} terms, the two stated faces and no critical point on x = 0.")


if __name__ == "__main__":
    check()
