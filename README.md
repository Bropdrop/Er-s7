# Er-s7 — Erdős–Selfridge odd covering research

Research on **Erdős problem #7**: can a finite collection of congruence classes
with pairwise distinct odd moduli greater than one cover every integer?

**Project status: the full problem is open.** This repository starts from a
verified research checkpoint. It contains written arguments and exact
computations, with their hypotheses, prior art, and unresolved gaps recorded.

## Start here

- [Codex task brief](CODEX_TASK.md): the next bounded research assignment.
- [E7-001 checkpoint](studies/erdos7-001/README.md): existing results and scope.
- [Joint CRT constraint](studies/erdos7-001/computation/JOINT_CRT_CONSTRAINT.md):
  the starting point for the next investigation.
- [Replay report](studies/erdos7-001/results/checkpoint_replay.json): recorded
  successful computational checks.
- [Import verification](IMPORT_VERIFICATION.json): matching source bytes and a
  successful replay from this repository's directory structure.
- [Prior-art and frontier audit](studies/erdos7-001/literature/frontier.md).

## Established checkpoint

| Result | Scope and status |
|---|---|
| Maximum coverage at period 945 is 754, leaving at least 191 residues uncovered. | Two exact integer implementations and a separate reduction review; independently reproduces an existing claimed value. |
| Any prescribed finite collection of even-base repunit sequences can be covered by distinct odd moduli with arbitrarily small reciprocal sum. | Written constructive proof; close published precedent in Filaseta–Harvey. |
| A 36-class family covers all repunits in bases 2, 4, 8, yet covers at most about 6.2564% of integers. | Independently checked periodic-orbit certificate; integer 2 is uncovered. |
| Conditional on avoiding all pure prime-power classes, some pair among normalized classes modulo 15, 21, 33 has intersection mass at least 1/231. | Written CRT proof under the original uniform product measure, with arbitrary finite exponents; the single-pair constant is sharp in a limit. |
| A restricted Shearer calculation supplies exact uncovered-density bounds. | Known-method baseline with all required positivity conditions justified. |

These results do not solve #7. The new checkpoint has not been formalized in
Lean or independently reviewed by a human mathematician. Mathematical proof
status, computational checking, and historical priority are tracked separately.

## Reproduce

Requirements: Python 3.10+ and a C++17 compiler (`g++` or `clang++`). The replay
uses standard libraries; it does not require an optimizer or third-party
Python package.

```sh
cd studies/erdos7-001
sha256sum -c MANIFEST.sha256
python verify_all.py
```

A successful replay reports `PASS`, maximum coverage 754, minimum uncovered
191, and successful rejection of the deliberately false upper bound 753.
The baseline programs must complete without a timeout. Timings can vary.

## Next research milestone

Investigate a joint overlap bound for the explicit prime block
`{3, 5, 7, 11, 13}`. Begin with the classes modulo `3q`, retain their shared
residue choices, and combine forced intersections by a justified forest or
partition inequality. The bound must remain valid for arbitrary finite
prime-power exponents under its stated measure.

The next deliverable is either a stronger proved local deduction with an
exact certificate, or a certified limit of a precisely defined relaxation.
Calculate its actual effect on the uncovered-density estimate. This prime
block is a method-development benchmark; its noncoverage is already within
the scope of broader existing work.

Use `research/erdos7-002` and `studies/erdos7-002/` for the next study, recording
proofs, code, evidence, prior art, and an up-to-date continuation log.

## Provenance

The 30 files under `studies/erdos7-001/` are a byte-for-byte import from
[Bropdrop/AI-Discovery, commit e270cf6c](https://github.com/Bropdrop/AI-Discovery/tree/e270cf6cf1d8c09daf014146f9306370e17b9075/studies/erdos7-001).

The original checkpoint manifest has SHA-256:

```text
6868ec438b241b8333fe72011d998eb30e4e9981cd5beafc021328e5d4e4ec03
```

[SOURCE.json](SOURCE.json) records the source commit and import identity. The
import preserves the original verification records; they are not represented
as new proofs or a new literature priority claim.

Prepared for Stackbleed / David Boyd's research, with ChatGPT-assisted
derivation, computation, source checking, and review.
