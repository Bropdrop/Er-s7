"""Replay Schroeder's v1.0.1 stage-29 diagnostic in a temporary directory."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile


ARCHIVE = "9e674cf1665695945dc4d6d269ec27ad1567e9c5c236c2708b451de2a2a5196c"
ROOT = Path("nine-prime-support")
DIAGNOSTIC = ROOT / "research/rank10"
REPORTS = ("fixed_cap.json", "exact_candidates.json", "all_caps/acceptance.json")


def replay(archive):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != ARCHIVE:
        raise ValueError("Expected the Zenodo v1.0.1 source archive")
    with tempfile.TemporaryDirectory() as temp, zipfile.ZipFile(archive) as package:
        for name in package.namelist():
            if name.startswith(tuple(str(ROOT / s) + "/" for s in
                                     ("checks", "research/rank10", "certificate"))):
                package.extract(name, temp)
        folder = Path(temp) / DIAGNOSTIC
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONOPTIMIZE="")
        subprocess.run([sys.executable, "-u", "run.py"], cwd=folder, env=env,
                       stdout=sys.stderr, check=True)
        cases = json.loads((folder / "all_caps/partition.json").read_text())["cases"]
        files = list(REPORTS) + [f"all_caps/{case}/acceptance.json" for case in cases]
        for name in files:
            published = package.read(str(DIAGNOSTIC / name))
            if (folder / name).read_bytes() != published:
                raise ValueError(f"Regenerated report differs from the archive: {name}")
        fixed = json.loads((folder / REPORTS[0]).read_text())
        all_caps = json.loads((folder / REPORTS[2]).read_text())
        return {
            "source": "https://doi.org/10.5281/zenodo.22759614",
            "archive_sha256": ARCHIVE,
            "command": "python3 research/rank10/run.py",
            "matched_report_count": len(files),
            "report_sha256": {name: hashlib.sha256((folder / name).read_bytes()).hexdigest()
                              for name in REPORTS},
            "node": fixed["node"], "projection": fixed["projection"], "eta": fixed["eta"],
            "reserve": fixed["reserve"], "stage_charges": fixed["stage_losses"],
            "remaining": fixed["margin"], "cell": fixed["one_cell"]["cell"],
            "weight": fixed["one_cell"]["zero_anchor_weight"],
            "hinge_at_breakpoints": fixed["one_cell"]["candidates"],
            "original_all_cap_intervals": all_caps["cap7_intervals"],
            "original_all_cap_lower_bound": all_caps["uniform_lower_bound"],
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    print(json.dumps(replay(parser.parse_args().archive), indent=2))
