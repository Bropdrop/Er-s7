# Codex research task: ERDOS7-002

Continue the Erdős #7 investigation in **Bropdrop/Er-s7**. Carry out the bounded research task below and leave a reproducible checkpoint. A plan alone is not the deliverable.

Erdős #7 asks whether finitely many congruence classes with pairwise distinct odd moduli greater than one can cover every integer. The imported study does not solve it. This task develops a local bound and its proof; a successful benchmark is method development, not automatically a new result at the general research frontier.

## 1. Establish the baseline

The original checkpoint is preserved byte-for-byte in `studies/erdos7-001`. Its source is **Bropdrop/AI-Discovery**, commit `e270cf6cf1d8c09daf014146f9306370e17b9075`, branch `research/erdos7-001`. That hash identifies the source repository, not a commit to check out in this dedicated repository.

Create or resume branch `research/erdos7-002` here. Put new work in `studies/erdos7-002`; preserve the imported study. Record this repository's starting commit and the imported manifest digest.

Verify `studies/erdos7-001/MANIFEST.sha256` from its own directory, then run the baseline replay once:

```bash
cd studies/erdos7-001
sha256sum -c MANIFEST.sha256
cd ../..
PYTHONDONTWRITEBYTECODE=1 python3 studies/erdos7-001/verify_all.py --output studies/erdos7-002/results/baseline_replay.json
```

The replay requires Python 3.10+ and a C++17 compiler. Record actual versions and results. If reproduction fails, identify the concrete cause and preserve the failure; do not silently repair the archived files or report an incomplete run as passing. Repeat baseline checks only to resolve a specific discrepancy.

Read the imported `README.md`, `computation/JOINT_CRT_CONSTRAINT.md`, `theory/shearer_bound.md`, `theory/theorem.md`, and both literature notes before relying on their claims.

## 2. Preserve the probability model

Use the explicit prime block **P={3,5,7,11,13}**. State the hypothesis that its product divides the odd period L. Moduli may contain arbitrary finite prime-power exponents; a fixed exponent cutoff is not the intended theorem.

Distinguish the local lemma from a full density estimate: the local overlap
constraint may allow other prime factors in L, but evaluate the complete
mixed-event union bound first for periods whose prime support is exactly P.
Any conclusion for periods with additional primes must account for their
additional mixed classes explicitly.

Use exactly this total prime support for the first density comparison. An extension allowing additional primes must account for their remaining events.

Audit the normalization: complete the family to one class for every nontrivial divisor of L, translate the prime classes to zero by CRT, and replace mixed classes already contained in a retained zero prime class by coprime residues. Completion and replacement enlarge coverage; translation preserves density and whether coverage is complete. Explain why a noncoverage bound for the resulting family transfers to the original one.

Start with uniform measure on Z/LZ. Condition only on avoiding all pure prime-power classes. The survivor set R is a product of prime-coordinate survivor sets, so those coordinates remain independent. Every nonzero residue modulo p has conditional mass at least 1/p; retain the shared-loss proof controlling numerator and denominator together.

Do not carry these marginal bounds into further mixed-event conditioning or a distorted measure without proving the necessary replacement statement.

## 3. Investigate one joint-overlap calculation

Begin with the classes modulo **15,21,33,39**. Each selects one of the two nonzero residues modulo 3. When two classes modulo 3q and 3r choose the same residue modulo 3, their intersection under the preceding conditional measure has probability at least **1/(3qr)**.

The previous three-class argument guarantees one overlap of at least 1/231. Determine what the four-class residue partition forces jointly. Define the admissible assignments and the relaxation being optimized before implementing it.

Use a fixed forest selected from the residue assignment, or another fully proved partition inequality, to combine deductions. Prove the pointwise union inequality and handle triple and higher intersections explicitly. A forest must not be chosen from the random sample and then treated as fixed when taking expectations. Subtracting every pair intersection without a valid inequality is insufficient.

Optimize the guaranteed deduction over every admissible residue assignment using exact arithmetic. Preserve which congruence class supplies each event and overlap. Expand the selected class family only after obtaining a complete, reviewable result for this block.

Prove uniformity over all finite exponent heights using geometric tails or another explicit bound. Finite enumeration of residue labels can certify the local optimization; it does not by itself discharge this uniformity obligation.

## 4. Success test and mathematical limits

A satisfactory checkpoint establishes either:

* A complete proof of a uniform local overlap deduction **strictly stronger than 1/231**, under the stated prime-block and measure hypotheses, with an independently checkable exact certificate; or
* An exact optimum or obstruction certificate for a clearly defined relaxation, showing precisely why that proposed method cannot achieve its target.

Insert the proved deduction into the union bound it actually supports. Report the resulting rational uncovered-density bound, or the exact remaining deficit if it is nonpositive. A stronger local deduction can be useful even when it does not prove noncoverage for the target family.

Do not add an overlap credit to a Shearer estimate without proving a valid combined inequality. Preserve all induced-subset positivity requirements. Treat floating-point MILP output as exploratory; mathematical conclusions require exact witnesses, checked certificates, or ordinary proofs.

Do not extrapolate the period-945 result to arbitrary periods. Do not use a fixed finite collection of even-base repunit supports as a guaranteed uncovered-point detector: the checkpoint supplies a rigorous barrier to that strategy.

## 5. Attribution, proof status, and continuity

Use the literature notes as a source map. Distinguish established publications, author-reported preprints, independently reproduced computations, and newly checked deductions. Verify sources before claiming novelty. Reproducing bounded-prime exclusions below the documented frontier is a benchmark, not a new rank theorem. Attribute the Sun multiplicity result, Filaseta–Harvey sparse-covering precedent, and earlier finite-period work where relevant.

Do not label a result Lean-verified without an actual build, theorem/definition inspection, axiom audit, and recorded replay. If formalization is unavailable or incomplete, state that plainly while completing the ordinary proof and exact checks.

Maintain `studies/erdos7-002/PROGRESS.md` as work proceeds: completed attempts, failed approaches, exact inputs, verified conclusions, remaining gap, and the **next executable command**. Commit reviewable milestones on the research branch so another session can resume without reconstructing the reasoning.

Deliver `RESULT.md`, the full proof, generation code, an independent certificate checker, certificate data, replay results, and a recorded review identifying scope and possible failure points. Finish with a precise unresolved statement. Continue through implementation, checking, and documentation; do not stop after proposing the experiment.
