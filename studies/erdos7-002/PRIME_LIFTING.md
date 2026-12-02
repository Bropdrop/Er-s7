# Five-prime noncoverage and the next prime-power step

The four-event statistic has infimum $10/1001$. To get a positive density on the five-prime block, we can change which classes we remove first. The following calculation gives ordinary uncovered density at least **$1/5760$**. It uses the projection from Berger, Felzenbaum and Fraenkel's published five-prime exclusion and an elementary matching. Its role here is to close the benchmark and exhibit the data needed for a proof with more primes. [Four-class result](RESULT.md) · [Berger, Felzenbaum and Fraenkel, Part II, §2, equation (7)](https://matwbn.icm.edu.pl/ksiazki/aa/aa48/aa4816.pdf)

## A product set on which four matched pairs suffice

Assume the distinct odd moduli greater than one divide a common period $L$ whose prime support is exactly $P=\{3,5,7,11,13\}$. The exponents are arbitrary positive finite integers. Work with uniform measure on $\mathbb Z/L\mathbb Z$. Complete the family to all nontrivial divisors as in the four-class proof. Completion enlarges the union, so an uncovered-density lower bound transfers to the original family. The argument below works for all residues.

For $q\in Q=\{5,7,11,13\}$, enlarge each class $a\bmod 3q^b$ to $a\bmod q^b$. Form $S$ by avoiding every pure-power class and every such enlarged class. At 3 this removes one class per height. At each $q$ it removes at most two classes per height. All these exclusions now involve just one prime coordinate. Thus $S$ is a product, and uniform measure conditional on $S$ has independent coordinates. The union being enlarged can only make the lower-density estimate more conservative. This constructs the measure used throughout this calculation. The four-class credit from the original pure-power-conditioned measure is used only in the earlier comparison.

The surviving coordinate fractions have floors $\alpha_3\ge1/2$ and $\alpha_q\ge(q-3)/(q-1)$. These follow by summing $p^{-a}$ over heights $a\ge1$, and allow overlapping deletions. In particular

$$
\mathbb P(S)\ge \tfrac12\cdot\tfrac12\cdot\tfrac23\cdot\tfrac45\cdot\tfrac56=\tfrac19.
$$

For each mixed support $I$, group the remaining classes of that **exact** support into one event $B_I$. Within $S$ it depends only on the coordinates in $I$. Set $r_q=1/(q-3)$. Each coordinate cell of depth $a$ has conditional mass at most $p^{-a}/\alpha_p$. Distinct moduli give at most one class per exponent vector, so summing these products yields the following caps for $\mathbb P(B_I\mid S)$.

| Support $I$ | Probability cap |
|---|---:|
| $T\subseteq Q$ of size at least two | $\prod_{q\in T}r_q$ |
| $\{3,q\}$ | $r_q/3$ |
| $\{3\}\cup T$ for $T\subseteq Q$ of size at least two | $\prod_{q\in T}r_q$ |

Indeed, $\sum_{a\ge1}q^{-a}/\alpha_q\le r_q$. At 3 the full geometric sum gives a factor at most one. For $\{3,q\}$ all classes of ternary depth one have already been projected away, and $\sum_{a\ge2}3^{-a}/\alpha_3\le1/3$. With $r_q$ equal to $1/2,1/4,1/8,1/10$, the sum of the 26 caps is

$$
\tfrac13\sum_{q\in Q}r_q+
2\left(\prod_{q\in Q}(1+r_q)-1-\sum_{q\in Q}r_q\right)=\tfrac{65}{64}.
$$

Pair the following support events. Each event occurs in at most one row. The two events in each row use disjoint prime coordinates, so their actual conditional probabilities $u,v$ give union probability $u+v-uv$. This expression is nondecreasing in both variables on $[0,1]^2$. We can therefore evaluate it at the two caps and take the union bound over the four paired unions and all unpaired events. This argument needs independence only within each row.

| Left support | Right support | Left cap | Right cap | Saving over sum of caps |
|---|---|---:|---:|---:|
| $\{3,5\}$ | $\{7,11\}$ | $1/6$ | $1/32$ | $1/192$ |
| $\{3,7\}$ | $\{5,11\}$ | $1/12$ | $1/16$ | $1/192$ |
| $\{3,11\}$ | $\{5,7\}$ | $1/24$ | $1/8$ | $1/192$ |
| $\{5,13\}$ | $\{3,7,11\}$ | $1/20$ | $1/32$ | $1/640$ |

The conditional mixed union is at most $65/64-3/192-1/640=639/640$. At least $1/640$ of $S$ survives. Multiplying by $1/9$ proves the claimed $1/5760$. The products in the table are savings in a monotone upper bound. The actual intersections can be smaller. The $10/1001$ theorem and this computation each retain their own hypotheses and probability space.

## An exact criterion for adjoining any prime power

Now take any finite family of distinct odd moduli dividing $Mp^e$, where $p$ is an odd prime, $p\nmid M$ and $e\ge1$. For a divisor $D$ of this period, let $U(D)$ be the residues modulo $D$ avoiding the classes whose moduli divide $D$. This uses counts and the ordinary CRT bijection. It imposes no product assumption on $U(M)$.

Fix $x\in U(M)$. Each new modulus is $d p^a$ for $d\mid M$ and $1\le a\le e$. Its class with residue $b$ can affect a lift of $x$ exactly when $x\equiv b\bmod d$. If compatible, it blocks the cell $y\equiv b\bmod p^a$ in the new coordinate. Collect all such cells, merge duplicates and retain those maximal under inclusion. Call the result $\mathcal B_p(x)$. Any two cells in a single prime-power coordinate are disjoint or one contains the other, since the smaller modulus divides the larger. The retained cells are therefore disjoint. A cell of modulus $p^a$ contains $p^{e-a}$ residues modulo $p^e$, giving the identity

$$
|U(Mp^e)|=p^e\sum_{x\in U(M)}(1-h_p(x)),\qquad
h_p(x)=\sum_{(b\bmod p^a)\in\mathcal B_p(x)}p^{-a}.
$$

This is exact even if a previously chosen mixed event couples every old coordinate. Every covered lift belongs to one of the retained cells, and every counted cell blocks its entire set of lifts. In particular one $x$ with $h_p(x)<1$ certifies a surviving residue at the next stage.

For the archived period-945 witness, take $M=35$ and $p^e=27$. There are 23 old survivors. At $x=2\bmod35$ the naive sum over all compatible classes is $34/27$. At $x=12\bmod35$ it is $28/27$. In **both** fibers the actual blocked fraction is $25/27$, leaving residues 13 and 22 modulo 27. Summing over all fibers gives 191 uncovered residues, in agreement with direct testing of every original congruence. This calculation concerns the specific archived assignment. [Witness](results/baseline_replay.json) · [Exact replay](results/lifting_replay.json)

## What would resolve the unrestricted problem

An explicit distinct odd family covering one full period would give a positive answer. For a negative answer along the route above, start from the unique residue modulo 1. A sufficient theorem would construct a distribution on the old survivors using the classes already revealed, control their concentrations in the residue classes $b\bmod d$ to which new moduli can attach, and prove an average of $h_p$ strictly below one for every permitted next stage. The construction must supply the same type of control on the surviving lifts. Distinctness gives one original residue choice at each modulus, shared across all compatible old fibers. Allowing it to choose a new residue separately in each fiber discards that constraint.

A concrete test is to adjoin $29^e$ to the block on $3,5,7,11,13,17,19,23$, retain the labels in $\mathcal B_{29}(x)$, and ask for a certified bound on how many old fibers can be completely blocked simultaneously. In §10 of his rank-nine preprint, Schroeder reports a comparison charge at least $34.099$ against reserve $33.75$ at state $A_1$, $\eta=14$, even after varying the caps in that comparison. Those numbers describe the method's estimate. Testing actual shared residue choices at this state could determine how much of its charge is realizable. An estimate for that block would still need a propagation theorem covering arbitrary subsequent primes and finite heights. The published distortion method gives a precedent for tracking changes to a measure as classes are exposed. [Schroeder, §10, p. 23](https://michaelschroeder.ai/research/NinePrimeSupport/nine_prime_support_zenodo_v1.0.1.pdf#page=23) · [Balister et al., §3](https://arxiv.org/abs/2211.01417)

The required positive survival fraction may depend on the period. Indeed, the family consisting of $0\bmod p$ for all odd primes up to $z$ leaves ordinary density $\prod_{3\le p\le z}(1-1/p)$, which tends to zero. The unresolved step is control of the distribution from one prime-power stage to the next for every admissible assignment.

The matching table is an exact certificate for the five-prime calculation. The checker independently sums the geometric activities support by support and compares the lifting count in each period-945 fiber with direct enumeration. The uniformity and the lifting identity have written proofs. Historical priority for the numerical bound is unassessed and the general noncoverage question remains open. This follow-up has no Lean formalization.

```sh
python3 studies/erdos7-002/check_lifting.py
```

The stage-29 experiment has now been completed. One assignment of actual
residues can fully block every fiber with first-digit matches at two old
primes or one match through depth three on the cell $23\bmod135$. Under the
fixed auxiliary history law, the least charge from that cell alone
exceeds the old reserve by $0.085355093638\ldots$ in 135-cell units.
The next missing estimate concerns the joint mass of those profiles
after earlier mixed deletions. [Proof and finite survivor benchmark](prime29/PROOF.md)
