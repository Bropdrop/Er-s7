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
