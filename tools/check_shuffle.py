"""Verify the cubic, length-three shuffle computation in routes/inversion/shuffling.md.

Run python3 -I tools/check_shuffle.py FILE.json.gz with the pinned certificate.
Only the rational normal forms through grade 18 and choices of substitutions
in grades 19 through 28 are used. All other data are recomputed.
"""

import argparse
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, groupby, product
from math import isqrt, prod
from pathlib import Path

DIGEST = "ce4c712192ea60690315552a9df4df55f0a82ae466b063c260fd552135686be0"
PRIME = 1_000_000_009


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def partitions(total, length, lower=0):
    """Nondecreasing tuples of grades in lexicographic order."""
    if length == 1:
        if total >= lower:
            yield (total,)
        return
    for a in range(lower, total // length + 1):
        for tail in partitions(total - a, length - 1, a):
            yield (a,) + tail


def multisets(total, length, bases):
    # For each grade tuple, take the identifiers in lexicographic order.
    for degrees in partitions(total, length):
        groups = [combinations_with_replacement(bases[g], len(list(run)))
                  for g, run in groupby(degrees)]
        for parts in product(*groups):
            yield sum(parts, ())


def add_rank(echelon, row):
    """Insert a sparse vector over the proof field."""
    v = {i: x % PRIME for i, x in row.items() if x % PRIME}
    while v:
        i = max(v)
        if i not in echelon:
            scale = pow(v[i], -1, PRIME)
            echelon[i] = {j: x * scale % PRIME for j, x in v.items()}
            return
        c = v[i]
        for j, a in echelon[i].items():
            b = (v.get(j, 0) - c * a) % PRIME
            if b:
                v[j] = b
            else:
                v.pop(j, None)


def residue(x):
    return x.numerator * pow(x.denominator, -1, PRIME) % PRIME


def expansion(v, table):
    """Apply a linear map stored by images of basis vectors."""
    result = defaultdict(int)
    for i, a in v.items():
        for j, b in table[i].items():
            result[j] += a * b
    return {j: b for j, b in result.items() if b}


@lru_cache(4096)
def choices(sides):
    # Select two labelled positions for the top vertex. Omitting order
    # within each pair divides the full polarization by the unit 2**3.
    pairs = Counter()
    for i, j in combinations(range(len(sides)), 2):
        rest = sides[:i] + sides[i+1:j] + sides[j+1:]
        pairs[((sides[i], sides[j]), rest)] += 1
    return tuple(pairs.items())


def polarizer(multiplication, degree, k, columns, modular):
    """Sum a three-step comb, reducing all products strictly below its root."""
    def form(sides, bottom, at_root):
        result = defaultdict(int)
        for ((pair, rest), multiplicity) in choices(sides):
            for z, a in branch(rest, bottom):
                triple = tuple(sorted((*pair, z)))
                if at_root:
                    result[columns[triple]] += multiplicity * a
                else:
                    # A lower zero quotient has an empty multiplication table.
                    h = 1 + sum(degree[i] for i in triple)
                    require(h < k, "Expected a strictly lower product")
                    if modular and h >= 19:
                        continue
                    for j, c in multiplication[triple].items():
                        result[j] += multiplicity * a * c
        if modular:
            return {j: x % PRIME for j, x in result.items() if x % PRIME}
        return {j: x for j, x in result.items() if x}

    @lru_cache(8192)
    def branch(sides, bottom):
        if not sides:
            return ((bottom, 1),)
        return tuple(form(sides, bottom, False).items())

    return lambda sides, bottom: form(sides, bottom, True)


def check_initial(k, record, columns, bases, multiplication, degree, inverse):
    """Check rational relations, their rank at PRIME and the inverse term."""
    ids = set(columns.values())
    rows = {int(i): {int(j): Fraction(c) for j, c in row.items()}
            for i, row in record["pivot_rows"].items()}
    require(set(rows) <= ids, "Pivot outside this grade")
    free = sorted(ids - rows.keys())
    free_set = set(free)
    table = {i: {i: 1} for i in free}
    for i, row in rows.items():
        require(row.pop(i) == 1 and row.keys() <= free_set,
                "Invalid normal form")
        require(all(c.denominator % PRIME for c in row.values()), "Bad denominator")
        table[i] = {j: -c for j, c in row.items()}

    relation = polarizer(multiplication, degree, k, columns, False)
    echelon = {}
    count = 0
    for g in range(k - 2):
        for sides in multisets(k - 3 - g, 6, bases):
            for bottom in bases[g]:
                v = relation(sides, bottom)
                require(not expansion(v, table), f"Unreduced relation in grade {k}")
                if len(echelon) < len(rows):
                    add_rank(echelon, {i: residue(x) for i, x in v.items() if i in rows})
                count += 1
    require(len(echelon) == len(rows), f"Unproved pivots in grade {k}")

    # Each unordered triple contributes once per distinct ordering.
    target = {}
    for triple, i in columns.items():
        mult = {1: 1, 2: 3, 3: 6}[len(set(triple))]
        target[i] = mult * prod(inverse.get(j, 0) for j in triple)
        multiplication[triple] = table[i]
    term = expansion(target, table)
    require(bool(term) == (k < 15), f"Unexpected inverse term in grade {k}")
    inverse.update(term)
    print(f"{k:2}   {len(ids):6}   {count:6}   {len(rows):6}   {len(free):5}   {len(term):5}",
          flush=True)
    return free


def check_zero(k, record, columns, multiplication, degree):
    require(record["prime"] == PRIME and len(record["relations"]) == len(columns),
            "Wrong proof field or size")
    relation = polarizer(multiplication, degree, k, columns, True)
    echelon = {}
    for sides, bottom in record["relations"]:
        inputs = (*sides, bottom)
        require(len(sides) == 6 and all(i in degree for i in inputs)
                and sum(degree[i] for i in inputs) == k - 3, "Invalid substitution")
        add_rank(echelon, relation(tuple(sorted(sides)), bottom))
    n = len(columns)
    require(len(echelon) == n, f"Incomplete rank in grade {k}")
    print(f"{k:2}   {n:6}   {n:6}   {n:6}       0       0", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    data = parser.parse_args().file.read_bytes()
    require(hashlib.sha256(data).hexdigest() == DIGEST, "Wrong data version")
    require(all(PRIME % i for i in range(2, isqrt(PRIME) + 1)), "Composite modulus")
    cert = json.loads(gzip.decompress(data))
    require((cert["schema_version"], cert["arity"], cert["path_length"]) == (1, 3, 3),
            "Unexpected data format")
    first, tail = cert["exact_grades"], cert["modular_zero_grades"]
    require(len(first) == 18 and len(tail) == 10, "Missing grades")

    bases, degree, multiplication, inverse = [[0]], {0: 0}, {}, {0: 1}
    start = 1
    print(" k   columns    roots     rank    dim    supp")
    for k, record in enumerate(first + tail, 1):
        require(k == record["grade"], "Grades out of order")
        triples = multisets(k - 1, 3, bases)
        columns = {t: i for i, t in enumerate(triples, start)}
        if k <= 18:
            require(list(columns.values()) == record["ids"], "Incorrect column count")
            free = check_initial(k, record, columns, bases, multiplication, degree, inverse)
            bases.append(free)
            degree.update(dict.fromkeys(free, k))
        else:
            if k == 19:
                multiplication = {t: {j: residue(x) for j, x in row.items()}
                                  for t, row in multiplication.items()}
            check_zero(k, record, columns, multiplication, degree)
            bases.append([])
        start += len(columns)
    print("Verified the inverse gap at internal grades 15 through 28")


if __name__ == "__main__":
    main()
