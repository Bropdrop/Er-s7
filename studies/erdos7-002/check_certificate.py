"""Independently check the certificate with integer point counts and edge subsets."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import lcm, prod
from pathlib import Path
import sys


MODULI = (15, 21, 33, 39)
PERIOD = lcm(*MODULI)
PRIMES = (3, 5, 7, 11, 13)


def require(test, message):
    if not test:
        raise ValueError(message)


def subsets(items):
    for length in range(len(items) + 1):
        yield from combinations(items, length)


def valid_on_every_active_set(edges):
    # A cycle fails on its vertex set. A forest passes on every vertex set.
    for active in subsets(MODULI):
        inside = sum(u in active and v in active for u, v in edges)
        if inside > max(0, len(active) - 1):
            return False
    return True


def endpoint_excess(labels, one_tickets):
    """Count synthetic endpoint atoms. Each integer represents one CRT tuple."""
    excess = 0
    for x in range(PERIOD):
        # Of three equal-mass tickets, one or two stand for ternary label 1.
        active_label = "1" if x % 3 < one_tickets else "2"
        hits = sum(c == active_label and x % (d // 3) == 1
                   for d, c in zip(MODULI, labels))
        excess += max(0, hits - 1)
    return Fraction(excess, PERIOD)


def check_assignments(cert):
    require(cert["moduli"] == list(MODULI), "wrong modulus order")
    require(cert["residue_one_masses"] == ["1/3", "2/3"], "wrong endpoints")
    rows = cert["rows"]
    wanted = {"".join(labels) for labels in product("12", repeat=4)}
    require(len(rows) == len(wanted) and {row["labels"] for row in rows} == wanted,
            "missing or repeated label assignment")

    all_edges = tuple(combinations(MODULI, 2))
    forests = {}
    for edges in subsets(all_edges):
        if valid_on_every_active_set(edges):
            forests[frozenset(edges)] = sum(Fraction(1, lcm(u, v)) for u, v in edges)

    forest_optima = []
    endpoint_values = []
    for row in rows:
        labels = row["labels"]
        at_modulus = dict(zip(MODULI, labels))
        allowed = {(u, v) for u, v in all_edges if at_modulus[u] == at_modulus[v]}
        edges = frozenset(tuple(edge) for edge in row["forest_edges"])
        require(len(edges) == len(row["forest_edges"]), f"{labels} repeated edge")
        require(edges <= allowed, f"{labels} incompatible edge")
        require(edges in forests, f"{labels} cycle fails pointwise inequality")
        best = max(w for f, w in forests.items() if f <= allowed)
        require(forests[edges] == best, f"{labels} suboptimal forest")
        require(row["forest_credit"] == str(best), f"{labels} wrong forest weight")
        forest_optima.append(best)

        values = [endpoint_excess(labels, tickets) for tickets in (1, 2)]
        require(row["partition_excess"] == list(map(str, values)),
                f"{labels} incorrect endpoint count")
        endpoint_values.extend(values)

    forest, partition = min(forest_optima), min(endpoint_values)
    require(cert["forest_minimum"] == str(forest), "incorrect forest minimum")
    require(cert["partition_minimum"] == str(partition), "incorrect partition minimum")
    require(Fraction(1, 231) < forest < partition, "strict improvement failed")
    return forest, partition, {
        "label_assignments": len(rows),
        "edge_subsets_examined": 2 ** len(all_edges),
        "forests_valid_on_all_active_sets": len(forests),
        "endpoint_counts": len(endpoint_values),
        "equally_weighted_atoms_per_endpoint": PERIOD,
    }


def survivor_counts(p, height):
    """Delete the specified pure classes on the actual coordinate, then count residues."""
    higher = [(p ** a, 1 + p ** (a - 1)) for a in range(2, height + 1)]
    return Counter(x % p for x in range(p ** height)
                   if x % p and all(x % modulus != residue for modulus, residue in higher))


def finite_excess(classes, height):
    counts = {p: survivor_counts(p, height) for p in PRIMES}
    total = prod(sum(counts[p].values()) for p in PRIMES)
    excess = 0
    # Count actual survivor tuples by their label at 3 and private yes/no tests.
    for label, ternary_count in counts[3].items():
        for hit_pattern in product((False, True), repeat=4):
            tuples = ternary_count
            hits = 0
            for (modulus, residue), hit in zip(classes, hit_pattern):
                q = modulus // 3
                matching = counts[q][residue % q]
                tuples *= matching if hit else sum(counts[q].values()) - matching
                hits += hit and residue % 3 == label
            excess += tuples * max(0, hits - 1)
    return Fraction(excess, total)


def check_witness(witness, infimum):
    classes = witness["mixed_classes"]
    require(classes == [[15, 11], [21, 1], [33, 1], [39, 1]], "wrong witness classes")
    examples = witness["finite_examples"]
    heights = [row["height"] for row in examples]
    require(heights == [1, 2, 3, 4], "wrong witness heights")
    for row in examples:
        h = row["height"]
        excess = finite_excess(classes, h)
        require(row["excess"] == str(excess) and excess > infimum,
                f"incorrect finite witness at height {h}")

    # Check the first realization directly in Z/15015Z using its original congruences.
    survivors = [x for x in range(PERIOD) if all(x % p for p in PRIMES)]
    hits = [sum(x % d == a for d, a in classes) for x in survivors]
    direct = Fraction(sum(hits) - sum(n > 0 for n in hits), len(survivors))
    require(examples[0]["excess"] == str(direct), "direct period count disagrees")
    return {"finite_witness_heights": heights, "direct_period": PERIOD,
            "direct_survivors": len(survivors), "direct_witness_excess": str(direct)}


def check_density(density, forest, partition):
    require(density["prime_support"] == list(PRIMES), "wrong total prime support")
    mixed = [s for s in subsets(PRIMES) if len(s) >= 2]
    capacity = sum(Fraction(1, prod(p - 2 for p in s)) for s in mixed)
    survival = Fraction(prod(p - 2 for p in PRIMES), prod(p - 1 for p in PRIMES))
    require(density["mixed_sum_upper"] == str(capacity), "wrong sum of mixed caps")
    require(density["pure_survival_lower"] == str(survival), "wrong survival floor")
    credits = {"uncorrected": 0, "isolated": Fraction(1, 231),
               "forest": forest, "partition": partition}
    gaps = {name: 1 - capacity + credit for name, credit in credits.items()}
    require(density["conditional_gaps"] == {name: str(g) for name, g in gaps.items()},
            "wrong conditional gap")
    lower = max(Fraction(0), gaps["partition"]) * survival
    require(density["unconditional_lower"] == str(lower), "wrong density bound")
    return {"mixed_supports_summed": len(mixed), "mixed_sum_upper": str(capacity),
            "pure_survival_lower": str(survival), "conditional_gap": str(gaps["partition"]),
            "unconditional_lower": str(lower)}


def check(cert):
    require(cert["schema"] == "erdos7-002/four-classes-v1", "unknown certificate schema")
    forest, partition, counts = check_assignments(cert)
    return {
        "status": "PASS",
        "forest_minimum": str(forest),
        "partition_minimum": str(partition),
        "gain_over_isolated": str(partition - Fraction(1, 231)),
        "assignments": counts,
        "witness": check_witness(cert["sharpness_witness"], partition),
        "density": check_density(cert["density"], forest, partition),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, nargs="?",
                        default=Path(__file__).with_name("certificate.json"))
    args = parser.parse_args()
    try:
        report = check(json.loads(args.certificate.read_bytes()))
    except (KeyError, TypeError, ValueError, OSError) as error:
        sys.exit(f"INVALID {error}")
    print(json.dumps(report, indent=2))
