# Review record

**2026-12-02.** This was an automated mathematical and computational review. The generator and independent checker were written in the same research session. The checker uses a different algorithm and imports no study code. Human peer review and Lean formalization remain outstanding.

## Proof audit

| Question | Check and outcome |
|---|---|
| Do the four events necessarily exist and select units? | Completion supplies them. Translation takes each prime class to zero. A discarded nonunit mixed class stays covered by at least one of those zero classes. The translated original complement contains the final complement. The local probability statement concerns the final classes. |
| Could many higher powers delete an entire nonzero digit? | At each prime there is at most one class per height. The total higher deletion is bounded by a geometric tail, and deletion from the target digit appears in both counts of its conditional probability. This gives the finite floor $\beta_{p,e}$, even with overlapping deletions. |
| Are private hits independent inside a label? | The pure survivor set is a CRT rectangle. Specifying a ternary label restricts only its 3-coordinate. Hence the other four coordinate laws are the same in both fibers. The two label masses sum to one. |
| Can pair credits count a triple or quadruple too many times? | The forest depends only on the assigned labels. Every active vertex subset obeys the pointwise edge bound. The partition counts the exact excess multiplicity, respectively two or three at a triple or quadruple hit. |
| Could a fractionally optimal row fail to approximate any family? | In the minimizing split, concentrate disjoint higher deletions in residue 1 at each prime. This constructs actual finite systems with depressed triple fiber and private masses tending simultaneously to their floors. Other mixed divisors can all use residue 1. |
| Does the local estimate enter the complete union with its sign intact? | The count of all mixed hits dominates the selected hit count pointwise. The checker sums all 26 support caps separately. Their contributions by support size 2, 3, 4, 5 are respectively $1366,302,29,1$ over $1485$. The sum is $566/495$. Clip the conditional estimate at zero before multiplying by the survival floor. |

Two small checks probed the measure hypotheses directly. With $e_p=3$, fix the prime class at zero and enumerate every choice of the $p^2$ and $p^3$ classes. Including all overlaps, the smallest surviving mass of $1\bmod p$ was $5/14$ in 243 choices for $p=3$, and $19/94$ in 3,125 choices for $p=5$. Both agree with the finite formula. The following stand-alone calculation reproduces the minima.

```sh
python3 - <<'PY'
from fractions import Fraction
from itertools import product

for p in (3, 5):
    def mass(a, b):
        live = [x for x in range(p**3) if x % p and x % (p**2) != a and x != b]
        return Fraction(sum(x % p == 1 for x in live), len(live))
    choices = product(range(p**2), range(p**3))
    print(p, min(mass(a, b) for a, b in choices))
PY
```

For the second check take squarefree $L=15015$, zero prime classes, and $1$ modulo each of $21,33,77$. There are 5,760 pure survivors. Exactly 48 satisfy the 21/33 pair, giving mass $1/120$. All 48 also satisfy the class modulo 77. Further conditioning on avoiding it leaves 5,664 survivors and gives the pair mass zero. Thus even one additional mixed exclusion can destroy an intersection used here. Extra prime coordinates in the local lemma are harmless by the product proof. An extension of the density estimate to a larger prime support needs the additional mixed moduli in its sum.

## Computational review

The generator evaluates two closed formulas per assignment, the maximum-weight star in each label block and the product for its union. The checker instead tests every one of the 64 subsets of the six possible edges against all 16 active vertex sets. Exactly 38 subsets pass. It verifies that each submitted edge list is compatible and attains the exhaustive optimum for that labeling.

For each of the 16 label assignments, the checker counts excess pointwise at each of the two endpoint laws. CRT identifies 15,015 distinct tuples with a complete interval of integers. At a private prime, one of $q$ coordinate values means a hit. Of three equal ternary tickets, one or two mean label 1. These are finite models of the limiting probabilities. For the sharpness examples at heights 1 through 4, the checker separately deletes the actual pure congruences on each prime-power coordinate and counts tuples with multiplicity. At height 1 it also scans the full period and finds excess $3/160$ on the 5,760 survivors. The written geometric proof supplies uniformity in height.

The checker rejected each of eight controls, including a missing assignment, a triangle, incompatible labels, a suboptimal forest, a wrong nonminimal endpoint, an inflated optimum, a corrupted finite example, and a reduced mixed capacity. A clean `git clone --no-local` of the code milestone `3527f5b00c6cca3aaa7e7d840ac91f51bc4a6af1` ran `python3 -I studies/erdos7-002/replay.py`, reproduced the recorded JSON byte-for-byte, and left its working tree clean. The report SHA-256 was `28c2ebce4b0691336dcbfbed4a70abbb039183685800cdb5cc8156345921a799`. [Checker](check_certificate.py) · [Replay evidence](results/replay.json)

The baseline replay produced the same mathematical fields and input digests as the import. The two Python patch versions and four elapsed times account for the comparison differences. For the present block the imported Shearer full polynomial is $-116/1485$. Its required positivity already fails on the full vertex set. This study uses the ordinary union bound. A joint Shearer argument would have to justify the modified estimate and its induced-subset conditions. [Baseline evidence](results/baseline_replay.json) · [Imported positivity argument](../erdos7-001/theory/shearer_bound.md)

## Sources and claim status

- David Hunter published spanning-tree upper bounds for unions in 1976. Berger, Felzenbaum and Fraenkel gave the forest inequality explicitly in `2 of their 1987 *Acta Arithmetica* paper. Their equations (22)–(25) use a forest on support sets with disjoint index pairs along its edges. Their result already excludes every distinct odd covering with at most five prime factors in the period. This study evaluates four classes sharing the prime 3. [Hunter, *An upper bound for the probability of a union*](https://doi.org/10.2307/3212481) · [Berger, Felzenbaum and Fraenkel, Part II, pp. 74–79](https://matwbn.icm.edu.pl/ksiazki/aa/aa48/aa4816.pdf)
- Ege Öztürk's August 2026 preprint describes the CRT grid of pure-power survivors and a matching of mixed boxes of disjoint support. Chengyi Fang's November 2026 preprint gives an exclusive-assignment criterion and a formula for periods $3^aqr$. At $a=3,q=5,r=7$ that formula gives 191 uncovered residues. Öztürk had also reported this value explicitly. Study 001's two exact searches reproduced it here. The external preprint proofs have separate verification status. [Öztürk, grid and matching, Theorem 4](https://www.researchgate.net/publication/412442828_Closed-form_nonexistence_certificates_for_odd_covering_systems) · [Öztürk, finite-period computation, `6](https://doi.org/10.13140/RG.2.2.24816.42243) · [Fang, v1](https://hexagonmath.org/2611.01337v1)
- Michael Schroeder's September 2026 preprint reports a nine-prime necessity theorem at arbitrary exponent heights, a quantitative density statement for at most eight primes, and a Lean development. We checked the author's statement and release status. Independent verification of that external formalization lies outside this replay. [Author's v1.0.1 companion](https://michaelschroeder.ai/research/NinePrimeSupport/companion)
- Sun's published Corollary 1.2 establishes the imported multiplicity variation under a more general maximal-modulus hypothesis. Filaseta and Harvey's published Theorem 3.1 gives arbitrarily sparse exact covers of the powers of two with distinct moduli and arbitrarily large prime factors. Translation gives the binary repunit precedent. The imported finite-base barrier explains why testing fixed repunit supports cannot certify an uncovered point. [Sun, Corollary 1.2](https://arxiv.org/pdf/math/0409279) · [Filaseta and Harvey, Theorem 3.1](https://hal.science/hal-04167632v1/document#page=9) · [Imported barrier](../erdos7-001/theory/theorem.md)

The newly checked statement relative to study 001 is the sharp $10/1001$ local excess and its five-prime union-bound arithmetic. The literature check included the two numerical constants, the four moduli, the earlier forest argument, and the recent residue-compatibility work. Historical priority for this formulation is unestablished. The result serves as a benchmark for retaining residue choices. Neither `lean` nor `lake` was on the environment's command path. A Lean build, declaration inspection, axiom audit and independent formal replay remain outstanding.

## Follow-up review

The projected five-prime calculation rebuilds a product set after enlarging every $3q^b$ class to a single-coordinate class. Each matched pair uses disjoint coordinates, and each support group occurs in at most one pair. The union function $u+v-uv$ is monotone in both actual probabilities, which justifies inserting the two upper caps. Separate enumeration of all 26 supports reproduced the closed-form sum $65/64$ and the paired upper bound $639/640$. For the prime-power lifting identity, direct enumeration of the archived witness matched the count in every fiber modulo 35, including two where the simple sum of blocked fractions exceeded one. These checks establish the finite calculations. The $29^e$ extension and the unrestricted induction remain research targets. [Follow-up proof](PRIME_LIFTING.md) · [Recorded checks](results/lifting_replay.json)

## Stage-29 review

**2026-12-02.** The witness generator and standalone checker were written in this session. The checker imports no generator or upstream code. The ordinary proof, independent algorithms, and clean replay have separate roles. No human reviewed this extension and no Lean build, axiom audit, or independent formal replay was performed for it.

| Scope or failure mode | Evidence |
|---|---|
| Could the 29-residue depend on the sampled history? | Every row names eight actual moduli via its anchor divisors. One prefix rule sets their residues at every depth. The checker unions the rows available in each of all 4,096 profiles. A chain or a pair covers the whole first level in all 4,083 high profiles. |
| Can different depths collide at low load? | The continuation digit is absent from the 13 low profiles. Direct integer counts through height 3 check the finite cases. The proof compares the first differing digit at arbitrary depths. |
| Does CRT yield ordinary numerical classes? | Direct enumeration at old period $135\cdot7\cdot11$ tests all 2,233 and 64,757 lifts of the anchor cell at terminal heights 1 and 2. The old residues in the other four coordinates are fixed away from their roots on this slice. |
| Does the calculation survive conditioning on mixed classes? | Root averaging in Theorem 2 keeps each old history fixed and applies to any old law. Replacing joint probabilities by marginals fails in an explicit six-coordinate control. A separate enumeration retains all 4,485,888 surviving unit histories after the old $1\bmod77$ deletion. |
| Can the auxiliary run law respect the caps and the pure deletions? | A finite product of explicit densities realizes the required tails. The checker counts 18 pure-avoiding coordinate laws through height 3. Neither the construction nor the source identifies this product as the actual A1 live law. |
| Do dependent old transitions require a product assumption? | For one nested root per prime, each increasing function splits into nonnegative tail increments. Reverse integration uses only conditional cylinder caps and subprobability mass at most one. In a finite control the saturated absolute mass is $15987347/141892608$, below the corresponding auxiliary bound. Renormalizing after deleting the other histories would give one. |
| What happens to all other moduli? | Proposition 3 sums every exponent vector, including all deeper 3- and 5-prefixes. It keeps $U$ inside the integral. A separate finite nonaligned family checks the first moment exactly and compares the density bound with direct counts. |
| Could an invalid certificate pass? | Eight deliberate changes were rejected for their expected reasons. A permutation of two mixed anchor labels was accepted, showing the checker also recognizes an alternative valid witness. |

Schroeder's author preprint v1.0.1 supplies the A1 state, the convex comparison, its one-cell minimum and its separate all-cap obstruction. Its rank-ten research note already singles out alignment at 23, and suggests retaining projections at prime 11. The present experiment determines simultaneous attainability by actual 29-power cylinders, its minimax consequence, and the ordinary-density estimate under the stated restricted supports. We make no claim of historical priority or improved prime rank. [Author's preprint, §10](https://michaelschroeder.ai/research/NinePrimeSupport/nine_prime_support_zenodo_v1.0.1.pdf#page=23) · [Versioned source and diagnostic](https://doi.org/10.5281/zenodo.22759614) · [Erdős problem 7](https://www.erdosproblems.com/7)

The source replay used CPython 3.12.14 and GNU C++ 14.2.0. The wrapper verifies the archive SHA-256, runs the original §10 diagnostic in a temporary extraction, compares the two regenerated fixed-cap/candidate reports and all 14 acceptance reports with their archived bytes, and exports the exact inputs used here. The stage-29 replay needs only the Python standard library. To reproduce both from the repository root, use

```sh
python3 -I studies/erdos7-002/prime29/replay.py
stage29_tmp=$(mktemp -d)
curl -fL -A research-reference-check/1.0 -o "$stage29_tmp/source.zip" \
  https://michaelschroeder.ai/research/NinePrimeSupport/nine-prime-support-1.0.1.zip
python3 -I studies/erdos7-002/prime29/replay_source.py "$stage29_tmp/source.zip" > "$stage29_tmp/receipt.json"
cmp "$stage29_tmp/receipt.json" studies/erdos7-002/prime29/source_replay.json
```

[Generator](prime29/generate.py) · [Independent checker](prime29/check.py) · [Source replay wrapper](prime29/replay_source.py) · [Exact reports](prime29/replay.json)

A fresh GitHub clone at `4f2a555a1d1a1097b3732e19745fe2f3246fedd7` ran the stage-29, four-class and lifting replays under `python3 -I`. All three reports matched their committed bytes and the working tree was clean. The source diagnostic had also run in a fresh clone at `33dd8c09970d22328dc2d13f4317e0714f3a26ec` with a separately downloaded archive. Its output SHA-256 was `308f1ba808cd3374c2042a1e1a513a11134356f64352f02e61844eff63c79b22`. The wrapper and receipt were byte-identical at the later commit. Comparing against the original base showed the imported study tree still at `13e0cf55f3829212382ddae4cdeb307def488dd9`.
