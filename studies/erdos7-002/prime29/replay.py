"""Regenerate the witness, run the independent checker and exercise corrupt inputs."""

import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
CHECK = [sys.executable, "-I", str(HERE / "check.py")]


def controls(cert, source):
    rejections = {}
    with TemporaryDirectory() as temp:
        witness = Path(temp) / "witness.json"
        ledger = Path(temp) / "source.json"

        def try_edit(name, path, value, expected, edit_source=False):
            changed = deepcopy(source if edit_source else cert)
            item = changed
            for k in path[:-1]:
                item = item[k]
            item[path[-1]] = value
            witness.write_text(json.dumps(cert if edit_source else changed))
            ledger.write_text(json.dumps(changed if edit_source else source))
            result = subprocess.run([*CHECK, str(witness), "--source", str(ledger)],
                                    capture_output=True, text=True)
            if result.returncode != 1 or result.stderr.strip() != f"REJECT: {expected}":
                raise ValueError(f"{name} gave unexpected output {result.stderr!r}")
            rejections[name] = expected

        row = cert["palettes"]["100000"]
        try_edit("repeated digit", ["palettes", "100000", 0], row[1], "invalid palette")
        try_edit("overlap at low load", ["palettes", "100000", 0], 1, "collision at low load")
        pair = cert["palettes"]["110000"]
        redundant = next(k for k in range(1, 28) if k not in pair)
        try_edit("missing digit at threshold", ["palettes", "110000", pair.index(28)], redundant,
                 "uncovered digit in a saturated profile")
        try_edit("cross-depth collision", ["continuation_digit"], 1,
                 "nested collision with continuation digit")
        try_edit("missing anchor modulus", ["anchor_divisors", 7], 45, "anchor divisor inventory")
        try_edit("default mixed zero class", ["default_digits", 0], 0, "mixed class has a zero digit")
        try_edit("false auxiliary loss", ["claims", "weighted_auxiliary_h3"], "1/231",
                 "wrong quantitative claim")
        try_edit("altered source reserve margin", ["remaining"], "1/10", "source margin", True)

        # A permutation of two mixed anchor labels still proves the theorem.
        alternative = deepcopy(cert)
        base = alternative["palettes"]["000000"]
        base[1], base[2] = base[2], base[1]
        witness.write_text(json.dumps(alternative))
        subprocess.run([*CHECK, str(witness)], stdout=subprocess.DEVNULL, check=True)
    return rejections


def replay():
    witness = (HERE / "certificate.json").read_bytes()
    source = (HERE / "source_replay.json").read_bytes()
    if subprocess.check_output([sys.executable, "-I", str(HERE / "generate.py")]) != witness:
        raise ValueError("Regenerated certificate differs from the saved bytes")
    return {"status": "PASS", "certificate_sha256": sha256(witness).hexdigest(),
            "source_receipt_sha256": sha256(source).hexdigest(),
            "regenerated_certificate_identical": True,
            "independent_checks": json.loads(subprocess.check_output(CHECK)),
            "rejected_controls": controls(json.loads(witness), json.loads(source)),
            "accepted_permutation_of_two_mixed_labels": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="write the deterministic report to stdout")
    args = parser.parse_args()
    report = (json.dumps(replay(), indent=2) + "\n").encode()
    if args.emit:
        sys.stdout.buffer.write(report)
    elif report != (HERE / "replay.json").read_bytes():
        sys.exit("Computed replay differs from the recorded report")
    else:
        print("PASS: stage-29 certificate, independent CRT counts, controls and saved report agree")
