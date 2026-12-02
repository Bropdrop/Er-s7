# Erdős 7, study 002 — sharp overlap for four mixed classes

**The sharp uniform deduction is $10/1001$.** Let the odd period $L$ be divisible by $3\cdot5\cdot7\cdot11\cdot13$. Complete the distinct-modulus family to all nontrivial divisors of $L$, translate its prime classes to zero, and replace redundant nonunit mixed classes by unit classes. Under uniform measure modulo $L$ conditioned on avoiding all pure prime-power classes, the sum of the probabilities of the four classes modulo $15,21,33,39$ exceeds their union probability by at least $10/1001$. Arbitrary finite prime-power exponents are allowed. The gain over the isolated $1/231$ is $17/3003$. [Full proof and normalization](PROOF.md)

Each class selects one of two surviving residues modulo 3. The least favorable split puts 15 alone and 21, 33, 39 together. A fixed forest on the triple certifies $1/231+1/273=8/1001$, the optimum for the uniform pair-weight relaxation. Counting the union exactly inside each residue gives $10/1001$ after the triple intersection is accounted for. Explicit finite families with periods $15015^h$ approach that value, proving optimality for the four individual classes. [Assignment table and limiting construction](PROOF.md#3-exact-partition-identity)

## Effect on uncovered density

For periods with total prime support exactly $\{3,5,7,11,13\}$, summing all 26 mixed-support caps gives $566/495$. The pure-power survivor density is at least $33/128$.

| Deduction | Conditional uncovered gap |
|---|---:|
| Ordinary union bound | $-71/495$ |
| Imported isolated pair | $-482/3465$ |
| Best fixed forest at pair floors | $-6101/45045$ |
| Exact four-class partition | $-6011/45045$ |

The unconditional density guarantee from this calculation remains **zero**. The sharp local result leaves a conditional deficit of $6011/45045$ to reach zero. Berger, Felzenbaum and Fraenkel already excluded five-prime odd distinct coverings in 1987. The benchmark measures how much these four shared residue choices recover. [Complete density calculation](PROOF.md#5-transfer-to-the-complete-union) · [Published five-prime result](https://matwbn.icm.edu.pl/ksiazki/aa/aa48/aa4816.pdf)

## Check and reproduce

Run from the repository root with Python 3.10+ and the standard library.

```sh
python3 studies/erdos7-002/replay.py
```

The replay regenerates the certificate byte-for-byte. An independent checker exhausts all compatible forests, counts 15,015 equally weighted atoms at each of 32 label/mass cases, checks four actual finite-height examples, and sums the mixed caps from their supports. Eight deliberate corruptions were each rejected for the expected reason. The general exponent bound and limiting construction are written proofs. This checkpoint has no Lean formalization or independent human review. [Generator](generate_certificate.py) · [Certificate](certificate.json) · [Independent checker](check_certificate.py) · [Recorded replay](results/replay.json) · [Review and prior art](REVIEW.md)

The imported manifest and all 29 listed files passed checksum verification. The baseline replay reproduced the 754/945 coverage maximum, 191 uncovered residues, rejection of 753 in both implementations, the repunit certificate and the Shearer checks. Its mathematical outputs matched the archived replay. [Baseline replay](results/baseline_replay.json) · [Provenance, commands and continuation log](PROGRESS.md)

**Remaining gap.** A positive uniform density bound by this comparison requires a joint saving greater than $6011/45045$ beyond the proved four-class credit, through other mixed events or smaller simultaneous probability caps. Larger prime supports and further mixed conditioning require separate estimates. The existence of a finite covering by distinct odd moduli greater than one remains open.

**Follow-up.** A different product set, obtained by projecting every $3q^b$ class to its $q^b$ coordinate, gives ordinary uncovered density at least $1/5760$ on this five-prime block. Four matched pairs of disjoint supports suffice. The follow-up also gives an exact count of lifts through a new prime power and identifies the estimate needed to iterate it. [Proof, matching certificate and research direction](PRIME_LIFTING.md) · [Checked arithmetic](results/lifting_replay.json)

## Adjoining 29 to the first eight odd primes

**Enforcing one residue choice per modulus still exhausts the fixed A1 reserve.** On $23\bmod135$, consider moduli $29^a g\prod p_i^{d_i}$ with $g\mid135$ and $p_i=7,11,13,17,19,23$. Align their old projections at a designated root for each $p_i$. If an old history matches the roots to depths $j_i$, put $M=\prod_i(1+j_i)$. One explicit assignment to these distinct numerical moduli blocks the fraction $\min\{1,8M(1-29^{-H})/28\}$ of the $29^H$ lifts in **every** old fiber. This attains the counting upper bound for all finite exponent heights. Every fiber with $M\ge4$ is completely blocked. [Proof and explicit digit assignment](prime29/PROOF.md#1-the-actual-congruences-and-their-optimum) · [Certificate](prime29/certificate.json)

| A1 accounting with the six old caps fixed | 135-cell units |
|---|---:|
| Remaining reserve before 29 | $0.012492546045\ldots$ |
| Exact one-cell loss after optimizing the new cap under the auxiliary history law, old heights at least 3 | $218469975967627656/2232756729483655375=0.097847639683\ldots$ |
| Remaining deficit from this cell alone | $0.085355093638\ldots$ |

This calculation leaves a zero uncovered-density guarantee for that comparison. The same value is the exact worst case over dependent old transitions that obey the six density caps, with deletions charged in absolute mass. Each depth along a fixed root specifies one cylinder, which permits a direct proof of the upper bound. A product of capped, pure-avoiding coordinate laws attains it. An actual covering family imposes further mixed exclusions. In a finite example with the old $1\bmod77$ class deleted, one shared assignment can fully block exactly $1945/22656$ of 4,485,888 old survivors in the worst case. At height one the exact fraction of their lifts left uncovered is $373963/657024$. [Capped-history comparison](prime29/PROOF.md#4-exact-terminal-loss-with-the-preceding-auxiliary-law-fixed) · [Mixed-family benchmark](prime29/PROOF.md#2-what-can-be-forced-on-actual-old-survivors) · [Exact replay](prime29/replay.json)

For **arbitrary** projected residues and **all** divisors ending at 29 on these nine primes, let $s$ be the ordinary fraction of old histories surviving on $23\bmod135$. The ordinary uncovered density conditional on that cell is at least $\frac57(s-348359/819200)_+$. The earlier comparison supplies no value of $s$ sufficient to make this bound positive. The next missing input is a joint bound on the old survivors that match two roots to depth one or one root to depth three. Excluding support on nine primes, and the general Erdős problem, remain open in this work. [Full-inventory bound](prime29/PROOF.md#5-a-bound-for-the-full-inventory-under-ordinary-uniform-measure)

Run the stage-29 replay from the repository root with

```sh
python3 -I studies/erdos7-002/prime29/replay.py
```

The upstream v1.0.1 diagnostic reproduced all 16 reports. The stage-29 checker tests 4,096 truncated profiles, checks numerical CRT classes and corrupted witnesses, and uses exact integer and rational arithmetic. This research has a written proof and a computational replay. It has no Lean formalization or independent human review. [Source replay](prime29/source_replay.json) · [Checker](prime29/check.py) · [Review and reproduction](REVIEW.md#stage-29-review)
