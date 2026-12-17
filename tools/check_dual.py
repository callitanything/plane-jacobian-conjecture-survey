"""Reproduce the Q0046 weight and independent dual recurrence checks.

Tested with python-flint 0.9.0 and SymPy 1.14.0. No input files are read.
In the output F and G denote F_6 and F_10 in (489).
"""

from hashlib import sha256
from math import comb, factorial

import sympy as s
from flint import fmpq, fmpq_mpoly_ctx

ring = fmpq_mpoly_ctx.get(["t", "r", "b", "a", "h", "x"])
t, r, b, a, h, x = ring.gens()
one, zero = (ring.constant(1), ring.constant(0))
m = 5 * t + 1
Q = r**2 - 1


def choose(s, j):
    result = one
    for i in range(j):
        result = result * (s - i) / (i + 1)
    return result


def delta(i, d):
    return sum(
        (
            choose(d, i - j) * comb(i - j, j) * b ** (i - 2 * j) / 4**j
            for j in range(i // 2 + 1)
        )
    )


def row(w):
    """Coefficients of the powers W^(m-i) from (491)."""
    n = w // 2
    shift = [r * delta(i, fmpq(1, 2)) for i in range(n + 1)]
    shift[0], shift[1] = (zero, shift[1] + one / 2)
    powers = [[one] + [zero] * n]
    for _ in range(n):
        p = powers[-1]
        powers.append(
            [sum((p[i] * shift[j - i] for i in range(j + 1))) for j in range(n + 1)]
        )
    values = [zero for _ in range(3 * n // 2 + 1)]
    for j in range(n // 2 + 1):
        for l in range((n - 2 * j) // 3 + 1):
            c = choose(m / 3, j) * (-h) ** j * choose(t - j, l) * a**l
            d = n - 2 * j - 3 * l
            for u in range(d + 1):
                p = c * choose(2 * t - j - 2 * l, u) * (-1) ** u
                v = 3 * j + 4 * l + u
                for g in range(d - u + 1):
                    i = v + g
                    e = ((t + 2 * w) / 3 - i) / 2
                    z = sum(
                        (powers[g][f] * delta(d - u - f, e) for f in range(g, d - u + 1))
                    )
                    values[i] += p * choose(m - v, g) * z
    return values


def fingerprint(values):
    f = sum((value * x**i for i, value in enumerate(values)))
    content = "".join(
        (
            ",".join(map(str, (*idx, c.numerator, c.denominator))) + "\n"
            for idx, c in sorted(f.terms())
        )
    )
    return (len(f), sha256(content.encode()).hexdigest())


def project(w, index, left, right):
    """Clear denominators at each step in (482), then multiply by D^shift."""
    data = row(w)
    u = w % 6
    k = (7 * t - u) / 3
    shift = (w - u) // 3
    values = {index: left, index + 1: right}
    for i in range(index, -2 * shift, -1):
        n = m - i
        v = -2 * r * (n - k) * values[i] - n * Q * values[i + 1]
        values = {j: z * (n - 2 * k) for j, z in values.items()}
        values[i - 1] = v
    for i in range(index + 1, len(data) - 1):
        n = m - i
        v = -2 * r * (n - k) * values[i] - (n - 2 * k) * values[i - 1]
        values = {j: z * n * Q for j, z in values.items()}
        values[i + 1] = v
    for _ in range(shift):
        values = {
            i: values[i - 2] + 2 * r * values[i - 1] + Q * values[i]
            for i in range(min(values) + 2, max(values) + 1)
        }
    return sum((c * values[i] for i, c in enumerate(data)))


def h_substitute(f):
    num = -(m - 2) * Q * (r * ((14 * t + 1) * b**2 - 3) + 6 * (t + 1) * b)
    den = 8 * m
    degree = f.degrees()[4]
    return sum(
        (
            c * t**i * r**j * b**k * a**l * num**s * den ** (degree - s)
            for (i, j, k, l, s, _), c in f.terms()
        )
    )


def exact(numerator, denominator):
    quotient, remainder = divmod(numerator, denominator)
    if not remainder == 0:
        raise ValueError("Unexpected remainder in scaling (489)")
    return quotient


def scaled():
    obstruction = (
        (5 * t - (14 * t + 1) * r**2 / 3) * b**2 - 2 * r * (t + 1) * b + r**2 + 3 * t
    )
    if not project(4, 2, one, zero) == (t + 2) * (t + 5) * (t + 8) * obstruction / 216:
        raise ValueError("Weight four does not yield (485)")
    if not h_substitute(project(4, 2, zero, one)) == 0:
        raise ValueError("The second weight-four equation fails after (486)")
    n = 5 * t
    d6 = Q**3 * n * (n - 1) * (n - 2) * (t + 3) * (t + 6) * (t + 9) * (t + 12) / 81
    d10 = (
        Q**4
        * (n - 2)
        * (n - 3)
        * (n - 4)
        * (n - 5)
        * (t + 5)
        * (t + 8)
        * (t + 11)
        * (t + 14)
        * (t + 17)
        * (t + 20)
        / 729
    )
    p6 = project(6, 0, zero, one)
    p10 = project(10, 2, one, zero)
    if not (p6.degrees()[4], p10.degrees()[4]) == (1, 2):
        raise ValueError("Degree in h of the projected rows")
    F = exact(
        1620 * (n - 1) * (n - 2) * Q * h_substitute(p6), 7 * t * (7 * t - 3) * d6 * 8 * m
    )
    G = exact(
        -320 * 729 * m * (n - 2) * (n - 3) * (n - 4) * Q * h_substitute(p10),
        7 * (t + 2) * (7 * t - 4) * (t - 1) * d10 * (8 * m) ** 2,
    )
    return (F, G)


reduced = fmpq_mpoly_ctx.get(["j", "A", "z", "u"])
j, A, z, u = reduced.gens()


def mod_three(f, parity, power):
    if not (f.degrees()[3] == 1 and all((c.denominator == 1 for c in f.coeffs()))):
        raise ValueError("Expected integral coefficients and degree one in a")
    f1 = f.compose(1 + 3 * t, b * r, b, b * a, zero, zero)
    data = {}
    for (i, k, n, l, s, q), c in f1.terms():
        if not (s == q == 0 and n % 2 == parity):
            raise ValueError("Parity after the substitutions in Lemma 183")
        data[i, l, k, n // 2] = c * 3 ** (n // 2)
    g = reduced.from_dict(data) / (27 if not parity else 243)
    if not len(g) == (58 if not parity else 201):
        raise ValueError("Number of terms in the reduced variables")
    if not all((c.denominator == 1 for c in g.coeffs())):
        raise ValueError("Division by the power of three is inexact")
    return reduced.from_dict(
        {idx: int(c.numerator) % 3 for idx, c in g.terms() if idx[2] < power}
    )


weight_rows = {w: row(w) for w in (4, 6, 8, 10, 12)}
for w, coeffs in weight_rows.items():
    print(w, *fingerprint(coeffs))
F, G = scaled()
for label, p in zip("FG", (F, G)):
    lines = "".join(
        (
            ",".join(map(str, (*idx[:4], c.numerator, c.denominator))) + "\n"
            for idx, c in sorted(p.terms())
        )
    )
    print(label, len(p), sha256(lines.encode()).hexdigest())
if not mod_three(F, 0, 4) == (1 + 2 * A) * u**2 * z**3:
    raise ValueError("First residue in (490)")
if not mod_three(G, 1, 1) == j * u + (j + 1) * (u + 1) * A:
    raise ValueError("Second residue in (490)")
print("F/27 mod (3,z^4)", mod_three(F, 0, 4))
print("G/(243b) mod (3,z)", mod_three(G, 1, 1))
# Second path. Direct substitution in powers of epsilon^2 through order six.
# Here x=1/W and the common factor W^m has been removed.
N = 6
ctx = fmpq_mpoly_ctx.get(("t", "r", "b", "a", "h", "x"))
t, r, b, a, h, x = ctx.gens()
zero, one = (ctx.constant(0), ctx.constant(1))


def const(c):
    return [c] + [zero] * N


def add(A, B):
    return [u + v for u, v in zip(A, B)]


def scale(A, c):
    return [v * c for v in A]


def mul(A, B):
    return [sum((A[i] * B[n - i] for i in range(n + 1)), zero) for n in range(N + 1)]


def shift(A, n):
    return [zero] * n + A[: N + 1 - n]


def binom(alpha, k):
    out = one
    for i in range(k):
        out *= alpha - i
    return out / factorial(k)


def power(A, alpha):
    if not A[0] == one:
        raise ValueError("Power series has a non-unit constant term")
    U = A.copy()
    U[0] = zero
    out, term = (const(one), const(one))
    for k in range(1, N + 1):
        term = mul(term, U)
        out = add(out, scale(term, binom(alpha, k)))
    return out


P = const(one)
for n in range(1, N + 1):
    equation = add(
        add(power(P, ctx.constant(4)), scale(P, -1)),
        add(
            scale(shift(power(P, ctx.constant(2)), 1), b),
            scale(shift(const(one), 2), ctx.constant(1) / 4),
        ),
    )
    P[n] = -equation[n] / 3
if not all(
    (
        c == zero
        for c in add(
            add(power(P, ctx.constant(4)), scale(P, -1)),
            add(
                scale(shift(power(P, ctx.constant(2)), 1), b),
                scale(shift(const(one), 2), ctx.constant(1) / 4),
            ),
        )
    )
):
    raise ValueError("The series for P fails its implicit equation")
A = power(P, ctx.constant(-1) / 2)
Pinv = power(P, ctx.constant(-1))
C = add(add(A, scale(add(A, scale(P, -1)), r * x)), scale(shift(Pinv, 1), x / 2))
D = add(mul(P, mul(C, C)), scale(shift(C, 1), -x))
E = add(mul(D, D), scale(shift(const(one), 3), a * x**4))
pref = mul(A, [P[i] * (1 - 2 * i) for i in range(N + 1)])
result = const(zero)
for k in range(N // 2 + 1):
    term = mul(mul(power(C, t + 1 - k), power(E, t - k)), power(D, ctx.constant(k)))
    term = mul(pref, term)
    term = scale(shift(term, 2 * k), (-h * x**3) ** k * binom((5 * t + 1) / 3, k))
    result = add(result, term)
for w, coeffs in weight_rows.items():
    if result[w // 2] != sum((v * x**i for i, v in enumerate(coeffs)), zero):
        raise ValueError(f"Weight {w} differs under direct substitution")

# Solve the recurrence as rational functions, expanding D^2 after this step.
c = fmpq_mpoly_ctx.get(("t", "r", "b", "a"))
t, r, b, a = c.gens()
T, R = s.symbols("t r")
M = 5 * T + 1
Q = R**2 - 1


def polynomial(p):
    return c.from_dict(
        {(i, j, 0, 0): fmpq(int(v.p), int(v.q)) for (i, j), v in s.Poly(p, T, R).terms()}
    )


def calculate(w):
    K = (7 * T - (w - 6)) / 3
    L = (
        {0: s.Integer(0), -1: s.Integer(1)}
        if w == 6
        else {-2: s.Integer(1), -3: s.Integer(0)}
    )
    lo = -1 if w == 6 else -3
    hi = 0 if w == 6 else -2
    while hi < 4:
        n = M + hi
        L[hi + 1] = s.cancel((-2 * R * (n - K) * L[hi] - n * Q * L[hi - 1]) / (n - 2 * K))
        hi += 1
    while lo > (-4 if w == 6 else -7):
        n = M + lo
        L[lo - 1] = s.cancel((-(n - 2 * K) * L[lo + 1] - 2 * R * (n - K) * L[lo]) / (n * Q))
        lo -= 1
    scale = (
        1620 * (5 * T - 1) * (5 * T - 2) * Q / (7 * T * (7 * T - 3))
        if w == 6
        else -320
        * 729
        * M
        * (5 * T - 2)
        * (5 * T - 3)
        * (5 * T - 4)
        * Q
        / (7 * (T + 2) * (7 * T - 4) * (T - 1))
    )
    values = {k: s.cancel(scale * v) for k, v in L.items()}
    den = s.lcm([s.denom(v) for v in values.values()])
    nums = {k: polynomial(s.cancel(v * den)) for k, v in values.items()}
    coeff = {}
    hd = 8 * (5 * t + 1)
    hn = -(5 * t - 1) * (r * r - 1) * (r * ((14 * t + 1) * b * b - 3) + 6 * (t + 1) * b)
    terms = result[w // 2].to_dict()
    maxh = max((e[4] for e in terms))
    for (it, ir, ib, ia, ih, ix), v in terms.items():
        mon = c.from_dict({(it, ir, ib, ia): v}) * hn**ih * hd ** (maxh - ih)
        coeff[ix] = coeff.get(ix, c.constant(0)) + mon
    factors = [(r * r - 1) ** 2, 4 * r * (r * r - 1), 6 * r * r - 2, 4 * r, c.constant(1)]
    total = sum(
        (v * factors[j] * nums[j - i] for i, v in coeff.items() for j in range(5)),
        c.constant(0),
    )
    divisor = polynomial(den) * hd**maxh
    quotient, rem = divmod(total, divisor)
    if not rem == 0:
        raise ValueError(f"w={w}: nonzero polynomial remainder")
    return quotient


def digest(label, p):
    terms = sorted(p.to_dict().items())
    payload = "".join(
        (",".join(map(str, (*e, v.p, v.q))) + "\n" for e, v in terms)
    ).encode()
    print(label, "terms", len(terms), "sha256", sha256(payload).hexdigest())


c2 = fmpq_mpoly_ctx.get(("j", "A", "z", "u", "b"))
j, A, z, u, _ = c2.gens()


def transform(p, divisor, parity):
    out = c2.constant(0)
    for (it, ir, ib, ia), v in p.to_dict().items():
        power = ir + ib + ia
        if not power % 2 == parity:
            raise ValueError("Inconsistent parity in the independent calculation")
        out += (
            c2.constant(v)
            * (1 + 3 * j) ** it
            * A**ia
            * z**ir
            * (3 * u) ** ((power - parity) // 2)
        )
    out /= divisor
    return out


def report(label, p, zmax):
    terms = p.to_dict()
    bad = [(e, v) for e, v in terms.items() if v.q != 1]
    print(label, "integer:", not bad, "terms:", len(terms))
    if bad:
        raise ValueError(f"{label}: nonintegral coefficients: {bad[:5]}")
    reduced = c2.from_dict(
        {e: int(v.p) % 3 for e, v in terms.items() if e[2] < zmax and int(v.p) % 3}
    )
    expected = (1 + 2 * A) * u**2 * z**3 if zmax == 4 else j * u + (j + 1) * (u + 1) * A
    if reduced != expected:
        raise ValueError(f"{label} fails the independent modular comparison")
    print(label, "mod (3,z^%d):" % zmax, reduced)


for w in (6, 10):
    p = calculate(w)
    label = "F" if w == 6 else "G"
    expected = c.from_dict({idx[:4]: value for idx, value in (F if w == 6 else G).terms()})
    if p != expected:
        raise ValueError(f"{label}: independent dual and weight calculations disagree")
    digest(label, p)
    report(
        label + ("/27" if w == 6 else "/(243b)"),
        transform(p, 27 if w == 6 else 243, 0 if w == 6 else 1),
        4 if w == 6 else 1,
    )
