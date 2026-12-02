# How many lifts can one set of residues block at 29?

Write $P=(7,11,13,17,19,23)$, $G=(1,3,9,27,5,15,45,135)$, and fix the
old cell $A=\{x:x\equiv23\bmod135\}$. A fiber over $x$ consists of the
$29^H$ possible new residues, all counted with equal weight. We determine
the maximum covered fraction in **every fiber simultaneously** in the
following restricted family. Section 5 gives a separate bound for *all*
classes ending at 29 with arbitrary earlier projections.

## 1. The actual congruences and their optimum

Take any finite $H\ge1$ and $h_i\ge1$. The period is divisible by
$135\prod_i p_i^{h_i}\,29^H$. We use $H,h_i$ as the coordinate heights
in this experiment. Extra digits at 3 or 5 can be ignored in this
section. Choose roots $z_i\bmod p_i^{h_i}$. For each

$$
 m=29^a g\prod_{i=1}^6p_i^{d_i},
 \qquad 1\le a\le H,\quad g\in G,\quad 0\le d_i\le h_i,
$$

take one class. Its old projections are $23\bmod g$ and
$z_i\bmod p_i^{d_i}$. Its new residue modulo $29^a$ is free to be chosen
once per modulus. These are pairwise distinct numerical moduli, including
the pure powers of 29. The Chinese remainder theorem gives an ordinary
integer class for each choice. On $A$ set

$$
 j_i(x)=\max\{0\le j\le h_i:x\equiv z_i\bmod p_i^j\},\qquad
 M_z(x)=\prod_i(1+j_i(x)),\qquad
 t_H=\sum_{a=1}^H29^{-a}=(1-29^{-H})/28 .
$$

**Theorem 1.** For every root vector, there is a single assignment of all
new residues for which the blocked fraction at every $x\in A$ is

$$
 h(x)=\min\{1,\;8M_z(x)t_H\}.
$$

Every assignment satisfies this upper bound. In particular a fiber can
be completely blocked exactly when $M_z(x)\ge4$.

**Proof.** At each new depth $a$, precisely $8M_z(x)$ earlier projections
contain $x$. Each compatible class occupies $29^{-a}$ of the fiber. This
proves the upper bound even if all the new residues depend on $a$.

We give eight first-digit labels for each old exponent vector $d$, ordered
by $g\in G$. Let $e_i$ be a coordinate vector and number the six
coordinates $i=0,\ldots,5$ for the following construction.

* Assign $B=\{0,\ldots,7\}$ at $d=0$, in increasing order.
* At $d=e_i$ use $S_i=8+((D+i)\bmod20)$, with
  $D=\{0,1,2,3,6,8,12,15\}$. The intersections of $D$ with its translates
  by $1,2,3,4,5$ in $\mathbb Z/20$ have sizes $3,3,3,2,3$. Thus $S_i$
  and $S_j$ have at most three common digits.
* At $2e_i$ use the first eight of $\{0,\ldots,27\}\setminus(B\cup S_i)$.
  The three palettes on this chain now use 24 distinct digits, all below
  28. At $3e_i$ include the five missing digits from $\{0,\ldots,28\}$.
* At $e_i+e_j$, $i<j$, include every digit missing from
  $B\cup S_i\cup S_j$. There are at most eight, since this union has at
  least $8+8+8-3=21$ digits. In both completion steps pad to eight with
  distinct nonzero digits already used. Every other $d$ uses $1,\ldots,8$.

The certificate gives the order within each row. At new depth $a$, a
label $k$ represents lower digits $28,\ldots,28$ ($a-1$ copies) followed
by $k$. Its least nonnegative residue is $(k+1)29^{a-1}-1$. This rule
assigns even the deepest class without seeing $x$. The pure $29$-class
is zero. All higher pure classes are disjoint. Taking unit roots gives
unit residues for every mixed modulus at each of its prime divisors.

If $M_z\le3$, the matching old vectors are just $0$, optionally $e_i$,
and optionally $2e_i$ along the same axis. Their $8M_z$ labels per depth
are distinct and avoid 28. Between depths, the shorter cylinder ends in a
digit below 28 where the longer one has 28. All cylinders are disjoint.
For $M_z\ge4$, either some $j_i\ge3$ or two different $j_i$ are positive.
The corresponding chain or pair already supplies all 29 digits at depth
one. Finally $24t_H<1$ and $32t_H\ge32/29>1$ for every $H\ge1$.
This proves simultaneous equality and the asserted threshold. $\square$

Truncating each $j_i$ at 3 preserves this dichotomy. The
[certificate](certificate.json) lists 34 rows with eight labels each.
The [independent checker](check.py) tests all $4^6$ truncated profiles.
The digit construction and geometric sum above are the extension to
arbitrary finite exponents.

## 2. What can be forced on actual old survivors?

Let $X$ be the box on $A$ in which the first digit at $p_i$ belongs to a
specified set of size $b_i\ge1$, and allow every higher digit. Allow roots
in the same box. Fix any probability law $\nu$ supported on $X$, including
a law supported on correlated old survivors. Write

$$
 a_i=1/b_i,\qquad c_i=\mathbf1_{h_i\ge3}/(b_i p_i^2).
$$

Define

$$
 S(a,c)=1-\prod_i(1-a_i)
          -\sum_i(a_i-c_i)\prod_{k\ne i}(1-a_k).
 \tag{1}
$$

**Theorem 2.** For this family, $\inf_\nu\max_{z,\;\text{new residues}}
\nu\{x:h(x)=1\}=S(a,c)$. A maximizing choice for a given law may depend
on that law. One choice covers the specified fibers simultaneously.

**Proof.** Choose each root independently and uniformly from its allowed
finite coordinate. For each *fixed* old $x$, the probability (over
roots) of agreeing through depth $k$, $1\le k\le h_i$, is
$1/(b_i p_i^{k-1})$. The event $M_z<4$ means all runs are zero, or
exactly one run is positive and has length at most two. These disjoint
cases give (1) for $\Pr_z(M_z\ge4)$. Averaging over $\nu$ proves existence
of one root vector with saturated fraction at least $S$. For the converse
take the uniform product law on the allowed coordinate box. For every
fixed root vector the run tails have exactly the same probabilities. The
upper bound of Theorem 1 then gives at most $S$. $\square$

| Allowed old first digits | All $h_i=1$ | All $h_i\ge3$ |
|---|---:|---:|
| Every digit, $b_i=p_i$ | $531917/7436429$ | $2792844945798285919/37385278678474325599$ |
| Units, $b_i=p_i-1$ | $8593/101376$ | $126002492896465/1427588765611008$ |

For mixed heights use (1). If old pure prime classes were translated to
zero, any live history on $A$ has unit old digits. Thus for *every*
nonempty such live distribution an adversary can fully block at least
$8593/101376$ of its mass using one set of new congruences. The reverse
minimax example ranges over probability laws on the entire unit box.
Additional exclusions from actual old classes can restrict that set of laws.

For ordinary uniform old coordinates on $A$, write $r_m=\Pr(M_z=m)$.
The exact minimum ordinary density of uncovered lifts **for the aligned
inventory alone**, conditional on $A$, is

$$
 \sum_{m=1}^3 r_m(1-8m t_H).
 \tag{2}
$$

For the full Haar box, all $h_i\ge3$ and $H\to\infty$, this is
$147686667732400296960/261696950749320279193$ (about $0.56434$).
Increasing any height can only add compatible cylinders under this
construction, so this limit is the uniform infimum for (2). An old
deletion or a modulus outside the aligned inventory requires its own
accounting.

## 3. Reproducing the A1 comparison

Schroeder's v1.0.1 preprint studies the first eight odd primes. Its
separate rank-ten diagnostic appends 29. In state A1 with $\eta=14$ the
old thresholds are $(2,4,4,8,8,12)$. Write $R=135/4-\sum_{p\in P}L_p$
for the remaining reserve in 135-cell units, where $L_p$ are its six
exact upper charges. The zero-depth anchor term at $23\bmod135$ has
weight $w=8/15$ and projection count zero. The source's six auxiliary
runs are independent with $\Pr(J_i\ge k)=C_i/p_i^k$ for $k\ge1$, where
$C=(3/2,5/3,3/2,2,9/5,11/5)$. The source replay records $R$, all the
$L_p$ and the interval certificate. [Preprint, §10](https://michaelschroeder.ai/research/NinePrimeSupport/nine_prime_support_zenodo_v1.0.1.pdf#page=23) · [Source archive](https://doi.org/10.5281/zenodo.22759614) · [Replayed values](source_replay.json)

For the untruncated auxiliary $M=\prod_i(1+J_i)$, the original one-cell
functional is $w\,\mathbb E(8M-t)_+/(28-t)$ for $1\le t<28$. Here
$\mathbb EM=\prod_i(1+C_i/(p_i-1))=22869/10240$. Since $8M$ is a
multiple of eight, the numerator is affine between $1,8,16,24,28$.
The ratio is monotone or constant on each interval, and diverges at 28
because $\Pr(M\ge4)>0$. Computing the four finite endpoints gives the
minimum $2180671/9302400$ at 16. The source's 13-interval computation
gives a total at least $34099/1000$ under joint retuning in the original
comparison. These are source results. The ordinary proof below evaluates
a different terminal calculation.

## 4. Exact terminal loss with the preceding auxiliary law fixed

Define a one-cell experiment. Keep $w$, $C_i$, and the six charges fixed.
Truncate each run at $h_i$. For a concrete version fix unit roots, give
their first digit probability $C_i/p_i$, distribute the remaining mass
over the other unit first digits, and choose subsequent digits uniformly
and independently. Take the product over $i$. With these designated
roots the actual old coordinates have the prescribed run law. Allow all
terminal residue choices of Section 1 and optimize the terminal kernel.
The earlier live histories of a covering proof have a different,
family-dependent law. The paper's domination for increasing convex costs
does not authorize substituting this product law into a nonconvex
saturation indicator.

If $h$ is the union fraction (pure and mixed) in a fiber, and a normalized
kernel has density at most $K$ relative to uniform new digits, vanishing
on pure classes, its least possible mixed loss is
$(1-K(1-h))_+$. Indeed the good digits accept at most $K(1-h)$ mass.
Fill them up to that cap or until all the mass is used, then place the
rest on mixed bad digits outside the pure set. Feasibility holds whenever
$K(1-t_H)\ge1$, since the pure union has size at most $t_H$.
Every saturated fiber loses one for any feasible cap. If $M_z\le3$,
$h\le24t_H<6/7$, so cap $K=7$ permits zero loss there. This cap corresponds
to terminal threshold 24 under the source convention.

Consequently the exact minimum over admissible terminal caps of the
worst expected *optimized-kernel* loss in this one-cell experiment,
multiplied by $w$, is

$$
 w\,S(a,c),\qquad a_i=C_i/p_i,\qquad
 c_i=\mathbf1_{h_i\ge3} C_i/p_i^3.
 \tag{3}
$$

Theorem 1 supplies a single assignment attaining all saturated fibers,
and the same cap 7 gives the matching upper bound for every assignment.
When all $h_i\ge3$ this value is
$218469975967627656/2232756729483655375=0.09784763968\ldots$.
Even $h_i=1$ for every $i$ gives $0.09585628036\ldots$. By comparison,
$R=0.01249254604\ldots$. In the first case the deficit from this cell
alone is $wS-R=0.08535509363\ldots$ units, or $(wS-R)/135$ in normalized
units. The corresponding lower guarantee for uncovered density from the
fixed reserve accounting remains zero. Exact fractions are in the
[replay](replay.json). A theorem closing the ledger would have to reduce
earlier charges, exclude the aligned histories by proving a bound on
their live mass, or change the comparison. Equation (3) is an obstruction
for this fixed law. The source's all-cap figure concerns the original
functional only.

## 5. A bound for the full inventory under ordinary uniform measure

Return to uniform measure. Allow **every** divisor ending at 29, at most
one class for each divisor, with arbitrary residues at every coordinate.
Assume the entire period uses only $3,5,P,29$ and the exponents are
finite. We may enlarge the old period to have at least $3^3$ and $5$
by repeating residues in a longer period. Write $E_3,E_5,h_i$ for these
heights. Give the old box ordinary uniform measure conditional on $A$.
For any old survivor set $U$, let $s=\Pr(U\mid A)$ in that measure.
The new coordinate starts uniformly and independently of the old ones.

Set

$$
 F=\left(\sum_{j=0}^{E_3}3^{-\max(j-3,0)}\right)
   \left(\sum_{j=0}^{E_5}5^{-\max(j-1,0)}\right)
   \prod_i\left(\sum_{d=0}^{h_i}p_i^{-d}\right),\qquad b=8t_H.
$$

**Proposition 3.** The fraction of all old histories on $A$ whose
entire fiber is blocked is at most $t_H(F-8)/(1-b)$. The ordinary
uncovered density conditional on $A$, after all old and new deletions, is
at least

$$
 \max\{0,(1-b)s-t_H(F-8)\}
 \ \ge\ \frac57\left(s-\frac{348359}{819200}\right)_+ .
 \tag{4}
$$

**Proof.** For each $a$, the eight moduli $29^a g$, $g\mid135$, contribute
at most $b$ across all depths together, pointwise on $A$. For every
other class let its cost be $29^{-a}$ times its old compatibility
indicator. Write $W$ for the sum of these other costs. An old anchor
prefix of depth $j$ at 3 has probability at most
$3^{-\max(j-3,0)}$ on $A$. The corresponding bound at 5 is
$5^{-\max(j-1,0)}$ and each other prefix has probability $p_i^{-d}$.
The coordinates are independent on the whole cell. Summing over
exponent vectors gives $\mathbb E(W\mid A)\le t_H(F-8)$, counting
missing classes as zero. A full fiber requires $W\ge1-b$. Markov's
inequality gives the first assertion. On $U$ the good fraction is at
least $1-b-W$. Integrating over $U$ and using $W\ge0$ proves the
finite density bound, without factoring any probabilities on $U$.

Finally $t_H\le1/28$ and
$F\le(9/2)(9/4)\prod_i p_i/(p_i-1)=(81/8)(676039/414720)$.
Thus $1-b\ge5/7$ and $(F_\infty-8)/20=348359/819200$, giving (4).
Multiply by $1/135$ for the contribution of this cell to ordinary
unconditional density. Other anchor cells may contribute as well. $\square$

The actual old survival fraction $s$ at this cell is unknown. Positivity
from (4) requires $s>348359/819200$ with the uniform tail estimates, or
a smaller threshold justified from finite heights or old projection
data. This identifies an old-history statistic to bound. Neither the
old scalar reserve nor the auxiliary atom $w$ supplies it.
