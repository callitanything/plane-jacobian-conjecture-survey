"""Exact checks for the corrections in Q0084 and Q0085, with SymPy 1.14."""

from sympy import I, S, Matrix, Poly, cancel, diff, expand, symbols

x, z, t = symbols("x z t")
u = x**2 * z
v = 1 + u
r = x * v
p = r**2 + t * v + t**2 * z * (2 * v - 1) / 6
q = (
    r**3
    + 3 * t * r * (2 * v - 1) / 4
    + t**2 * x * z * (4 * u**2 + 6 * u + 5) / 8
    + t**3 * x * z**2 / 4
)


def jacobian(a, b):
    return diff(a, x) * diff(b, z) - diff(a, z) * diff(b, x)


def verify_jet():
    # Reconstruct s from s^2 = p. The product p*s has the required cube.
    pc = [expand(p).coeff(t, n) for n in range(4)]
    sc = [r]
    for n in range(1, 4):
        known = sum(sc[j] * sc[n - j] for j in range(1, n))
        sc.append(cancel((pc[n] - known) / (2 * r)))
    for n in range(4):
        cn = sum(pc[j] * sc[n - j] for j in range(n + 1))
        err = expand(q).coeff(t, n) - cn + (3 * sc[n - 1] / 4 if n else 0)
        expected = -1 / (32 * r * x**2) if n == 3 else 0
        assert cancel(err - expected) == 0
    assert cancel(jacobian(r**2, expected)) == -S.One / 8
    for center in ({x: 1, z: 0}, {x: -1, z: -2}):
        assert (r.subs(center), expected.subs(center)) == (1, -S.One / 32)
    print("Jet through order three, two centers and determinant at t=0 verified.")


def verify_correction():
    d = 1 + t * z * (32 * u**3 + 44 * u**2 - 18 * u + 5) / 6
    d -= t**2 * z**2 * (4 * u - 1) / 3
    assert expand(8 * jacobian(p, q) + t**3 * d) == 0
    h = Poly(d, z).integrate()
    assert h.degree() == 5 and h.nth(0) == 0
    assert h.LC() == 16 * t * x**6 / 15
    print("Exact Jacobian and quintic leading term verified.")
    return h


def verify_independence(h):
    left, right = Poly(p, z), Poly(q, z)
    assert (left.degree(), right.degree()) == (2, 3)
    a, b = left.LC(), right.LC()
    assert a == x**6 + t**2 * x**2 / 3 and b == x**9 + t**2 * x**5 / 2
    # The orders at x=0 are 2 and 5, so b^2/a^3 has order 4.
    a1, b1 = left.nth(1), right.nth(2)
    for coefficient in (a, a1, h.LC(), h.nth(4)):
        assert expand(coefficient.subs(x, -x) - coefficient) == 0
    for coefficient in (b, b1):
        assert expand(coefficient.subs(x, -x) + coefficient) == 0
    assert expand(a.subs(x, I * x) + a) == expand(b.subs(x, I * x) - I * b) == 0
    shift = h.nth(4) / (5 * h.LC())
    f = cancel(a1 / a - 2 * shift)
    g = cancel(b1 / b - 3 * shift)
    determinant = f * g.subs(x, I * x) - g * f.subs(x, I * x)
    denominator = 8 * x**6 * (t**2 + 2 * x**4) * (t**2 + 3 * x**4)
    assert cancel(denominator * determinant) == -3 * t**5
    print("Parities and the full determinant in (1202) verified.")


def verify_surface():
    # Reduce in the surface coordinate ring without dividing by s.
    s, a, w, b = symbols("s a W B")
    relation = s**2 * z - a * (a - 1)
    f = s**2 + t * a + t**2 * z / 12
    g = s**3 + 3 * t * s * (2 * a - 1) / 4 + t**2 * s * z / 2

    def reduce_surface(expr):
        return Poly(expr, a).rem(Poly(relation, a)).as_expr()

    defect = reduce_surface(16 * (f * (f - 3 * t / 4) ** 2 - g**2))
    assert Poly(defect - t**3 * a, t).rem(Poly(t**4, t)).is_zero
    determinant = Matrix([f, g, relation]).jacobian([s, a, z]).det()
    assert reduce_surface(16 * determinant + t**3 * (1 + 2 * t * z * (2 * a - 1) / 3)) == 0

    sextic = (
        8 * s**6 - 84 * w * s**4 + 176 * b * s**3
        + (81 * t**2 / 4 - 144 * w**2) * s**2 + 48 * b * w * s - 4 * b**2
    )
    assert reduce_surface(sextic.subs({w: f - t / 2, b: g})) == 0
    left = (-2 * b - 10 * s**3 + 12 * s * w) / (9 * s)
    right = (8 * b + 4 * s**3 - 12 * s * w) / (3 * s)
    back = {a: left / t + S.Half, z: right / t**2}
    assert cancel(f.subs(back) - w - t / 2) == cancel(g.subs(back) - b) == 0
    assert cancel(81 * s**2 * t**2 * relation.subs(back) - sextic) == 0
    print("Surface identity, volume factor and sextic in both directions verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    verify_jet()
    verify_independence(verify_correction())
    verify_surface()
