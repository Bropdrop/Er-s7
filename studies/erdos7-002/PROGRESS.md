# Erdős 7, study 002

## Baseline, 2026-12-02

The clean checkout of Bropdrop/Er-s7 was at
`03d09ae1dbd9bd95499ee793ea1e5a12e38edf8e`. The research branch is
`research/erdos7-002`. The 30-file import came from Bropdrop/AI-Discovery
at `e270cf6cf1d8c09daf014146f9306370e17b9075`.

From the repository root the checks executed were

```sh
(cd studies/erdos7-001 && sha256sum MANIFEST.sha256 && sha256sum -c MANIFEST.sha256)
PYTHONDONTWRITEBYTECODE=1 python3 studies/erdos7-001/verify_all.py --output studies/erdos7-002/results/baseline_replay.json
```

The manifest digest matched SOURCE.json,
`6868ec438b241b8333fe72011d998eb30e4e9981cd5beafc021328e5d4e4ec03`.
All 29 entries passed. The replay ran once with CPython 3.12.14 and
g++ (Debian 14.2.0-19) 14.2.0, using `-O2 -std=c++17`.
At period 945 both searches finished, with 55,786 Python and 81,758 C++
nodes for the upper bound 754. The witness leaves 191 residues uncovered.
Both false targets of 753 produced counterexamples. The repunit certificate
and all eight Shearer rows passed their archived checks. A recursive comparison
with the imported replay found differences only in Python version
(previously 3.12.16) and the four elapsed times. All mathematical outputs,
node counts and seven checked input digests agreed.
[Actual replay](results/baseline_replay.json)

## Optimization specified before implementation

Fix the four individual events in modulus order 15, 21, 33, 39. In the
completed, normalized family, assign each modulus a label 1 or 2 modulo 3
and a nonzero residue at its own prime q. Condition the uniform measure
only on avoiding pure powers. Compare two quantities over all 16 label
assignments, with no ordering or independence assumption on the labels.

1. Give a compatible pair of moduli 3q, 3r the fixed weight 1/(3qr).
   Maximize the sum over acyclic compatible edge sets for each assignment,
   then minimize over assignments.
2. Minimize the sum of the four individual probabilities less their union
   probability. Use the product measure with mass s in [1/3,2/3] for label
   1, complementary mass for label 2, and independent private residue masses
   t_q in [1/q,1]. The second domain initially relaxes the prime-power data.
   Check whether its minimizing corner is a limit of actual finite systems.

The gap at this checkpoint is a proof and exact evaluation for both
objectives, followed by the complete five-prime mixed-event calculation.
An all-pairs subtraction would fail at three simultaneous hits, where
three pair credits exceed the excess multiplicity two.

Next executable command, from the repository root, to inspect the imported
scalar activities used for the density comparison

```sh
rg -n 'weight|alpha|union' studies/erdos7-001/computation/support_shearer.py
```
