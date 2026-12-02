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
   The question was whether its minimizing corner is a limit of actual
   finite systems.

An all-pairs subtraction fails at three simultaneous hits, where
three pair credits exceed the excess multiplicity two.

## Derivation and generation

The pointwise forest bound gives 8/1001. In the exact partition, the excess
in a fiber is the mean number of private hits less one plus the probability
of no hit. Its monotonicity and the complementary ternary masses reduce the
calculation to 32 endpoint values. Their minimum is 10/1001. A sequence
of finite normalized families realizes the infimum in the limit. The
complete sum of the mixed caps is 566/495, so the corrected conditional
gap is −6011/45045. The local optimum cannot close this deficit by itself.
[Derivation](PROOF.md)

The certificate was generated with Python exact fractions. Its SHA-256 is
`cf07cc539d38672c2cbe59bbd6bcb82e3ffba89ce929ce7534f8bc66a750819d`.

## Independent checks

The generation command reproduced the certificate byte-for-byte. The
standalone checker tested all 64 edge sets on all possible active subsets,
counted 15,015 CRT atoms at each of the 32 endpoints, reconstructed the
finite sharpness examples at heights 1 through 4, and summed all 26 mixed
support caps. Eight altered certificates were rejected for the expected
reasons. The replay also compared the saved baseline reports, without
rerunning the imported searches. [Replay record](results/replay.json)

The full replay at code milestone `3527f5b` reproduced the recorded JSON
byte-for-byte in a clean clone. The imported Git tree is still
`13e0cf55f3829212382ddae4cdeb307def488dd9`. The source review located the
1987 five-prime exclusion and its forest inequality. Further mixed
conditioning failed an explicit check at modulus 77. Proof status is
ordinary mathematics and exact computation. [Review](REVIEW.md) ·
[Result](RESULT.md)

## Five-prime follow-up and open lifting step

Projecting the $3q^b$ classes to $q^b$ produces a different survivor
rectangle of density at least 1/9. On it the recalculated sum of mixed
caps is 65/64. Four matched pairs reduce the union upper bound to
639/640, giving ordinary uncovered density at least 1/5760. The
6011/45045 deficit still describes the earlier four-class comparison.
[Proof and exact matching](PRIME_LIFTING.md)

For the period-945 witness, above 2 modulo 35 the naive compatible-class
sum was 34/27. Merging nested and repeated cells leaves 13 and 22 modulo
27 available. The exact lift counts agree with direct enumeration on all
23 old survivors and sum to 191. [Replay](results/lifting_replay.json)

The unresolved step is to control which old survivors a new modulus can
hit, and the $p$-power cells it can block there, while retaining enough
control for the next prime. The proposed test case adjoins $29^e$ to the
first eight odd primes. A result on that one block would need a proof of
propagation to arbitrary prime support.

Next executable commands, from the repository root, to reproduce both
comparisons

```sh
python3 studies/erdos7-002/replay.py
python3 studies/erdos7-002/check_lifting.py
```

## Testing the stage at 29

The experiment starts at `1c196e1`. Schroeder's v1.0.1 source archive has
SHA-256 `9e674cf1665695945dc4d6d269ec27ad1567e9c5c236c2708b451de2a2a5196c`.
At the terminal state A1, projection 14, its fixed-cap calculation reproduced
the reserve $135/4$, the six old charges and the one-cell minimum
$2180671/9302400$. Their remaining reserve is $0.012492546045\ldots$ in
135-cell units. Comparison charges are upper estimates for an old deletion
process. Their sum does not specify the distribution of its live histories.
[Source archive](https://doi.org/10.5281/zenodo.22759614)

The test fixes the actual anchor cell $23\bmod135$ and one old residue
at each of $7,11,13,17,19,23$. Include each numerical modulus
$29^a g\prod_i p_i^{d_i}$ once, with $g\mid135$. All its projections
are fixed before observing a history. The optimization asks for the
largest fraction of the new coordinate these shared residues can cover
simultaneously in every old fiber. An exact assignment must work for
every finite choice of exponent heights. A further test uses ordinary
uniform measure on the entire cell to bound the loss for arbitrary
projections and the full nine-prime divisor inventory.

The eight labels for each old exponent pattern attain the counting upper
bound in every fiber simultaneously. With $M=\prod_i(1+j_i)$, exactly
the histories with $M\ge4$ can be fully blocked, for every finite terminal
height. At the six fixed auxiliary caps and earlier heights at least three,
this alone costs $218469975967627656/2232756729483655375$ in 135-cell
units. The fixed reserve falls short by $0.085355093638\ldots$ even after
optimizing the terminal cap. For a real mixed-deletion benchmark using
$1\bmod77$, the maximum fully blocked fraction is $1945/22656$
of 4,485,888 surviving old histories. [Proof](prime29/PROOF.md)

The attempt to repair the fixed-law comparison using shared terminal
labels alone fails. A second failed shortcut replaces joint old matches
by independent marginals. An explicit correlated history law gives
$1/3$ in place of the resulting $473/729$. With arbitrary earlier
projections and all nine-prime divisors, a separate ordinary Haar bound
is positive on this cell if its old survivor fraction exceeds
$348359/819200$. The old comparison neither establishes that inequality
nor determines the live mass of the saturated profiles.

The upstream diagnostic rebuilt all 16 reference reports byte-for-byte.
The new checker verified the 34 palettes on 4,096 profiles and eight
rejected controls, and counted ordinary congruences in two terminal
heights. The certificate and new replay SHA-256 digests are
`12c53522a3602b88f1e0d6f68cd00dc09931bfde0202410a34dd9b97689b42cb`
and `a33fd42303d1e14e17519c059b194757630277668ae128ea5987a479acff7ae2`.
The earlier study-002 overlap and lifting replays reproduced their
tracked JSON byte-for-byte. [New replay](prime29/replay.json) ·
[Source replay](prime29/source_replay.json) · [Review](REVIEW.md#stage-29-review)

The loss is also the exact worst case over dependent, sequentially
capped old kernels in this aligned model. Reverse integration of the
single-root cylinder tails proves domination for the saturation
indicator while keeping live mass unnormalized. The product example
attains the bound. Mixed deletions specific to a covering family could
improve it. [Kernel proof](prime29/PROOF.md#4-exact-terminal-loss-with-the-preceding-auxiliary-law-fixed)

A fresh GitHub clone of `4f2a555` reproduced all three study-002 replay
reports byte-for-byte. The independent upstream replay receipt also
matched, and the imported study has its original Git tree. [Clean replay record](REVIEW.md#stage-29-review)

The remaining research step is to propagate the joint first- and
third-prefix matches through the earlier mixed deletions, with the same
kernel and absolute-mass units used to pay the earlier charges. The
moduli 33, 55, 99 and 165 at prime 11 are a concrete place to try this.
The upstream author also proposes those projections. The present
experiment does not give a lower bound on the number of primes in a cover.

Next executable command from the repository root to replay the obstruction
and confirm the actual mixed-deletion benchmark

```sh
python3 -I studies/erdos7-002/prime29/replay.py
```
