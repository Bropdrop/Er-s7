"""Regenerate study 002 and challenge its checker. Run from any directory."""

import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
CERTIFICATE = ROOT / "certificate.json"
CHECKER = ROOT / "check_certificate.py"


def compare_saved_baseline():
    """Compare the recorded replays without running the imported search again."""
    imported = ROOT.parent / "erdos7-001/results/checkpoint_replay.json"
    observed = ROOT / "results/baseline_replay.json"
    reports = [json.loads(path.read_bytes()) for path in (imported, observed)]
    versions = [report.pop("python_version") for report in reports]
    for report in reports:
        for language in ("python_runs", "cpp_runs"):
            for run in report["coverage_945"][language]:
                del run["elapsed_seconds"]
    if reports[0] != reports[1] or reports[1]["status"] != "PASS":
        raise ValueError("archived and reproduced baseline outputs disagree")
    return {"mathematical_outputs_match": True,
            "archived_python": versions[0], "replay_python": versions[1],
            "ignored_elapsed_fields": 4}


def negative_controls(cert, directory):
    rows = cert["rows"]
    cases = [
        ("missing assignment", ("rows",), rows[:-1], "missing or repeated"),
        ("triangle", ("rows", 0, "forest_edges"), [[15, 21], [15, 33], [21, 33]],
         "cycle fails pointwise"),
        ("incompatible labels", ("rows", 7, "forest_edges"), [[15, 21]],
         "incompatible edge"),
        ("suboptimal forest", ("rows", 7, "forest_edges"), [[21, 33]],
         "suboptimal forest"),
        ("wrong nonminimal endpoint", ("rows", 0, "partition_excess", 0), "432/15015",
         "incorrect endpoint count"),
        ("inflated sharp constant", ("partition_minimum",), "11/1001",
         "incorrect partition minimum"),
        ("wrong finite example", ("sharpness_witness", "finite_examples", 1, "excess"),
         "10/1001", "incorrect finite witness"),
        ("understated mixed capacity", ("density", "mixed_sum_upper"), "565/495",
         "wrong sum of mixed caps"),
    ]
    rejections = {}
    path = directory / "mutated.json"
    for name, keys, replacement, reason in cases:
        altered = deepcopy(cert)
        node = altered
        for key in keys[:-1]:
            node = node[key]
        node[keys[-1]] = replacement
        path.write_text(json.dumps(altered), encoding="utf-8")
        run = subprocess.run([sys.executable, CHECKER, path],
                             text=True, capture_output=True)
        if run.returncode != 1 or not run.stderr.startswith("INVALID ") or reason not in run.stderr:
            raise ValueError(f"negative control {name!r} failed: {run.stderr.strip()}")
        rejections[name] = run.stderr.strip()
    return rejections


def replay():
    baseline = compare_saved_baseline()
    saved = CERTIFICATE.read_bytes()
    generated = subprocess.check_output([sys.executable, ROOT / "generate_certificate.py"])
    if generated != saved:
        raise ValueError("regenerated certificate differs from the checked-in bytes")
    checked = json.loads(subprocess.check_output([sys.executable, CHECKER, CERTIFICATE]))
    if checked["status"] != "PASS":
        raise ValueError("independent checker did not pass")
    with tempfile.TemporaryDirectory(prefix="erdos7_002_") as temporary:
        rejections = negative_controls(json.loads(saved), Path(temporary))
    return {
        "status": "PASS",
        "saved_baseline_comparison": baseline,
        "regenerated_bytes_identical": True,
        "certificate_sha256": sha256(saved).hexdigest(),
        "independent_checker": checked,
        "rejected_controls": rejections,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="also save the JSON replay report")
    args = parser.parse_args()
    result = json.dumps(replay(), indent=2) + "\n"
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    print(result, end="")
