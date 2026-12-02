# The four classes modulo 15, 21, 33 and 39

## Statement

Let $\mathcal C$ be any finite family of classes with pairwise distinct odd moduli greater than one. Let $L$ be their least common multiple, or any odd common multiple, and suppose $3\cdot5\cdot7\cdot11\cdot13\mid L$. All exponents in $L$ may be arbitrary positive finite integers. Complete and normalize $\mathcal C$ as below. Give $\mathbb Z/L\mathbb Z$ uniform probability $\mathbb P$, let $R$ be the set avoiding **all** pure prime-power classes of the normalized family, and put $\mu=\mathbb P(\,\cdot\mid R)$.

For $Q=\{5,7,11,13\}$, let $A_q$ denote the **individual** class of modulus $3q$. The ordinary union bound for these four classes overcounts by

$$
D=\sum_{q\in Q}\mu(A_q)-\mu\Big(\bigcup_{q\in Q} A_q\Big).
$$

**Theorem.** Every such normalized family satisfies $D\ge 10/1001$. This is the infimum over actual finite families, already for periods supported on $P=\{3,5,7,11,13\}$. In the relaxation that credits only fixed compatible forest edges at their uniform pairwise floors, the exact minimax credit is $8/1001$. Each deduction improves the earlier isolated $1/231$. [Study 001, three-class constraint](../erdos7-001/computation/JOINT_CRT_CONSTRAINT.md)

For periods of total prime support exactly $P$, the sharp four-class deduction changes the conditional uncovered lower estimate in the scalar mixed-class union bound from $-71/495$ to $-6011/45045$. Its unconditional density guarantee, after applying nonnegativity, is zero.

## 1. Reduction and measure

1. For every missing divisor $d>1$ of $L$, add an arbitrary class modulo $d$. No modulus repeats. The covered set can only grow.
2. Write $a_p$ for the representative of the retained prime class at each $p\mid L$. The Chinese remainder theorem (CRT) gives an integer $t$ with $t\equiv a_p\bmod p$ for all these primes. Translate the entire family by $-t$. This bijects the covered sets before and after translation and preserves uniform density.
3. If a mixed class $a\bmod d$ has $\gcd(a,d)>1$, it already lies inside a retained zero class modulo a prime dividing that gcd. Replace it with any unit residue modulo $d$. Every point previously covered by the discarded class stays covered by that prime class. Perform this for every such mixed class. Higher pure powers need no replacement.

Thus the complement of the final union is contained in a translate of the original complement. Any lower bound for the final uncovered density transfers to the original family. The four individual events in the theorem refer to the normalized family.

Write $e_p=v_p(L)$. Under CRT the uniform space is a product of uniform prime-power coordinates. Removing the pure $p^a$ classes, $1\le a\le e_p$, leaves a coordinate set $R_p$ of absolute probability

$$
\alpha_p\ge 1-\sum_{a=1}^{e_p}p^{-a}\ge\frac{p-2}{p-1}>0.
$$

The simultaneous survivor set is $R=\prod_{p\mid L}R_p$. Its probability is $\prod_{p\mid L}\alpha_p$. Conditioning on this rectangle gives precisely the product of the uniform laws on the $R_p$.

Fix a nonzero residue $b\bmod p$. Measure the union of higher pure deletions inside $b$ by $x$, and inside all other nonzero residues by $y$, using absolute coordinate probabilities and counting each point once. Deletions in the zero class have already been accounted for. We have $y\ge0$ and

$$
0\le x\le T_{p,e}=\sum_{a=2}^{e}p^{-a}=\frac{1-p^{1-e}}{p(p-1)},\qquad e=e_p.
$$

The same $x$ occurs in the numerator and denominator of the conditional mass. The numerator is positive and the denominator is at most $(p-1)/p-x$. Hence

$$
\mu(x_p\equiv b\bmod p)=\frac{1/p-x}{(p-1)/p-x-y}
\ge\frac{1/p-x}{(p-1)/p-x}
\ge \beta_{p,e}:=\frac{(p-2)p^{e-1}+1}{(p-2)p^{e}+1}>\frac1p.
$$

For the second inequality, the ratio in the middle decreases with $x$ because $(p-1)/p>1/p$, and substitution of $T_{p,e}$ gives the displayed fraction. All denominators are positive by the survival bound. This includes $e=1$, when $\beta_{p,1}=1/(p-1)$, and $\beta_{p,e}\to1/p$ as $e\to\infty$.

## 2. Labels and the fixed forest

For each $q\in Q$, $A_q$ tests one label $c_q\in\{1,2\}$ at 3 and one residue $b_q\ne0\bmod q$. All 16 label maps are allowed. The $b_q$ are arbitrary and occur at four distinct private primes. Put $s=\mu(x_3\equiv1\bmod3)$ and $t_q=\mu(x_q\equiv b_q\bmod q)$. The two masses at 3 are $s$ and $1-s$, each at least $1/3$. Each $t_q\ge1/q$. Two different labels have empty intersection. Two matching labels have intersection mass equal to their common label mass times $t_qt_r$, at least $1/(3qr)$.

For each fixed assignment allow an edge between the moduli $3q,3r$ if their labels agree. Give it weight $1/(3qr)$. The forest relaxation takes the maximum weight of an acyclic subset for that assignment, then the minimum of these maxima over assignments. Choose the forest from the labels before sampling $x$.

Indeed, for any forest $F$ and any point, the active vertices $I=\{q:x\in A_q\}$ induce a forest with at most $|I|-1$ edges when $I$ is nonempty. When $I$ is empty both counts vanish. Pointwise this gives

$$
{\bf1}_{\cup_q A_q}\le\sum_q{\bf1}_{A_q}
       -\sum_{\{q,r\}\in F}{\bf1}_{A_q\cap A_r}.
$$

Taking $\mu$-expectations gives the credit. At a triple hit at most two induced edges can count, and at a quadruple hit at most three. Crediting every edge of a triangle fails the same pointwise test. This forest inequality has a published covering-system precedent. [Berger, Felzenbaum and Fraenkel, §2, lemma (1)](https://matwbn.icm.edu.pl/ksiazki/aa/aa48/aa4816.pdf)

Within each nonempty label block the graph is complete and weights are positive, so an optimal forest can be taken spanning and connected there. Root a tree at its smallest private prime $m$. Each other vertex $q$ contributes its parent edge, worth at most $1/(3qm)$. The star centered at $m$ attains all these bounds simultaneously. Empty and singleton blocks contribute zero. The table below evaluates this optimum.

## 3. Exact partition identity

Let $B_a=\{q:c_q=a\}$ for $a=1,2$. If $N=\sum_q{\bf1}_{A_q}$ then the excess at a point is $N-{\bf1}_{N>0}=(N-1)_+$. On the fiber with ternary label $a$, this count uses just the private tests from $B_a$. The product law on $R$ gives the same independent private tests on either fiber, since the label uses only the 3-coordinate. A fiber with no tests has zero excess.

For a block $B$ define

$$
H(B;t)=\sum_{q\in B}t_q-1+\prod_{q\in B}(1-t_q).
$$

The product is the probability of no private hit. Partitioning the pointwise excess by the two labels and taking expectations gives exactly

$$
D=s H(B_1;t)+(1-s)H(B_2;t).
$$

This counts a point with three hits twice and a point with four hits three times. In a three-element block the product expansion gives the three pair products **less** the triple product.

Minimize over $t_q\in[1/q,1]$, $s\in[1/3,2/3]$ and all label assignments. This domain contains all actual marginals from §1. Increasing $t_q$ by $u\ge0$ changes its block value by $u(1-\prod_{r\in B\setminus\{q\}}(1-t_r))\ge0$. Thus each $t_q$ can be set to $1/q$ for the minimum. The remaining expression is affine in $s$, so its minimum is at an endpoint. This argument deals with the entire continuous domain. The certificate enumerates only the remaining label and endpoint choices.

In the table, the digits follow modulus order $15,21,33,39$. All three numerical columns are numerators over $15015=3\cdot5\cdot7\cdot11\cdot13$. Swapping labels exchanges the last two columns and preserves the forest value. The machine certificate includes both labelings in every case.

| Labels | Maximum forest | $D$ at $s=1/3$ | $D$ at $s=2/3$ |
|---|---:|---:|---:|
| 1111 | 311 | 431 | 862 |
| 1112 | 234 | 286 | 572 |
| 1121 | 220 | 264 | 528 |
| 1122 | 178 | 213 | 321 |
| 1211 | 168 | 196 | 392 |
| 1212 | 146 | 201 | 237 |
| 1221 | 142 | 207 | 219 |
| 1222 | 120 | 300 | 150 |

Both minima isolate modulus 15. The forest uses edges $(21,33)$ and $(21,39)$, worth $1/231+1/273=8/1001$. For the partition minimum, the triple receives mass $1/3$. Its contribution is

$$
\frac13\left(\frac1{7\cdot11}+\frac1{7\cdot13}
+\frac1{11\cdot13}-\frac1{7\cdot11\cdot13}\right)
=\frac{10}{1001}.
$$

The improvement over $1/231$ is $17/3003$. These are alternative deductions for the same excess.

## 4. A limiting family of actual congruences

Take $L_h=15015^h$ for each integer $h\ge1$. Use $0\bmod p$ for every prime class. For $2\le a\le h$ use $1+p^{a-1}\bmod p^a$. These higher classes lie in $1\bmod p$. If $a'>a$, the residue at $a'$ reduces to $1\bmod p^a$, different from $1+p^{a-1}\bmod p^a$. The higher classes are disjoint, so in §1 we have $x=T_{p,h}$ and $y=0$ for the chosen residue. Its mass is exactly $\beta_{p,h}$.

Choose $11\bmod15$ and $1$ modulo each of $21,33,39$. Give every other mixed divisor of $L_h$ the residue $1$. This specifies one class per nontrivial divisor, all normalized. The ternary label 1 carries the triple and label 2 the singleton. The excess is

$$
D_h=\beta_{3,h}\ H(\{7,11,13\};(\beta_{q,h})_q).
$$

The finite marginal formula and continuity of this polynomial give $D_h\to10/1001$. Together with §3 this proves sharpness for the four individual classes. Every finite instance in fact has strict inequality because a block with at least two tests has positive weight, and its $H$ strictly increases in each private mass when another private mass is positive. A larger constant would fail at some finite height. The value of $D_h$ is independent of the choices at every other mixed divisor. Their hits still contribute to the complete union.

## 5. Transfer to the complete union

Now require that the **total** prime support of $L$ be exactly $P$. On $R$, only mixed classes can cover a point. Let $M$ count hits from all individual mixed classes. Since $M\ge N$, pointwise $(M-1)_+\ge(N-1)_+$. Consequently

$$
\mu(\text{some mixed hit})=\sum_{d\ {\rm mixed}}\mu(C_d)-\mathbb E_\mu[(M-1)_+]
\le\sum_{d\ {\rm mixed}}\mu(C_d)-10/1001,
$$

where $C_d$ denotes the class with full modulus $d$, in particular $C_{3q}=A_q$. Equivalently one can group by exact prime support first, since the four selected moduli belong to four distinct groups. The number of active groups also dominates $N$ pointwise.

For a mixed modulus of support $S$ with exponents $a_p\ge1$, each coordinate cell has original mass $p^{-a_p}$. Its intersection with $R_p$ has at most this mass, so the mixed event has probability at most $\prod_{p\in S}\frac{p^{-a_p}}{\alpha_p}$. Each exponent vector occurs once after completion. Summing over the available exponents and using $\sum_{a\ge1}p^{-a}=1/(p-1)$ gives a cap of $\prod_{p\in S}1/(p-2)$ for the sum on that support. With $r_p=1/(p-2)$ this yields

$$
W=\sum_{\substack{S\subseteq P\\ |S|\ge2}}\prod_{p\in S}r_p
=\prod_{p\in P}(1+r_p)-1-\sum_{p\in P}r_p
=\frac{566}{495}.
$$

All 26 mixed supports are included. For any one proved credit $C$, the conditional uncovered gap from this estimate is $g=1-W+C$. The unconditional lower bound is $\mathbb P(R)\max(0,g)$ or, using only the uniform survival floor, $(33/128)\max(0,g)$.

| Credit used | Conditional gap $g$ | Uniform unconditional lower bound |
|---|---:|---:|
| None | $-71/495$ | $0$ |
| Isolated pair, $1/231$ | $-482/3465$ | $0$ |
| Fixed forest, $8/1001$ | $-6101/45045$ | $0$ |
| Exact partition, $10/1001$ | $-6011/45045$ | $0$ |

A positive uniform gap with these caps would require total credit strictly exceeding $71/495$. The missing amount to reach zero is $6011/45045$. Section 4 precludes obtaining this additional uniform credit solely by increasing the bound on $D$. A stronger comparison must also control other mixed hits or reduce the simultaneous estimates on their probabilities. The sharpness witness for $D$ gives no claim of sharpness for $W$ or for the complete union.

The local theorem allows extra primes in $L$ because the other conditioned coordinate factors integrate to one. The density calculation sums only over $P$. A larger support requires its own sum over all additional mixed supports and its own survival factor. All calculations here concern the uniform law conditioned on $R$. Further mixed-event conditioning may couple the coordinates. The imported Shearer calculation is a separate estimate with induced-subset positivity requirements.
