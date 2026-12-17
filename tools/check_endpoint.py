"""Reproduce the weight, valuation, and endpoint checks using python-flint 0.9.0.

Run with Python 3.10 or later. The generated weight polynomials are checked
against the recorded SHA-256 fingerprints before the later calculations.
The output names A, B, C stand for F, J1, J2 in the chapter.
"""

from hashlib import sha256
from flint import fmpq, fmpq_mpoly_ctx, fmpq_mpoly


class VerificationError(Exception):
    """A recorded identity or divisibility condition failed."""


ring = fmpq_mpoly_ctx.get(["t", "m", "r", "h"])
t, m, r, h = ring.gens()
one, zero = (ring.constant(1), ring.constant(0))
D, Q = ((m - t - 1) / 2, r**2 - 1)
lam, c = (h - r, r * h - 1)
b = (2 - t) * lam**2 / 3 + m * Q
C = m * (r * (h**2 + 1) - 2 * h) / 3


def choose(a, n):
    p = one
    for i in range(n):
        p = p * (a - i) / (i + 1)
    return p


def delta_power(n, exponent):
    delta = [one, 2 * lam, b, -C * c, C**2 / 4]
    f = [one]
    for i in range(1, n + 1):
        f.append(
            sum(
                (
                    ((exponent + 1) * j - i) * delta[j] * f[i - j]
                    for j in range(1, min(i, 4) + 1)
                )
            )
            / i
        )
    return f


def product(x, y):
    return [sum((x[j] * y[i - j] for j in range(i + 1))) for i in range(len(x))]


def row(w, j):
    """Terms W^(m-i) in (448), ordered by increasing i."""
    d = (t + 2 * w) / 3
    shift = [r * a for a in delta_power(w, fmpq(1, 2))]
    shift[0], shift[1], shift[2] = (zero, shift[1] - c, shift[2] + C / 2)
    powers = [[one] + [zero] * w]
    for _ in range(w):
        powers.append(product(shift, powers[-1]))
    values = [zero] * (w + 1)
    for a in range((w - 3 * j) // 2 + 1):
        n = w - 3 * j - 2 * a
        s = 2 * j + a
        factor = choose(D - j, a) * (-C) ** a
        for p in range(n + 1):
            i = s + p
            delta = delta_power(n, (d - i) / 2)
            coeff = sum((powers[p][k] * delta[n - k] for k in range(p, n + 1)))
            values[i] += factor * choose(m - s, p) * coeff
    return values


def dual(w, j, left, right):
    """Apply (361) in both directions, rescaling all earlier values for each denominator."""
    shifted = w in (3, 4)
    k = (D + m - 1 - (w - 3 if shifted else w)) / 3
    vals = {j: left, j + 1: right}
    for i in range(j, -2 if shifted else 0, -1):
        n = m - i
        value = -2 * r * (n - k) * vals[i] - n * Q * vals[i + 1]
        vals = {u: (n - 2 * k) * v for u, v in vals.items()}
        vals[i - 1] = value
    for i in range(j + 1, w):
        n = m - i
        value = -2 * r * (n - k) * vals[i] - (n - 2 * k) * vals[i - 1]
        vals = {u: n * Q * v for u, v in vals.items()}
        vals[i + 1] = value
    if shifted:
        return [vals[i - 2] + 2 * r * vals[i - 1] + Q * vals[i] for i in range(w + 1)]
    return [vals[i] for i in range(w + 1)]


def project_weight(w, j, left, right):
    values = dual(w, j, left, right)
    return [sum((x * y for x, y in zip(row(w, a), values))) for a in range(w // 3 + 1)]


def data():
    yield project_weight(3, 0, zero, one)
    yield project_weight(4, 0, 3 * m * Q, (t + 2) * lam)
    yield project_weight(5, 3, one, zero)
    yield project_weight(5, 3, zero, one)


def polynomials():
    (u, v), *rest = data()
    g = (2 * t + 3) * (r * h**3 - 3 * h**2 + 3 * r * h - r**2) + (6 * m + 3) * Q
    f = (m - 2) * (t + 3) * (t + 6) * (t - 3 * m + 3) * Q**2
    if not v == -r * f / 27:
        raise VerificationError("Coefficient of E in weight three (449)")
    if not u == m * (m - 1) * Q * g * f / 486:
        raise VerificationError("Constant term in weight three (432)")
    a = (t + 2) * (t + 5) * (t + 8) * (t - 3 * m + 5)
    b5 = (t + 4) * (t + 7) * (t + 10)
    factors = (
        f * m * (m - 3) * (m - 2) * a * Q**3 / 157464,
        -f * (m - 4) * (t + 1) * b5 * Q / 7085880,
        -f * (m - 4) * (m - 3) * b5 * Q**2 / 2361960,
    )
    result = []
    for (x, y), scale in zip(rest, factors):
        p = (v * x - u * y) / scale
        if not (p.degrees()[3] == 5 and p.leading_coefficient() > 0):
            raise VerificationError("Degree or leading sign in the three quintics")
        if not all((c.denominator == 1 for c in p.coeffs())):
            raise VerificationError("Nonintegral quintic")
        result.append(p)
    return result


def fingerprint(f):
    lines = [
        ",".join(map(str, (*index, value))) + "\n" for index, value in sorted(f.terms())
    ]
    return sha256("".join(lines).encode()).hexdigest()


def at_m_two(f):
    value = zero
    for (a, b, i, j), coefficient in f.terms():
        k = (i + j) // 2
        if not k <= 5:
            raise VerificationError("Insufficient power of t at the two centers")
        value += coefficient * t ** (a + 5 - k) * 2**b * (-3) ** k * (-t - 2) ** j
    return value


def identities(a, b, e):
    chi = (t + 4) * r**2
    if not e.subs({1: 0}) == 2 * r * (t - 2) * (t + 1) * (t + 2) * (chi - 3) * (r - h) ** 5:
        raise VerificationError("J2 at m=0")
    if (
        not b.subs({1: 0})
        == 2 * r**2 * (t - 2) * (t + 1) * (t + 2) * (chi - 9) * (r - h) ** 5
    ):
        raise VerificationError("J1 at m=0")
    if not a.compose(t, m, r, r) == 3 * m * r * Q**3 * (
        (6 * t * m - 3 * t + 5 * m - 5) * r**2 + 18 * m**2 - 12 * m - 6
    ):
        raise VerificationError("F at h=r")
    joint = (3 - (t + 1) * r**2) * r * e + (t + 1) * r**2 * b
    g = r * h**2 + r - 2 * h
    if not a.subs({1: 1}) == -3 * t * r * ((t - 1) * r**2 - (t + 2) * r * h + 3) * g**2:
        raise VerificationError("F at m=1")
    if not joint.subs({1: 1}) == 135 * t * (t + 2) * r**2 * Q * h * g**2:
        raise VerificationError("Linear combination at m=1")
    for j, p in enumerate((a, b, e)):
        if p.subs({0: 2, 1: 3, 2: 3, 3: -1}):
            raise VerificationError("Center t=2, m=3")
        if divmod(p.compose(-m - 2, m, r, 2 * r), 4 * r**2 - 3)[1]:
            raise VerificationError("Divisibility along the line in Lemma 167")
        if not all(((i + k) % 2 == int(j < 2) for _, _, i, k in p.monoms())):
            raise VerificationError("Inconsistent parity of the terms")
        if divmod(at_m_two(p), (t + 1) * (t + 4) ** 2)[1]:
            raise VerificationError("Divisibility at t=-1,-4 for m=2")


a, b, e = polynomials()
expected = (
    "1dd0c52c5c10b9ddbf7001d4154fa9387336bc3d7cfe5799d5b23fe314f376ef",
    "f5778779122439bec47a47f80ac08c60cbf9d0572f83f8b35c811a7be8a98cfa",
    "9d250d3f51757a178a6020e961cc46b23d7bfc5a90a77b7c34865c1560daacde",
)
for name, p, digest in zip("ABC", (a, b, e), expected):
    if fingerprint(p) != digest:
        raise VerificationError(f"Recorded polynomial fingerprint differs: {name}")
    print(name, len(p), fingerprint(p))
identities(a, b, e)
print("Elimination, specializations, line and centers verified")
chi = (t + 4) * r**2
u = ((chi - 3) * b - (chi - 9) * r * e) / (3 * m)
w = (e - e.subs({1: 0})) / m


def ord3(x):
    if not (x and x.denominator == 1):
        raise VerificationError("Expected a nonzero integer")
    n, v = (int(x), 0)
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def lower(f, m0, bounds, leading):
    terms = f.compose(3 * t - 1, 3 * m + m0, r, h).terms()
    found = set()
    for (l, n, i, j), x in terms:
        c, k = bounds[j]
        v = ord3(x)
        if not (2 * v + i >= 2 * c + k and v + i >= c + k):
            raise VerificationError("Lower bound on a valuation")
        if i == k and v == c and (leading[j] != "?"):
            if not l == n == 0:
                raise VerificationError("Alleged leading coefficient depends on T or M")
            if not int(x) // 3**v % 3 == (1 if leading[j] == "+" else 2):
                raise VerificationError("Sign of a leading term")
            found.add(int(j))
    if not found == {j for j, sign in enumerate(leading) if sign != "?"}:
        raise VerificationError("Missing leading term")
    print(m0, " ".join((f"{c}+{k}ρ{sgn}" for (c, k), sgn in zip(bounds, leading))))


def check_interval():
    aa = [(2, 1), (2, 0), (0, 3), (2, 0), (1, 1), (0, 2)]
    lower(a, 0, aa, "-++++-")
    lower(a, 2, aa, "++---+")
    lower(u, 0, [(3, 1), (3, 0), (2, 3), (3, 0), (2, 1), (2, 2)], "+---++")
    lower(w, 0, [(3, 0), (4, 1), (3, 0), (2, 1), (3, 2), (3, 1)], "+?+-??")
    lower(e, 2, [(3, 0), (3, 1), (3, 0), (2, 1), (2, 2), (3, 1)], "--+++?")
    endpoint = e.compose(3 * t - 1, 3 * m + 2, 3 * r, h) - 27 * (-1 + h**2 + r * h**3)
    if not all((ord3(c) >= 4 for c in endpoint.coeffs())):
        raise VerificationError("Specialization of J2 at the upper endpoint")
    lower(b, 1, [(4, 1), (3, 2), (4, 1), (2, 2), (3, 1), (3, 2)], "+??+??")
    lower(e, 1, [(3, 2), (2, 3), (2, 2), (2, 1), (2, 2), (2, 3)], "?-+-+-")


def replace_h(f, k):
    result = {}
    for (i, j, l, n), c in f.terms():
        if not l + k >= n:
            raise VerificationError("Negative exponent after the substitution x=rh")
        result[i, j, l + k - n, n] = c
    return ring.from_dict(result)


def check_m_one():
    first = replace_h(a, 3)
    v = (3 - (t + 1) * r**2) * replace_h(e, 4) + (t + 1) * r**2 * replace_h(b, 3)
    for name, f, bound in [("A", first, 1), ("V", v, 6)]:
        diff = (f - f.subs({1: 1})) / (m - 1)
        g = diff.compose(3 * t - 1, 3 * m + 1, r, h)
        if name == "A":
            g -= h**5
        if not all((2 * ord3(c) + i >= bound for (_, _, i, _), c in g.terms())):
            raise VerificationError("Valuation after division by m-1")
    print("Quotients at m=1, A congruent to x^5, V of valuation at least 3")


check_interval()
check_m_one()
# The remaining checks use the ring of polynomials in the 3-adic parameters.
ctx = fmpq_mpoly_ctx.get(["T", "M", "r", "h"])
T, M, r, h = ctx.gens()
one, zero = (ctx.constant(1), ctx.constant(0))


def mod(p, L):
    n = 3**L

    def residue(c):
        return (int(c.numerator) * pow(int(c.denominator), -1, n) + n // 2) % n - n // 2

    return ctx.from_dict({idx: residue(c) for idx, c in p.terms()})


def exact(p, n):
    if not all((c.denominator == 1 and int(c) % n == 0 for c in p.coeffs())):
        raise VerificationError("Inexact division in the truncated series")
    return p / n


def inverse(p, L):
    v = mod(p, 1)
    if not (v == one or v == -one):
        raise VerificationError("Reduction is not constant and invertible")
    for _ in range(L.bit_length()):
        v = mod(v * (2 - mod(p * v, L)), L)
    if not mod(p * v - one, L) == zero:
        raise VerificationError("Inverse at working precision")
    return v


def coefficients(low, t, m, j, L):
    yield one
    if low:
        term = one
        for i in range(1, 3 * L):
            term = (
                term * 3 * (m - 2 * i + 1) * (t + 2 * j + 3 - 6 * i) / (2 * i * (2 * i + 1))
            )
            yield mod(term, L)
    else:
        num, den = (one, one)
        for i in range(1, 6 * L + 4):
            num *= (m - 2 * i + 2) * (m - 2 * i + 1)
            den *= 2 * i * (6 * i - 3 * m + t + 2 * j)
            power, k = (1, i)
            while k:
                k //= 3
                power *= 3**k
            n = mod(exact(num, power), L)
            yield (mod(n * inverse(mod(exact(den, power), L), L), L) if n else zero)


def horner(arr, z, L):
    result = zero
    for c in reversed(arr):
        result = mod(result * z + c, L)
    return result


def solve(low, L):
    t, m = (3 * T - 1, 3 * M + (0 if low else 2))
    f, g = (list(coefficients(low, t, m, j, L)) for j in [0, 1])
    if not (mod(f[1], 1) == -one and mod(g[1], 1) == one):
        raise VerificationError("Linear terms of the series")
    if not all((not mod(c, 1) for c in f[2:] + g[2:])):
        raise VerificationError("Nonlinear terms of the series")
    z = one
    for _ in range(L):
        z = mod(z + horner(f, z, L), L)
    if horner(f, z, L):
        raise VerificationError("Iteration did not find a root")
    H = horner([v * (2 * i + 1 if low else m - 2 * i) for i, v in enumerate(g)], z, L)
    ratio = mod(H * inverse(mod((t + 2) * horner(g, z, L), L), L), L)
    if low:
        x = mod(3 * z - (9 * z - 1) * ratio, L)
    else:
        x = mod(1 - (3 - z) * ratio, L)
    return (t, m, z, x)


def evaluate(p, low, t, m, z, x, L):
    s = z if low else mod(3 * inverse(z, L), L)
    odd = next(((i + j) % 2 for (_, _, i, j), v in p.terms()))
    result = zero
    for (i, j, l, k), v in p.compose(t, m, r, h).terms():
        if not (l + k) % 2 == odd:
            raise VerificationError("Parity under a change of square root")
        n = (l - k - odd) // 2 + 3 if low else (l + k - odd) // 2
        if not n >= 0:
            raise VerificationError("Negative exponent of the unit root")
        term = mod(v * T**i * M**j * (3**l if low else 1), L)
        for _ in range(n):
            term = mod(term * s, L)
        for _ in range(k):
            term = mod(term * x, L)
        result += term
    return mod(result, L)


def critical():
    lam, c = (h - r, r * h - 1)
    B = (2 - T) * lam**2 / 3 + M * (r**2 - 1)
    C = M * (r * (h**2 + 1) - 2 * h) / 3
    i, j, k = (2 * r, 2 * c, -C)
    l, n, o = (r**2 - 3, 2 * r * c - 4 * lam, c**2 - B)
    return 9 * ((i * o - k * l) ** 2 - (i * n - j * l) * (j * o - k * n))


def low_end():
    L = 5
    params = solve(True, L)
    for name, p, expected in [
        ("U", u, 1 - M),
        ("C", e, T**2 - T),
        ("A", a, M**2 - T**2),
        ("9Res", critical(), -((T - M) ** 2)),
    ]:
        ans = mod(exact(evaluate(p, True, *params, L), 3**4), 1)
        print(name, ans)
        if not ans == mod(expected, 1):
            raise VerificationError("Incorrect residue at the upper endpoint")


def high_end():
    # Rows (445) and (446), with the second pair of variables denoted by T,M.
    residues = {
        "A": (-(T**2) - T + M**2, T + M**2 - M),
        "B+C": (-(T**2) * M + T * M**2 + T * M - M**3 + M**2 - M, T - M**3 - M**2 + M),
        "B+3A": (-(T**3) - T**2 * M - T**2 - T * M + M**2, -T + M**2 - M),
    }
    L = 12
    params = solve(False, L)
    av, bv, cv = [evaluate(p, False, *params, L) for p in (a, b, e)]
    for name, p, k, l in [
        ("A", av, 6, 2),
        ("B+C", bv + cv, 8, 3),
        ("B+3A", bv + 3 * av, 8, 2),
    ]:
        g = exact(p, 3**k)
        q, rem = divmod(g, T + M + 1)
        if mod(rem, L - k):
            raise VerificationError("Nonzero remainder modulo the comparison line")
        if not L - k - l >= 1:
            raise VerificationError("Insufficient precision after division")
        print(name, mod(q, 1))
        q1 = exact(q.compose(9 * T - 1, 3 * M, r, h), 3**l)
        if (mod(q, 1), mod(q1, 1)) != residues[name]:
            raise VerificationError(f"Incorrect residues in (445) or (446) for {name}")
        print("  after substitution", str(mod(q1, 1)).replace("T", "X").replace("M", "Y"))


# Transfer the verified polynomials to the context used for endpoint output.
a, b, e = (fmpq_mpoly(str(p).replace("t", "T").replace("m", "M"), ctx) for p in (a, b, e))
chi = (T + 4) * r**2
u = ((chi - 3) * b - (chi - 9) * r * e) / (3 * M)
low_end()
high_end()
