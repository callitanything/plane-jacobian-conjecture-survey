"""Exact symbolic weight calculations over Q[t,r,h,D].

Run from the survey directory with python -I tools/check_weights.py
Requires Python 3.10+ and python-flint. The formulas (361), (369)–(373)
and (382)–(386) define the calculations. All parameters remain indeterminate.
The three tables in routes/elliptic/weights.md are checked against the computed values.
"""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import re

from flint import fmpq, fmpq_mpoly_ctx


ring = fmpq_mpoly_ctx.get(["t", "r", "h", "D"])
t, r, h, D = ring.gens()
one, zero = ring.constant(1), ring.constant(0)
m, Q = 3 * t + 1, r**2 - 1
lam, c = h - r, r * h - 1
b = (2 - t) * lam**2 / 3 + m * Q
C = m * (r * (h**2 + 1) - 2 * h) / 3
g = (2 * t + 3) * (r * h**3 - 3 * h**2 + 3 * r * h - r**2) + 9 * (2 * t + 1) * Q


def binomial(a, n):
    p = one
    for i in range(n):
        p = p * (a - i) / (i + 1)
    return p


def delta_power(n, exponent):
    # Coefficients of Delta^exponent by the recurrence following (373).
    delta = [one, 2 * lam, b, -C * c, C**2 / 4]
    f = [one]
    for i in range(1, n + 1):
        f.append(
            sum(
                ((exponent + 1) * j - i) * delta[j] * f[i - j]
                for j in range(1, min(i, 4) + 1)
            )
            / i
        )
    return f


def series_product(x, y):
    return [sum(x[j] * y[i - j] for j in range(i + 1)) for i in range(len(x))]


def weight_row(w, j):
    # Expand the coefficient of phi_j by the finite sum (373), also at weight 8.
    d = (t + 2 * w) / 3

    shift = [r * a for a in delta_power(w, fmpq(1, 2))]
    shift[0], shift[1], shift[2] = zero, shift[1] - c, shift[2] + C / 2
    powers = [[one] + [zero] * w]
    for _ in range(w):
        powers.append(series_product(shift, powers[-1]))
    values = [zero] * (w + 1)
    for a in range((w - 4 * j) // 2 + 1):
        for e in range((w - 4 * j - 2 * a) // 3 + 1):
            n = w - 4 * j - 2 * a - 3 * e
            s = 3 * j + a + 2 * e
            factor = binomial(t - j, a) * binomial(t - j - a, e) * (-C) ** a * (-D) ** e
            for p in range(n + 1):
                i = s + p
                delta = delta_power(n, (d - i) / 2)
                coeff = sum(powers[p][k] * delta[n - k] for k in range(p, n + 1))
                values[i] += factor * binomial(m - s, p) * coeff
    return values


def functional_values(w, j, left, right):
    # Extend the functional using (361); weights 3 and 4 use (365).
    shifted = w in (3, 4)
    k = (4 * t - (w - 3 if shifted else w)) / 3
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


def evaluate_weight(w, j, left, right):
    values = functional_values(w, j, left, right)
    return [
        sum(x * y for x, y in zip(weight_row(w, a), values, strict=True))
        for a in range(w // 4 + 1)
    ]


def substitute_d_once(p):
    if p.degrees()[3] > 1:
        raise ArithmeticError("D occurs with degree above one")
    return r * p.subs({3: 0}) - m * Q * g * p.derivative(3) / 6


def weight_conditions():
    # Check (370) and construct F, H, M from (371) and (372).
    (third,) = evaluate_weight(3, 0, zero, one)
    scale = -4 * (t + 3) * (t + 6) * (3 * t - 1) * Q**2 * t**2 / 81
    if third != scale * (6 * r * D + m * Q * g):
        raise ArithmeticError("Unexpected factor in (370)")
    v4, p4 = evaluate_weight(4, 0, 3 * m * Q, (t + 2) * lam)
    v5, p5 = evaluate_weight(5, 3, one, zero)
    v6, p6 = evaluate_weight(5, 3, zero, one)

    a = (t + 2) * (t + 5) * (t + 8) * (4 * t - 1)
    b5 = (t - 1) * (t + 4) * (t + 7) * (t + 10)
    w = 3 * t - 2
    expressions = [
        (1180980 * substitute_d_once(v4 * p6 - v6 * p4), a * b5 * w**2 * Q**4),
        (-787320 * substitute_d_once(v5 * p6 - v6 * p5), (t + 1) * b5**2 * w * Q**3),
        (3542940 * (v4 * p5 - v5 * p4).subs({3: 0}), (t + 1) * a * b5 * w * Q**3),
    ]
    for numerator, denominator in expressions:
        p, remainder = divmod(numerator, denominator)
        if remainder or p.degrees()[2:] != (6, 0):
            raise ArithmeticError("Inexact division or wrong degree in (371) or (372)")
        if not (all(x.denominator == 1 for x in p.coeffs())):
            raise ArithmeticError("Nonintegral F, H or M")
        yield p


def valuation_three(n):
    if not n:
        raise ArithmeticError("Valuation requires a nonzero coefficient")
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def coefficient_digest(p):
    data = "".join(f"{i},{j},{k},{x}\n" for (i, j, k, _), x in sorted(p.terms()))
    return sha256(data.encode()).hexdigest()


def print_coefficient_table(p):
    # For each r^i h^j, report the minimum 3-adic valuation over all a.
    coeffs = {}
    for (a, i, j, _), x in p.compose(2 + 3 * t, r, h, D).terms():
        coeffs.setdefault((int(i), int(j)), {})[int(a)] = int(x)
    rows = []
    for j in range(7):
        cells = []
        candidates = []
        for i in range(12):
            terms = coeffs.get((i, j))
            if not terms:
                continue
            val = min(valuation_three(n) for n in terms.values())
            initial = {
                a: n // 3**val % 3 for a, n in terms.items() if valuation_three(n) == val
            }
            sign = {1: "+", 2: "-"}.get(initial.get(0)) if len(initial) == 1 else None
            cells.append(f"{i}:{val}{sign or '*'}")
            candidates.append((val, i, sign is not None))
        print(j, " ".join(cells))
        rows.append(candidates)
    if not (all(i < 12 for i, j in coeffs)):
        raise ArithmeticError("Coefficient table omits a column")
    return rows


def apply(coeffs, functional):
    return sum(a * b for a, b in zip(coeffs, functional, strict=True))


def weight_eight_correction(values):
    # Correction at weight 8 from (382) and (384), after applying the functional.
    M, a, eta = m - 4, t - 1, (t + 4) / 6
    S = [r * x for x in delta_power(3, fmpq(1, 2))]
    S[0], S[1], S[2] = zero, S[1] - c, S[2] + C / 2
    f = delta_power(3, eta - fmpq(1, 2))
    if values[6] or S[1] != -Q:
        raise ArithmeticError("Correction in (384) has an unexpected term")
    return (
        values[4] * delta_power(3, eta)[3]
        + values[5] * (M * sum(f[3 - i] * S[i] for i in range(1, 4)) - a * C * f[1])
        + values[7] * binomial(M, 3) * S[1] ** 3
    )


def substitute_d(p, power):
    # Substitute D from (370), clearing its denominator by r^power.
    if p.degrees()[3] > power:
        raise ArithmeticError("D occurs above the allowed degree")
    value = zero
    for i in range(power + 1):
        value += r ** (power - i) * (-m * Q * g / 6) ** i * p.subs({3: 0})
        p = p.derivative(3) / (i + 1)
    return value


def resonance_conditions():
    # Eliminate phi_1 and kappa in (383) to obtain L and P in (385).
    fourth = functional_values(4, 0, 3 * m * Q, (t + 2) * (h - r))
    fifth = functional_values(5, 3, one, zero)
    sixth = functional_values(5, 3, zero, one)
    eighth = functional_values(8, 6, zero, one)
    if fifth[4] or not sixth[4] or apply(weight_row(8, 2), eighth):
        raise ArithmeticError("Functional fails to separate corrections in (383) or (384)")
    v4, b4 = (apply(weight_row(4, j), fourth) for j in (0, 1))
    v5, b5 = (apply(weight_row(5, j), fifth) for j in (0, 1))
    v6, b6 = (apply(weight_row(5, j), sixth) for j in (0, 1))
    v8, b8 = (apply(weight_row(8, j), eighth) for j in (0, 1))
    s6, s8 = sixth[4], weight_eight_correction(eighth)

    a4 = (t + 2) * (t + 5) * (t + 8) * (4 * t - 1)
    a5 = (t - 1) * (t + 4) * (t + 7) * (t + 10)
    a8 = (
        (t - 2)
        * (t + 13)
        * (t + 16)
        * (3 * t - 5)
        * (t - 1) ** 2
        * (t + 1) ** 2
        * (t + 4) ** 3
        * (t + 7) ** 3
        * (t + 10) ** 3
    )
    first = v4 * b5 - v5 * b4
    second = v5 * (b8 * s6 - b6 * s8) - b5 * (v8 * s6 - v6 * s8)
    for name, numerator, denominator, degree in (
        ("L", 3542940 * substitute_d(first, 1), (t + 1) * a4 * a5 * (3 * t - 2) * Q**3, 6),
        ("P", -578547930240 * substitute_d(second, 2), r * a8 * Q**4, 9),
    ):
        quotient, remainder = divmod(numerator, denominator)
        if remainder or quotient.degrees()[2:] != (degree, 0):
            raise ArithmeticError("Inexact division or wrong degree in (385)")
        if not (all(x.denominator == 1 for x in quotient.coeffs())):
            raise ArithmeticError("Nonintegral polynomial in (385)")
        yield name, quotient


def print_initial_forms(p):
    # Compute all coefficients after t = 2 + 3a and the faces in (386).
    terms = []
    for (d, i, j, _), x in p.compose(2 + 3 * t, r, h, D).terms():
        v = valuation_three(int(x))
        sign = "+" if (int(x) // 3**v) % 3 == 1 else "-"
        terms.append((int(d), int(i), int(j), v, sign))
    faces = []
    minima = []
    for u, w in POINTS:
        low = min(2 * v + u * i + w * j for d, i, j, v, sign in terms)
        active = [
            (d, i, j, sign) for d, i, j, v, sign in terms if 2 * v + u * i + w * j == low
        ]
        if not (all(d == 0 for d, i, j, sign in active)):
            raise ArithmeticError("A minimizing term depends on a in (386)")
        faces.append({(i, j, sign) for d, i, j, sign in active})
        minima.append((low, len(active)))
        print((u, w), low, len(active))
    segments = []
    for start, end in SEGMENTS:
        segments.append(faces[start] & faces[end])
        print(
            (start, end),
            " ".join(
                f"{sign}({i},{j})" for i, j, sign in sorted(faces[start] & faces[end])
            ),
        )

    return minima, segments


class VerificationError(Exception):
    """A computed value differs from the recorded calculation."""


# The fingerprints use coefficient_digest's sorted (t,r,h) coefficient encoding.
FINGERPRINTS = {
    "F": (192, "fa19d929d90026b070bc03f9d6969f99606512b7955f1e0c757d201efcfca067"),
    "H": (123, "31c5fa77f0fe5b5e6fb0ea7fd069032eeaab7a8d2868f2c564f078216d34a8fe"),
    "M": (207, "f032b2277b09394fba83db2774287cc2c6406f7f963b0d88fdc71e0be39cee75"),
}
# Each cell contains one or more affine bounds (constant, coefficient of rho).
VALUATIONS = {
    "F": [[(5, 1)], [(4, 2)], [(4, 1)], [(5, 0), (2, 4)],
          [(2, 3)], [(3, 2)], [(2, 5)]],
    "H": [[(4, 1)], [(3, 2)], [(2, 3)], [(4, 0)],
          [(2, 1)], [(2, 2)], [(2, 3)]],
    "M": [[(5, 1)], [(5, 0)], [(3, 3)], [(4, 0)],
          [(3, 1)], [(3, 2)], [(3, 1)]],
}
# These two cells give lower bounds, not asserted equalities.
LOWER_ONLY = {("F", 3), ("M", 5)}
POINTS = [(1, 0), (2, 0), (1, 1), (2, 1), (2, 2)]
MINIMA = {
    "L": [(8, 3), (10, 5), (12, 13), (13, 2), (14, 2)],
    "P": [(9, 1), (10, 1), (15, 13), (16, 1), (18, 4)],
}
SEGMENTS = [(0, 1), (2, 3), (2, 4)]
SIGNED = {
    "L": [{(2, 4, "+"), (2, 6, "+")},
          {(1, 1, "+"), (1, 3, "-")}, {(1, 1, "+"), (2, 0, "+")}],
    "P": [{(1, 6, "-")}, {(1, 6, "-")}, {(2, 1, "-"), (3, 0, "+")}],
}


def markdown_table(text, header):
    """Extract one identified table and its data rows, without matching the whole file."""
    lines = text.splitlines()
    matches = [i for i, line in enumerate(lines) if line.strip() == header]
    if len(matches) != 1:
        raise VerificationError(f"Expected exactly one table headed {header}")
    i = matches[0] + 1
    if i >= len(lines) or not re.fullmatch(r"\|[ |:-]+\|", lines[i].strip()):
        raise VerificationError(f"Missing separator for {header}")
    rows = []
    for line in lines[i + 1:]:
        if not line.strip().startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
    return rows


def math_cell(cell):
    if not (cell.startswith("$") and cell.endswith("$")):
        raise VerificationError(f"Expected a math cell: {cell}")
    return re.sub(r"\s+", "", cell[1:-1])


def valuation_cell(name, j):
    """Write the same affine bounds we use in check_valuations as a table cell."""
    terms = []
    for constant, slope in VALUATIONS[name][j]:
        term = str(constant)
        if slope:
            term += "+" + ("" if slope == 1 else str(slope)) + r"\rho"
        terms.append(term)
    value = terms[0] if len(terms) == 1 else r"\min(" + ",".join(terms) + ")"
    return (r"\ge" if (name, j) in LOWER_ONLY else "") + value


def check_document(text):
    valuations = markdown_table(text, "| $j$ | $F$ | $H$ | $M$ |")
    if len(valuations) != 7:
        raise VerificationError("The valuation table must have seven rows")
    for j, row in enumerate(valuations):
        cells = [valuation_cell(name, j) for name in ("F", "H", "M")]
        if len(row) != 4 or row[0] != str(j) or [math_cell(x) for x in row[1:]] != cells:
            raise VerificationError(f"Incorrect Markdown valuation row {j}")

    points = markdown_table(
        text, "| Point | $(X,Y)$ | $L_\\ast$ minimum, count | $P_\\ast$ minimum, count |"
    )
    if len(points) != len(POINTS):
        raise VerificationError("The point table must have five rows")
    for i, row in enumerate(points):
        expected = [str(i), f"{POINTS[i]}", f"{MINIMA['L'][i][0]},{MINIMA['L'][i][1]}",
                    f"{MINIMA['P'][i][0]},{MINIMA['P'][i][1]}"]
        expected = [x.replace(" ", "") for x in expected]
        if len(row) != 4 or [row[0], *(math_cell(x) for x in row[1:])] != expected:
            raise VerificationError(f"Incorrect Markdown point row {i}")

    segments = markdown_table(text, "| Segment | $L_\\ast$ | $P_\\ast$ |")
    if len(segments) != len(SEGMENTS):
        raise VerificationError("The segment table must have three rows")
    for i, row in enumerate(segments):
        if len(row) != 3 or row[0] != f"{SEGMENTS[i][0]} to {SEGMENTS[i][1]}":
            raise VerificationError(f"Incorrect Markdown segment label {i}")
        for name, cell in zip(("L", "P"), row[1:], strict=True):
            content = math_cell(cell)
            pieces = re.findall(r"([+-])\((\d+),(\d+)\)", content)
            terms = {(int(a), int(b), sign) for sign, a, b in pieces}
            reconstructed = ",".join(f"{sign}({a},{b})" for sign, a, b in pieces)
            if reconstructed != content or terms != SIGNED[name][i] or len(pieces) != len(terms):
                raise VerificationError(f"Incorrect Markdown segment {i} for {name}")

    if not re.search(r"There are \$192,123,207\$ terms in \$F,H,M\$", text):
        raise VerificationError("Incorrect documented F, H, M term counts")
    if not re.search(r"expands all \$217\$ and \$522\$ terms respectively", text):
        raise VerificationError("Incorrect documented L and P term counts")


def check_valuations(name, rows):
    """Compare all affine candidates on each interval and its interior breakpoints."""
    left, right = Fraction(1, 2), Fraction(5, 6)
    for j, (candidates, expected) in enumerate(zip(rows, VALUATIONS[name], strict=True)):
        lines = [(v, i) for v, i, _ in candidates] + expected
        breaks = {left, right}
        for c, slope in lines:
            for d, other_slope in lines:
                if slope != other_slope:
                    x = Fraction(d - c, slope - other_slope)
                    if left < x < right:
                        breaks.add(x)
        ordered = sorted(breaks)
        samples = ordered.copy()
        samples += [(a + b) / 2 for a, b in zip(ordered, ordered[1:])]
        for rho in samples:
            minimum = min(v + i * rho for v, i, _ in candidates)
            target = min(v + i * rho for v, i in expected)
            if minimum != target:
                raise VerificationError(f"Incorrect {name} row {j} at rho={rho}")
            if left < rho < right and (name, j) not in LOWER_ONLY:
                winners = [certified for v, i, certified in candidates if v + i * rho == minimum]
                if len(winners) != 1 or not winners[0]:
                    raise VerificationError(
                        f"Uncertified or tied minimum in {name} row {j} at rho={rho}"
                    )


def main():
    chapter = Path(__file__).resolve().parent.parent / "routes" / "elliptic" / "weights.md"
    check_document(chapter.read_text(encoding="utf-8"))
    for name, polynomial in zip(("F", "H", "M"), weight_conditions(), strict=True):
        actual = (len(polynomial), coefficient_digest(polynomial))
        if actual != FINGERPRINTS[name]:
            raise VerificationError(f"Incorrect term count or coefficient digest for {name}: {actual}")
        print(name, *actual)
        check_valuations(name, print_coefficient_table(polynomial))
    for expected, (name, polynomial) in zip(("L", "P"), resonance_conditions(), strict=True):
        if name != expected:
            raise VerificationError(f"Expected resonance polynomial {expected}, got {name}")
        expected_count = {"L": 217, "P": 522}[name]
        if len(polynomial) != expected_count:
            raise VerificationError(f"Incorrect term count for {name}: {len(polynomial)}")
        print(name, len(polynomial))
        minima, segments = print_initial_forms(polynomial)
        if minima != MINIMA[name] or segments != SIGNED[name]:
            raise VerificationError(f"Incorrect point minima or signed segments for {name}")


if __name__ == "__main__":
    main()
