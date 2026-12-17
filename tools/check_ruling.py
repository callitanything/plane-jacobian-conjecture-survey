"""Reproduce Calculation 321 using the two recurrences over Q(L).

The rank conclusion uses the two kernel vectors and the nonzero minor.
See routes/curves/elimination.md for (934)-(939), the geometric hypotheses and the
reduction from the kernel to squarefreeness. Only (934)-(939) are computed.
No external input files are read. Assertions are required.
"""

from hashlib import sha256
from itertools import pairwise
from math import lcm

from flint import fmpz, fmpz_mat, fmpz_poly, nmod_poly
from sympy import QQ, ring

WEIGHTS = (5, 6, 7, 8, 9, 10, 9)


def equations():
    K = QQ.frac_field("L")
    (L,) = K.gens
    R, y3, y2, h, y1 = ring("y3,y2,h,y1", K)
    D = 2 * L - 1
    u = (L - 1) / (4 * L + 1)
    s = {0: R.one, 1: y3, 2: y2, 3: y1}
    O = R.zero

    # Coefficients of t^(1-n) in w=H Y'/Y and v=Lw-t.
    w, v = {}, {}
    for n in range(4):
        w[n] = (
            (4 - n) * s[n]
            - (6 - n) * h * s.get(n - 2, O)
            - sum(w[a] * s[n - a] for a in range(n))
        )
        v[n] = L * w[n] - (n == 0) * R.one
    v2 = {n: sum(v[a] * v[n - a] for a in range(n + 1)) for n in range(4)}
    r2 = {n: -L * u * v2[n] for n in range(3)}
    r3 = {
        n: 2 * L * u * (1 - u) / 3 * sum(v2[a] * v[n - a] for a in range(n + 1))
        for n in range(4)
    }
    r3[3] += 2 * L * u**2 * v[0] * v2[3]

    # Solve for the four Xi coefficients and s[4],...,s[9] in the second-order equation.
    X = {}
    V = {n: -2 * r2[n] / (D * L**2) for n in range(3)}
    V[0] -= 2 / L

    def second(n):
        def term(j):
            return (4 - j) * (3 - j) * s.get(j, O)

        return (
            term(n)
            - 2 * h * term(n - 2)
            + h**2 * term(n - 4)
            + sum(
                ((4 - n + k) * X.get(k, O) - V.get(k, O)) * s.get(n - k, O)
                for k in range(4)
            )
        )

    for n in range(4):
        X[n] = -second(n) / (4 - (3 - n) / D)
        if n < 3:
            V[n] += (3 - n) * X[n] / D
        assert not second(n)
    theta = 40 * (4 * L - 1) / ((4 * D - 3) * (8 * L + 2))
    assert X[0] == R(-2 - theta)
    for n in range(4, 10):
        s[n] = -second(n) / (n * (n - 5 + theta))
        assert not second(n)
    sq = sum(s[i] * s[9 - i] for i in range(10))
    s[10] = -sum(s[i] * s[10 - i] for i in range(1, 10)) / 2

    # Construct E and solve for the five G_4 coefficients in the third-order equation.
    E = {
        n: 12
        / (L**3 * (L - 1))
        * (
            r3[n]
            - (L * (2 - n) + 2) * r2.get(n, O)
            + L * h * (4 - n) * r2.get(n - 2, O)
        )
        for n in range(4)
    }
    E[0] += 8 * (L + 1) * (2 * L + 1) / (L**2 * (L - 1))
    E[2] -= (24 / L**2 + (24 / L**2 + 16) / (L - 1)) * h
    dy = s
    for k in (4, 5, 6):
        dy = {
            n: (k - n) * dy[n] - (k - n + 2) * h * dy.get(n - 2, O) for n in range(11)
        }
    G = {}

    def third(n):
        return -8 * dy[n] + sum(
            (E.get(k, O) + (2 * (L - 1) * (4 - n + k) - 4 + k) * G.get(k, O))
            * s.get(n - k, O)
            for k in range(5)
        )

    for n in range(5):
        G[n] = -third(n) / (8 * (L - 1) - 4 + n)
        assert not third(n)
    eqs = [third(n) for n in range(5, 11)] + [sq]
    for n, e in zip(WEIGHTS, eqs, strict=True):
        assert e and all(a + 2 * b + 2 * c + 3 * d == n for a, b, c, d in e)

    def at_base(t):
        return sum(4 ** (i + r) * 6**j * c for (i, j, _, r), c in t.items())

    assert [at_base(s[n]) for n in range(11)] == [1, 4, 6, 4, 1, 0, 0, 0, 0, 0, 0]
    assert all(
        all(i + 2 * j + 2 * k + 3 * r == n for i, j, k, r in p) for n, p in s.items()
    )
    return eqs


def integer_equations(eqs):
    """Make each equation primitive over Z[L], preserving it for L >= 6."""
    output = []
    for eq in eqs:
        coeffs = iter(eq.values())
        den = next(coeffs).denom
        for coef in coeffs:
            den = den.lcm(coef.denom)
        assert den.LC > 0
        for f, _ in den.factor_list()[1]:
            shifted = fmpz_poly()
            for j in range(f.degree(), -1, -1):
                shifted = shifted * fmpz_poly([6, 1]) + int(f.get((j,), 0))
                assert f.get((j,), 0) == int(f.get((j,), 0))
            assert all(c > 0 for c in shifted.coeffs()) or all(
                c < 0 for c in shifted.coeffs()
            )
        ce = {m: c.numer * den.exquo(c.denom) for m, c in eq.items()}
        lcd = lcm(*(int(k.denominator) for c in ce.values() for k in c.values()))
        assert all(int(k * lcd) == k * lcd for c in ce.values() for k in c.values())
        pol = {
            m: fmpz_poly([int(c.get((i,), 0) * lcd) for i in range(c.degree() + 1)])
            for m, c in ce.items()
        }
        it = iter(pol.values())
        div = next(it)
        for f in it:
            div = div.gcd(f)
        assert div.degree() == 0 and div[0] > 0
        assert all((p // div) * div == p for p in pol.values())
        output.append({m: f // div for m, f in pol.items()})
    degrees = [max(f.degree() for f in eq.values()) for eq in output]
    assert degrees == [11, 14, 18, 23, 29, 29, 23]
    print("equation degrees in L", *degrees)
    return output


def mono(d):
    return (
        [
            (d - 2 * b - 2 * c - 3 * r, b, c, r)
            for b in range(d // 2 + 1)
            for c in range((d - 2 * b) // 2 + 1)
            for r in range((d - 2 * b - 2 * c) // 3 + 1)
        ]
        if d >= 0
        else []
    )


def mac(E, d):
    cols = {a: j for j, a in enumerate(mono(d))}
    rows = []
    for n, e in zip(WEIGHTS, E, strict=True):
        for v in mono(d - n):
            rows.append(
                {cols[tuple(a + b for a, b in zip(v, w))]: c for w, c in e.items()}
            )
    return rows, len(cols)


def check_kernel(equations):
    """Check value and derivative with respect to h at b. The product rule covers all rows."""
    for e in equations:
        a, b = fmpz_poly(), fmpz_poly()
        for (i, j, n, r), p in e.items():
            u = p * 4 ** (i + r) * 6**j
            a += u
            b += n * u
        assert not a and not b
    assert mono(12)[-2:] == [(0, 5, 1, 0), (0, 6, 0, 0)]
    print("value and derivative vanish for all seven equations")


def interpolation(arr):
    # p(-k) with k=0,...,N, delta^k p(0)=(-1)^k k! * Newton coeff
    fact = fmpz(1)
    a = []
    for i in range(len(arr)):
        if i:
            fact *= -i
        val, rem = divmod(arr[0], fact)
        assert not rem
        a.append(val)
        arr = [v - u for u, v in pairwise(arr)]
    r = fmpz_poly()
    for i in range(len(a) - 1, -1, -1):
        r = r * fmpz_poly([i, 1]) + a[i]
    return r


def minor(equations):
    rows, m = mac(equations, 12)
    assert (len(rows), m) == (58, 57)
    M = [
        [rows[i].get(j, fmpz_poly()) for j in range(55)]
        for i in range(58)
        if i not in (28, 39, 57)
    ]

    def ev(k):
        return fmpz_mat([[c(k) for c in r] for r in M]).det()

    deg = sum(max(f.degree() for f in row) for row in M)
    assert deg == 946
    vals = [ev(-i) for i in range(deg + 1)]
    D = interpolation(vals)
    assert D.degree() <= deg and D and all(D(-k) == v for k, v in enumerate(vals))
    print("matrix", len(rows), m, "minor", len(M), "degree bound", deg)
    return D // D.content()


def quotient(D):
    factors = [
        ([-1, 8], 1),
        ([-7, 8], 3),
        ([-3, 0, 8], 6),
        ([-41, 20, 96], 10),
        ([-3, 8], 12),
        ([-11, 8], 16),
        ([-17, 20, 32], 17),
        ([-5, 4], 20),
        ([1, 4], 21),
        ([-27, 6, 8], 25),
        ([9, -44, 32], 27),
        ([13, -100, 32], 41),
        ([-5, 8], 69),
        ([-3, 4], 155),
    ]
    divisor = fmpz_poly([1])
    for coeffs, m in factors:
        f = fmpz_poly(coeffs)
        assert all(c > 0 for c in f(fmpz_poly([6, 1])).coeffs())
        divisor *= f**m
    R = D // divisor
    assert R * divisor == D and D.degree() == 938 and R.degree() == 389
    for label, p in [("det", D), ("quotient", R)]:
        print(
            label,
            "degree",
            p.degree(),
            "sha256",
            sha256(" ".join(map(str, p.coeffs())).encode()).hexdigest(),
        )
    return R


def check_no_root(coeffs):
    p = 229
    assert all(p % k for k in range(2, 16))
    P = nmod_poly([int(c) for c in coeffs], p)
    L = nmod_poly([0, 1], p)
    g = P.gcd(L**p - L)
    assert g == nmod_poly([1], p)
    print("gcd modulo", p, "with L^229-L", g)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    eqs = integer_equations(equations())
    check_kernel(eqs)
    remaining = quotient(minor(eqs))
    check_no_root(remaining.coeffs())
