"""The reference documentation generated from the code is up to date (permissions, KPIs, API catalogue)."""
import subprocess
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]


def test_generated_reference_docs_are_current():
    r = subprocess.run([sys.executable, "tools/docs_reference.py", "--check"], cwd=BACKEND, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
