"""Check the rational maps on the two irreducible curve complements.

Run python3 -I tools/check_complement.py from the survey directory.
All comparisons are polynomial identities over the integers after clearing
denominators. Étaleness, normalization and fiber counts are argued in the text.
"""

from pathlib import Path
from runpy import run_path

arithmetic = run_path(str(Path(__file__).with_name("check_collision.py")))
Polynomial = arithmetic["Polynomial"]
x, y = arithmetic["coordinates"](2)
one = arithmetic["one"](2)


def verify(a, b):
    """q = x^a y - 1, h = q^2 + x^b. Return the degree in the pullback of h."""
    n = 2 * b + 1
    q = x**a * y + (-1) * one
    h = q**2 + x**b
    X = x * h**2
    numerator = q * h**b + one
    if any(i < a for i, j in numerator):
        raise ArithmeticError("Y still has a pole at x = 0")
    A = Polynomial(((i - a, j), c) for (i, j), c in numerator.items())
    B = h ** (2 * a)
    # Y = A/B. First compare the functions, then differentiate the quotient
    # directly in the original x,y coordinates, including at x = 0.
    Q = q * h**b
    if X**a * A != (Q + one) * B or Q**2 + X**b != h**n:
        raise ArithmeticError("The asserted pullback of q or h is wrong")
    restriction = n * y + (-b if a == b else 0) * one
    if Polynomial((e, c) for e, c in A.items() if not e[0]) != restriction:
        raise ArithmeticError("Wrong Y on the exceptional line")
    if Polynomial((e, c) for e, c in B.items() if not e[0]) != one:
        raise ArithmeticError("The denominator should be one there")
    dY = [B * A.derivative(i) + (-1) * A * B.derivative(i) for i in range(2)]
    jac = X.derivative(0) * dY[1] + (-1) * X.derivative(1) * dY[0]
    if jac != n * h * B**2:
        raise ArithmeticError("The cleared determinant should be n*h*B^2")
    # The point (-1, 0) belongs to the deleted curve for both choices.
    if h.evaluate((-1, 0)) or not A.evaluate((-1, 0)):
        raise ArithmeticError("Expected a pole of Y on the deleted curve")
    return n


if __name__ == "__main__":
    for a, b in [(1, 1), (2, 3)]:
        n = verify(a, b)
        print(f"a={a}, b={b}: h(X,Y)=h^{n}, J(X,Y)={n}h, Y(0,y)={n}y" + ("-1" if a == b else ""))
