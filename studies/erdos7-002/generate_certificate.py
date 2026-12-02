"""Generate the four-class certificate using star forests and fiber products."""

from fractions import Fraction
from itertools import product
import json
from math import prod


PRIVATE_PRIMES = (5, 7, 11, 13)
PRIMES = (3, *PRIVATE_PRIMES)
ENDPOINTS = (Fraction(1, 3), Fraction(2, 3))


def fiber_excess(probabilities):
    """Expected number of hits less the probability of a hit in one fiber."""
    return sum(probabilities) - 1 + prod(1 - t for t in probabilities)


def assignment_row(labels):
    blocks = [[q for q, label in zip(PRIVATE_PRIMES, labels) if label == a]
              for a in (1, 2)]
    edges = []
    forest_credit = Fraction(0)
    excess = []
    for block in blocks:
        # The lightest prime is the center of a maximum-weight star.
        for q in block[1:]:
            center = block[0]
            edges.append([3 * center, 3 * q])
            forest_credit += Fraction(1, 3 * center * q)
        excess.append(fiber_excess([Fraction(1, q) for q in block]))
    return {
        "labels": "".join(map(str, labels)),
        "forest_edges": edges,
        "forest_credit": str(forest_credit),
        "partition_excess": [str(s * excess[0] + (1 - s) * excess[1])
                             for s in ENDPOINTS],
    }


def depleted_mass(p, height):
    """Conditional mass when all higher pure deletions lie disjointly in 1 mod p."""
    numerator = (p - 2) * p ** (height - 1) + 1
    denominator = (p - 2) * p ** height + 1
    return Fraction(numerator, denominator)


def sharpness_witness():
    # The triple uses label 1. The solitary class on label 2 has zero excess.
    finite = []
    for h in range(1, 5):
        private = [depleted_mass(q, h) for q in (7, 11, 13)]
        excess = depleted_mass(3, h) * fiber_excess(private)
        finite.append({"height": h, "excess": str(excess)})
    return {
        "mixed_classes": [[15, 11], [21, 1], [33, 1], [39, 1]],
        "finite_examples": finite,
    }


def density_comparison(forest, partition):
    activities = [Fraction(1, p - 2) for p in PRIMES]
    capacity = prod(1 + r for r in activities) - 1 - sum(activities)
    survival = prod(Fraction(p - 2, p - 1) for p in PRIMES)
    credits = {"uncorrected": 0, "isolated": Fraction(1, 231),
               "forest": forest, "partition": partition}
    return {
        "prime_support": list(PRIMES),
        "mixed_sum_upper": str(capacity),
        "pure_survival_lower": str(survival),
        "conditional_gaps": {name: str(1 - capacity + value)
                             for name, value in credits.items()},
        "unconditional_lower": str(survival * max(0, 1 - capacity + partition)),
    }


def certificate():
    rows = [assignment_row(labels) for labels in product((1, 2), repeat=4)]
    forest = min(Fraction(row["forest_credit"]) for row in rows)
    partition = min(Fraction(value) for row in rows for value in row["partition_excess"])
    return {
        "schema": "erdos7-002/four-classes-v1",
        "moduli": [3 * q for q in PRIVATE_PRIMES],
        "residue_one_masses": [str(s) for s in ENDPOINTS],
        "rows": rows,
        "forest_minimum": str(forest),
        "partition_minimum": str(partition),
        "sharpness_witness": sharpness_witness(),
        "density": density_comparison(forest, partition),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
