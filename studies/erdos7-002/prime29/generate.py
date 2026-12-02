"""Construct the global terminal digit assignment for the cell 23 modulo 135."""

import json
from fractions import Fraction as Q
from itertools import combinations
from math import prod


PRIMES = (7, 11, 13, 17, 19, 23)
ANCHORS = (1, 3, 9, 27, 5, 15, 45, 135)
BASE = list(range(8))
DIGITS = set(range(29))
MARKER = 28


def profile(*indices):
    return "".join(str(indices.count(i)) for i in range(len(PRIMES)))


def cover_missing(used):
    missing = sorted(DIGITS - used)
    if len(missing) > 8:
        raise ValueError("Eight anchor labels cannot fill these digits")
    padding = sorted(used - {0})
    return missing + padding[: 8 - len(missing)]


def make_palettes():
    difference_set = (0, 1, 2, 3, 6, 8, 12, 15)
    singles = [sorted(8 + (d + i) % 20 for d in difference_set) for i in range(6)]
    out = {profile(): BASE}
    for i, single in enumerate(singles):
        used = set(BASE + single)
        double = sorted(DIGITS - used - {MARKER})[:8]
        out[profile(i)] = single
        out[profile(i, i)] = double
        out[profile(i, i, i)] = cover_missing(used.union(double))
    for i, j in combinations(range(6), 2):
        out[profile(i, j)] = cover_missing(set(BASE + singles[i] + singles[j]))
    return out


def small_multipliers(first_digit_masses, heights):
    zeros = [1 - a for a in first_digit_masses]
    second = [a / p if h >= 2 else 0
              for a, p, h in zip(first_digit_masses, PRIMES, heights)]
    third = [a / p**2 if h >= 3 else 0
             for a, p, h in zip(first_digit_masses, PRIMES, heights)]
    none = prod(zeros)
    def single(tail, next_tail):
        return none * sum((a - b) / z for a, b, z in zip(tail, next_tail, zeros))
    return none, single(first_digit_masses, second), single(second, third)


def main():
    caps = (Q(3, 2), Q(5, 3), Q(3, 2), Q(2), Q(9, 5), Q(11, 5))
    laws = {
        "haar": [Q(1, p) for p in PRIMES],
        "units": [Q(1, p - 1) for p in PRIMES],
        "auxiliary": [c / p for p, c in zip(PRIMES, caps)],
    }
    probabilities = {}
    for label, masses in laws.items():
        for height in (1, 3):
            small = small_multipliers(masses, [height] * 6)
            probabilities[f"{label}_h{height}"] = str(1 - sum(small))
    small = small_multipliers(laws["haar"], [3] * 6)
    probabilities["aligned_haar_uncovered_infimum"] = str(sum(
        r * (1 - Q(2 * m, 7)) for m, r in enumerate(small, 1)))
    probabilities["weighted_auxiliary_h3"] = str(Q(8, 15) * Q(probabilities["auxiliary_h3"]))
    inventory = Q(9, 2) * Q(9, 4) * prod(Q(p, p - 1) for p in PRIMES)
    probabilities["full_inventory_haar_upper"] = str((inventory - 8) / 20)

    header = {
        "schema": "erdos7-002/prime29/v1",
        "anchor_modulus": 135, "anchor_cell": 23, "target_prime": 29,
        "profile_primes": PRIMES, "anchor_divisors": ANCHORS,
        "continuation_digit": MARKER, "default_digits": list(range(1, 9)),
        "claims": probabilities,
    }
    # Each row is a map from the eight named anchor divisors to their digits.
    print("{")
    for k, v in header.items():
        print(f'  {json.dumps(k)}: {json.dumps(v)},')
    print('  "palettes": {')
    rows = [f'    "{k}": {json.dumps(digits)}' for k, digits in sorted(make_palettes().items())]
    print(",\n".join(rows))
    print("  }\n}")


if __name__ == "__main__":
    main()
