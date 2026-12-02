"""Independently verify the stage-29 digits, CRT counts and rational claims."""

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import prod
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
PRIMES = (7, 11, 13, 17, 19, 23)
ALL = set(range(29))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prefix_residue(digit, level, marker):
    # Read the most significant digit first, then append each lower digit.
    value = digit
    for _ in range(level - 1):
        value = 29 * value + marker
    return value


def check_profiles(cert):
    require(cert["schema"] == "erdos7-002/prime29/v1" and
            (cert["anchor_modulus"], cert["anchor_cell"], cert["target_prime"]) == (135, 23, 29),
            "wrong anchor or target")
    require(tuple(cert["profile_primes"]) == PRIMES, "wrong old prime order")
    divisors = cert["anchor_divisors"]
    require(sorted(divisors) == [n for n in range(1, 136) if 135 % n == 0],
            "anchor divisor inventory")
    raw = cert["palettes"]
    needed = {p for p in product(range(4), repeat=6)
              if sum(p) <= 2 or (sum(p) == 3 and max(p) == 3)}
    require(set(raw) == {"".join(map(str, p)) for p in needed}, "missing exponent profile")
    palettes = {tuple(map(int, key)): digits for key, digits in raw.items()}
    base = (0,) * 6
    require(palettes[base][divisors.index(1)] == 0, "pure class is not zero")
    for row, digits in list(palettes.items()) + [(None, cert["default_digits"])]:
        require(len(digits) == 8 and all(type(k) is int and k in ALL for k in digits)
                and len(set(digits)) == 8, "invalid palette")
        require(row == base or 0 not in digits, "mixed class has a zero digit")
    marker = cert["continuation_digit"]
    require(type(marker) is int and marker in ALL, "invalid continuation digit")

    counts = Counter()
    for runs in product(range(4), repeat=6):
        multiplier = prod(j + 1 for j in runs)
        rows = [digits for d, digits in palettes.items() if all(i <= j for i, j in zip(d, runs))]
        active = set().union(*rows)
        if multiplier >= 4:
            require(active == ALL, "uncovered digit in a saturated profile")
            counts["full"] += 1
            continue
        require(len(rows) == multiplier and len(active) == 8 * multiplier, "collision at low load")
        require(marker not in active, "nested collision with continuation digit")
        # Count ordinary residues through height 3 independently of the geometric sum.
        for height in (1, 2, 3):
            size = 29**height
            occupied = set()
            for level in range(1, height + 1):
                for digit in active:
                    r = prefix_residue(digit, level, marker)
                    occupied.update(range(r, size, 29**level))
            require(len(occupied) == 8 * multiplier * ((size - 1) // 28), "deep cylinder collision")
        counts["low"] += 1
    return {"palette_rows": len(raw), "assigned_row_entries": 8 * len(raw),
            "low_profiles": counts["low"], "full_profiles": counts["full"]}


def crt_projection(old, old_modulus, new, new_modulus):
    return old + old_modulus * ((new - old) * pow(old_modulus, -1, new_modulus) % new_modulus)


def direct_aligned_slice(cert):
    # Fix the other four prime digits away from their roots in the full block.
    # The surviving modulus inventory on this slice uses only 7 and 11.
    old_period = 135 * 7 * 11
    roots = (4, 2)
    histograms = {}
    for height in (1, 2):
        classes = {}
        for j, k in product(range(2), repeat=2):
            row = cert["palettes"][f"{j}{k}0000"]
            for g, digit in zip(cert["anchor_divisors"], row):
                n = g * 7**j * 11**k
                old = next(r for r in range(23 % g, n, g)
                           if (not j or r % 7 == roots[0]) and (not k or r % 11 == roots[1]))
                for a in range(1, height + 1):
                    q = 29**a
                    new = prefix_residue(digit, a, cert["continuation_digit"])
                    modulus = n * q
                    require(modulus not in classes, "repeated numerical modulus")
                    classes[modulus] = crt_projection(old, n, new, q)
        size = 29**height
        hits = Counter()
        for n in range(23, old_period * size, 135):
            if any(n % m == r for m, r in classes.items()):
                hits[n % old_period] += 1
        for old in range(23, old_period, 135):
            multiplier = 2 ** (int(old % 7 == roots[0]) + int(old % 11 == roots[1]))
            require(hits[old] == min(size, 8 * multiplier * ((size - 1) // 28)),
                    "direct CRT count")
        histograms[str(height)] = {"classes": len(classes), "old_histories": 77,
                                   "lifts_tested": 77 * size,
                                   "blocked_counts": dict(sorted(Counter(hits.values()).items()))}
    return histograms


def multiplier_law(first, heights):
    # Enumerate disjoint depth atoms. Bin products >=4 together after multiplication.
    dist = {1: F(1)}
    for p, a, height in zip(PRIMES, first, heights):
        tails = [F(1)] + [a / p**(k - 1) if k <= height else F(0) for k in (1, 2, 3)] + [F(0)]
        atoms = [t - u for t, u in zip(tails, tails[1:])]
        next_dist = Counter()
        for m, w in dist.items():
            for j, prob in enumerate(atoms):
                next_dist[min(4, m * (1 + j))] += w * prob
        dist = next_dist
    require(sum(dist.values()) == 1, "non-normalized history law")
    return dist


def correlated_histories():
    # A nonproduct old law on two unit histories. All 64 root choices are legal.
    cube = list(product((1, 2), repeat=6))
    old = {(1,) * 6: F(1, 3), (2,) * 6: F(2, 3)}
    observed = []
    for z in cube:
        full = [x for x in cube if sum(u == v for u, v in zip(z, x)) >= 2]
        require(len(full) == 57, "unit box minimax")
        observed.append(sum((old.get(x, F(0)) for x in full), F(0)))
    average = sum(observed) / len(cube)
    with_marginals_only = multiplier_law([F(1, 3)] * 6, [1] * 6)[4]
    require(average == F(57, 64) and max(observed) == 1, "root averaging")
    require(observed[0] == F(1, 3) and with_marginals_only == F(473, 729),
            "mixed conditioning control")
    return {"root_vectors": len(cube), "average_saturated": str(average),
            "largest_saturated": str(max(observed)), "all_ones_root": str(observed[0]),
            "independent_product_of_same_marginals": str(with_marginals_only)}


def check_capped_realizations(caps):
    checked = 0
    for p, cap in zip(PRIMES, caps):
        for height in (1, 2, 3):
            period = p**height
            # Generate the forbidden pure residues in integer coordinates.
            forbidden = set(range(0, period, p))
            for j in range(2, height + 1):
                r = 2 + sum((p - 1) * p**i for i in range(1, j - 1))
                forbidden.update(range(r, period, p**j))
            require(len(forbidden) == sum(period // p**j for j in range(1, height + 1)),
                    "overlapping old pure powers")
            root = set(range(1, period, p))
            remainder = period - len(forbidden) - len(root)
            density = (period - cap * len(root)) / remainder
            require(forbidden.isdisjoint(root) and 0 <= density <= cap, "old capped law")
            require(density * remainder + cap * len(root) == period, "old kernel normalization")
            for j in range(1, height + 1):
                count = sum(x % p**j == 1 for x in root)
                require(cap * count / period == cap / p**j, "old kernel prefix mass")
            checked += 1
    return checked


def dependent_capped_histories(caps, auxiliary_high):
    # Height one. Once a previous digit matches, use the uniform unit kernel.
    # At the last transition retain only paths with at least two matches.
    live = F(0)
    for history in product((0, 1), repeat=6):
        weight = F(1)
        matches = 0
        for hit, p, cap in zip(history, PRIMES, caps):
            root_prob = F(1, p - 1) if matches else cap / p
            other_unit_prob = (1 - root_prob) / (p - 2)
            require(0 <= root_prob <= cap / p and 0 <= other_unit_prob <= cap / p,
                    "conditional atom exceeds cap")
            weight *= root_prob if hit else (1 - root_prob)
            matches += hit
        if matches >= 2:
            live += weight
    require(0 < live < auxiliary_high < 1, "absolute capped comparison")
    return {"absolute_saturated_and_live_mass": str(live),
            "independent_upper": str(auxiliary_high),
            "saturated_probability_after_renormalization": str(live / live)}


def actual_mixed77():
    # Exhaust the last four unit coordinates. For each surviving first pair,
    # accumulate its exact counts from that histogram.
    last = Counter(sum(d == 2 for d in x) for x in product(
        *(range(1, p) for p in PRIMES[2:])))
    rows = {}
    for a, b in product((1, 2), repeat=2):
        bins = [0, 0, 0]
        for u, v in product(range(1, 7), range(1, 11)):
            if (u, v) == (1, 1):
                continue
            for hits, count in last.items():
                bins[min(2, hits + (a == u) + (b == v))] += count
        key = str((a == 1) + (b == 1))
        require(key not in rows or rows[key] == bins, "mixed 77 label symmetry")
        rows[key] = bins
    require(rows == {"0": [2591820, 1508958, 385110], "1": [2650725, 1465605, 369558],
                     "2": [2650725, 1524510, 310653]}, "mixed 77 live counts")
    total = sum(rows["0"])
    saturated = max(F(r[2], total) for r in rows.values())
    at_one = min(F(21 * r[0] + 13 * r[1], 29 * total) for r in rows.values())
    limit = min(F(5 * r[0] + 3 * r[1], 7 * total) for r in rows.values())
    return {"live_old_histories": total, "counts_by_matching_77_roots": dict(sorted(rows.items())),
            "maximum_saturated": str(saturated), "minimum_live_uncovered_height_one": str(at_one),
            "height_one_uncovered_relative_to_cell": str(at_one * F(total, prod(PRIMES))),
            "infimum_live_uncovered_all_heights": str(limit)}


def check_numbers(cert, source):
    caps = tuple(map(F, ("3/2", "5/3", "3/2", "2", "9/5", "11/5")))
    laws = {"haar": [F(1, p) for p in PRIMES], "units": [F(1, p - 1) for p in PRIMES],
            "auxiliary": [c / p for c, p in zip(caps, PRIMES)]}
    claims = {f"{name}_h{height}": multiplier_law(first, [height] * 6)[4]
              for name, first in laws.items() for height in (1, 3)}
    haar = multiplier_law(laws["haar"], [3] * 6)
    claims["aligned_haar_uncovered_infimum"] = sum(haar[m] * (1 - F(8 * m, 28)) for m in (1, 2, 3))
    # Separate empty/nonempty supports, summing all positive depth tails as 1/(p-1).
    other_factors = sum(prod(F(1, p - 1) for bit, p in zip(bits, PRIMES) if bit)
                        for bits in product((False, True), repeat=6))
    anchor_factors = sum(t * u for t in (F(4), F(1, 2)) for u in (F(2), F(1, 4)))
    claims["full_inventory_haar_upper"] = (anchor_factors * other_factors - 8) / 20
    require(source["cell"] == 23 and source["eta"] == 14 and source["projection"] == [1, 4, 7, 14]
            and source["node"] == [2, 4, 1, 8, 1, 2, 1, 0, 13], "source terminal state")
    weight = F(source["weight"])
    require(weight == F(8, 15) and F(source["reserve"]) == F(135, 4), "source units")
    claims["weighted_auxiliary_h3"] = weight * claims["auxiliary_h3"]
    require({k: str(v) for k, v in claims.items()} == cert["claims"], "wrong quantitative claim")
    require(set(source["stage_charges"]) == set(map(str, PRIMES)), "source stages")
    remaining = F(135, 4) - sum(map(F, source["stage_charges"].values()))
    require(remaining == F(source["remaining"]), "source margin")
    law = multiplier_law(laws["auxiliary"], [3] * 6)
    mean = prod(1 + c / (p - 1) for c, p in zip(caps, PRIMES))
    require(mean == F(22869, 10240) and law[1] == F(688, 1615), "source multiplier law")
    hinge = {}
    for t in (1, 8, 16, 24):
        correction = sum(w * (t - 8 * m) for m, w in law.items() if 8 * m < t)
        hinge[t] = weight * (8 * mean - t + correction) / (28 - t)
    require({str(t): str(v) for t, v in hinge.items()} == source["hinge_at_breakpoints"] and
            hinge[16] == min(hinge.values()) == F(2180671, 9302400), "original hinge replay")
    deficit = claims["weighted_auxiliary_h3"] - remaining
    require(deficit > F(85, 1000) and weight * claims["auxiliary_h1"] > remaining,
            "the claimed deficit does not follow")
    return {"claims": {k: str(v) for k, v in sorted(claims.items())},
            "finite_pure_avoiding_capped_laws": check_capped_realizations(caps),
            "dependent_capped_histories": dependent_capped_histories(caps, claims["auxiliary_h1"]),
            "source_remaining_135_units": str(remaining),
            "original_hinge_minimum": str(hinge[16]),
            "one_cell_deficit_135_units": str(deficit), "deficit_divided_by_135": str(deficit / 135)}


def full_inventory_example():
    # All 60 moduli ending in 29 or 29^2 at old period 3^4*5^2*7.
    # Vary earlier projections with both the anchor exponent and the new depth.
    old_period, size = 81 * 25 * 7, 29**2
    period = old_period * size
    old_cell = range(23, old_period, 135)
    old_survivors = {x for x in old_cell if x % 7 and x % 81 != 50 and x % (81 * 7) != 23}
    occupied = set()
    cost_outside_base = F(0)
    for j, k, d, a in product(range(5), range(3), range(2), (1, 2)):
        n = 3**j * 5**k * 7**d
        old = (23 + 135 * (j + 2 * k + 3 * d + 7 * a)) % n
        q = 29**a
        new = (17 * j + 5 * k + 11 * d + 3 * a) % q
        r = crt_projection(old, n, new, q)
        occupied.update(t for t in range(r, period, n * q) if t % 135 == 23)
        if d or j > 3 or k > 1:
            cost_outside_base += F(sum(x % n == old for x in old_cell), len(old_cell) * q)
    t = F(30, size)
    expected = t * ((4 + F(1, 3)) * (2 + F(1, 5)) * (1 + F(1, 7)) - 8)
    require(cost_outside_base == expected, "finite inventory first moment")
    hits = Counter(n % old_period for n in occupied)
    full = sum(hits[x] == size for x in old_cell)
    good = sum(size - hits[x] for x in old_survivors)
    lower = (1 - 8 * t) * F(len(old_survivors), len(old_cell)) - expected
    require(F(full, len(old_cell)) <= expected / (1 - 8 * t), "full-inventory fiber bound")
    require(F(good, size * len(old_cell)) >= lower > 0, "full-inventory density bound")
    return {"old_period": old_period, "terminal_height": 2, "old_cell_size": len(old_cell),
            "old_survivors": len(old_survivors), "fully_blocked": full,
            "good_lifts_from_survivors": good, "total_cell_lifts": size * len(old_cell),
            "expected_nonbase_cost": str(expected), "density_lower": str(lower)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", type=Path, default=HERE / "certificate.json")
    parser.add_argument("--source", type=Path, default=HERE / "source_replay.json")
    args = parser.parse_args()
    cert = json.loads(args.certificate.read_text())
    report = {"profiles": check_profiles(cert),
              "arithmetic": check_numbers(cert, json.loads(args.source.read_text())),
              "direct_integer_slice": direct_aligned_slice(cert),
              "correlated_histories": correlated_histories(),
              "actual_mixed77": actual_mixed77(),
              "arbitrary_projections": full_inventory_example()}
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError) as exc:
        sys.exit(f"REJECT: {exc}")
