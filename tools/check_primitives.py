"""Verify the five least degrees in the chapter on Frobenius.

Run python3 -I tools/check_primitives.py from the survey directory.
Use the standard library and the polynomial operations in check_collision.py.
The calculation searches all monomials in nondecreasing total degree and
returns a witness for the first consistent system over the prime field.
"""

from pathlib import Path
from runpy import run_path

arithmetic = run_path(str(Path(__file__).with_name("check_collision.py")))
Polynomial = arithmetic["Polynomial"]
one = arithmetic["one"]
x, y = arithmetic["coordinates"](2)
jacobian = arithmetic["determinant"]


def reduce_mod(poly, p):
    return Polynomial((exponent, c % p) for exponent, c in poly.items())


def least_mate(first, p, bound):
    """Row reduce J(first, monomial), carrying the same operations on its preimage."""
    pivots = {}
    first = reduce_mod(first, p)
    # Each pivot contains a normalized image and its polynomial preimage.
    for n in range(bound + 1):
        for i in range(n + 1):
            preimage = Polynomial([((i, n - i), 1)])
            image = reduce_mod(jacobian([first, preimage]), p)
            while image:
                lead = max(image, key=lambda e: (sum(e), e))
                if lead not in pivots:
                    c = pow(image[lead], -1, p)
                    row = reduce_mod(c * image, p)
                    witness = reduce_mod(c * preimage, p)
                    if lead == (0, 0):
                        assert row == one(2)
                        assert reduce_mod(jacobian([first, witness]), p) == one(2)
                        assert max(map(sum, witness)) == n
                        return n
                    pivots[lead] = row, witness
                    break
                row, witness = pivots[lead]
                c = -image[lead]
                image = reduce_mod(image + c * row, p)
                preimage = reduce_mod(preimage + c * witness, p)
    raise AssertionError(f"No mate of degree at most {bound} modulo {p}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    z = x * y
    first = x * (z**2 + (-2) * z + (-1) * one(2))
    for prime in (7, 13, 17, 19):
        slope = 2 if pow(2, (prime - 1) // 2, prime) == 1 else 4
        minimum = least_mate(first, prime, 4 * prime)
        assert minimum == slope * prime - 5
        print(f"quadratic, p={prime}, minimum={minimum}")

    first = x * (z + (-1) * one(2)) * (z**2 + (-3) * z + 14 * one(2))
    minimum = least_mate(first, 11, 59)
    assert minimum == 37
    print(f"cubic, p=11, minimum={minimum}")
