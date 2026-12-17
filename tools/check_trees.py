"""Check three pinned data sets from the shuffling chapter.

Run python3 -I tools/check_trees.py INPUT_DIR from the survey directory.
Only JSON data are read from INPUT_DIR. See CONTRIBUTING.md for their origin.
All coordinates here use the zero-based indices in the data.
"""

import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
from runpy import run_path

DATA = {
    18: ("cubic_index_seventeen_shuffle_failure_inputs.json",
         "f305ecd8db14df064ff706c9c74242b8d004024d0ef25747c6f2334a3f98e26b"),
    48: ("cubic_cube_zero_sharp48.json",
         "512d41f8eee87dffb4d1572ecba8493da319fbd9744923e393f9844e38bac16d"),
    58: ("cubic_index_four_syzygy58.json",
         "b8899afd6e1f1f197d783bdb5c3936434da06cec4be3e607ec64b8c5cac1e4e8"),
}


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def read(folder, n):
    name, digest = DATA[n]
    path = folder / name
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == digest, f"Check data version for {name}")
    d = json.loads(data)
    require(d["dimension"] == n, "Wrong dimension")
    terms = {(t["output"], tuple(t["inputs"])): Fraction(t["coefficient"])
             for t in d["H_terms"]}
    require(len(terms) == len(d["H_terms"]), "Repeated term")
    return d, terms


def collision(folder):
    d, terms = read(folder, 18)
    h, points = run_path(str(Path(__file__).with_name("check_cubic.py")))["main"]()
    ours = {(i, tuple(j for j, k in enumerate(e) for _ in range(k))): c
            for i, g in enumerate(h) for e, c in g.items()}
    require(ours == terms, "Cubic perturbation differs from reconstruction")
    require(points == tuple(tuple(map(int, p)) for p in d["collision_points"]),
            "Input pairs disagree")
    images = {tuple(x + g.evaluate(p) for x, g in zip(p, h, strict=True)) for p in points}
    require(images == {tuple(map(int, d["common_image"]))}, "Common output differs")
    print("Matched 45 cubic terms, both input points and their common output")


def add(matrix, i, j, monomial, value):
    row = matrix.setdefault(i, {})
    poly = row.setdefault(j, {})
    poly[monomial] = poly.get(monomial, 0) + value


def jacobian(terms):
    # Sorted tuples of variable indices represent monomials with repetitions.
    matrix = {}
    for (i, inputs), c in terms.items():
        for k, j in enumerate(inputs):
            add(matrix, i, j, inputs[:k] + inputs[k + 1:], c)
    return matrix


def product(a, b):
    values = {}
    for i, row in a.items():
        for k, x in row.items():
            for j, y in b.get(k, {}).items():
                for m, c in x.items():
                    for t, d in y.items():
                        add(values, i, j, tuple(sorted(m + t)), c * d)
    return {i: {j: v for j, poly in row.items()
                if (v := {m: c for m, c in poly.items() if c})}
            for i, row in values.items() if any(any(p.values()) for p in row.values())}


def words(matrix):
    keys = {"A": (0, 0), "B": (0, 1), "C": (1, 1)}

    def value(word):
        v = {0: 1}
        for letter in reversed(word):
            v = {i: z for i, row in matrix.items()
                 if (z := sum(p.get(keys[letter], 0) * v.get(j, 0) for j, p in row.items()))}
        return v

    expected = {"AAC": {6: 27}, "ABB": {6: -108}, "ACA": {7: 27},
                "BAB": {}, "BBA": {8: 108}, "CAA": {6: 81, 7: -27, 8: -108}}
    require({w: value(w) for w in expected} == expected, "Polarization mismatch")
    print("All six matrix words agree")


def triangular(folder, n, size, p, degree, coefficient):
    d, terms = read(folder, n)
    require(len(terms) == size, "Unexpected number of monomials")
    w = [2 * g + 1 for g in d["coordinate_grades"]] if n == 48 else d["weights"]
    require(len(w) == n and w[0] == 1 and w[-1] == degree
            and all(1 < x < degree for x in w[1:-1]), "Unexpected weight range")
    values = [1] + [0] * (n - 1)
    for (i, inputs), c in sorted(terms.items()):
        require(0 < i < n and len(inputs) == 3 and all(0 <= j < i for j in inputs),
                "Expected a triangular cubic")
        require(w[i] == sum(w[j] for j in inputs), "Weights fail to add")
        values[i] += c * math.prod(values[j] for j in inputs)
    require(coefficient and values[-1] == coefficient, "Wrong leading coefficient")
    a = power = jacobian(terms)
    for _ in range(p - 2):
        power = product(power, a)
    require(power and not product(power, a), "Wrong nilpotency index")
    if n == 48:
        words(a)
    else:
        require(power[48][0][(0, 0, 2, 2, 2, 10)] == 36, "Wrong index-four witness")
    print(f"{n} variables, index {p}, inverse degree {degree}, top coefficient {coefficient}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    c = Fraction(8803690708443294969, 95329784685296)
    collision(folder)
    triangular(folder, 48, 1213, 3, 29, c)
    triangular(folder, 58, 1248, 4, 207, -2*c**7)


if __name__ == "__main__":
    main()
