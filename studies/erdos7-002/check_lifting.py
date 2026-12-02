"""Replay the four matched support pairs and the exact prime-power lifting example."""

from fractions import Fraction
from itertools import combinations
import json
from math import prod
from pathlib import Path


PRIMES = (3, 5, 7, 11, 13)
MATCHING = (
    ((3, 5), (7, 11)),
    ((3, 7), (5, 11)),
    ((3, 11), (5, 7)),
    ((5, 13), (3, 7, 11)),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_projection():
    # One excluded class per ternary depth, at most two at each other depth.
    survival = {p: 1 - Fraction(1 if p == 3 else 2, p - 1) for p in PRIMES}
    caps = {}
    for size in range(2, len(PRIMES) + 1):
        for support in combinations(PRIMES, size):
            factors = []
            for p in support:
                # Every 3*q^b class was projected away. 3^a*q^b starts at a=2.
                first = 2 if p == 3 and size == 2 else 1
                tail = Fraction(1, p ** (first - 1) * (p - 1))
                factors.append(tail / survival[p])
            caps[support] = prod(factors)
    used = set()
    paired_unions = Fraction(0)
    for left, right in MATCHING:
        require(set(left).isdisjoint(right), "supports within a pair must be disjoint")
        require(left not in used and right not in used, "support used twice")
        used.update((left, right))
        paired_unions += 1 - (1 - caps[left]) * (1 - caps[right])
    union = paired_unions + sum(cap for s, cap in caps.items() if s not in used)
    box = prod(survival.values())
    require(len(caps) == 26 and sum(caps.values()) == Fraction(65, 64), "mixed caps")
    require(box == Fraction(1, 9) and union == Fraction(639, 640), "matched bound")
    return {"support_count": len(caps), "sum_before_matching": str(sum(caps.values())),
            "products_saved": [str(caps[a] * caps[b]) for a, b in MATCHING],
            "matched_union_upper": str(union), "box_density_lower": str(box),
            "uncovered_density_lower": str(box * (1 - union))}


def check_lifts():
    baseline = Path(__file__).resolve().parent / "results/baseline_replay.json"
    classes = json.loads(baseline.read_bytes())["coverage_945"]["witness"]
    base, prime, power = 35, 3, 27
    period = base * power
    old = [(d, r) for d, r in classes if base % d == 0]
    survivors = [x for x in range(base) if all(x % d != r for d, r in old)]
    # Compare with the actual original congruences over one entire period.
    holes = [n for n in range(period) if all(n % d != r for d, r in classes)]
    lifted_count = 0
    overloaded = {}
    for x in survivors:
        cylinders = []
        for d, r in classes:
            if d % prime:
                continue
            m = d
            while m % prime == 0:
                m //= prime
            if x % m == r % m:
                k = d // m
                cylinders.append((k, r % k))
        maximal = [(k, r) for k, r in set(cylinders)
                   if not any(j < k and r % j == b for j, b in cylinders)]
        lifts = power - sum(power // k for k, _ in maximal)
        actual = sorted(n % power for n in holes if n % base == x)
        require(lifts == len(actual), f"wrong lift count above {x}")
        lifted_count += lifts
        raw = sum(Fraction(1, k) for k, _ in cylinders)
        if raw >= 1:
            overloaded[str(x)] = {"summed_mass_before_merging": str(raw),
                                  "surviving_residues_mod_27": actual}
    require(len(survivors) == 23 and len(holes) == lifted_count == 191, "witness counts")
    require(overloaded == {
        "2": {"summed_mass_before_merging": "34/27", "surviving_residues_mod_27": [13, 22]},
        "12": {"summed_mass_before_merging": "28/27", "surviving_residues_mod_27": [13, 22]},
    }, "overloaded fiber examples")
    return {"base_period": base, "prime_power": power, "base_survivors": len(survivors),
            "uncovered_in_period": lifted_count, "fibers_with_raw_sum_at_least_one": overloaded}


if __name__ == "__main__":
    print(json.dumps({"status": "PASS", "projection": check_projection(),
                      "lifting": check_lifts()}, indent=2))
