"""Regenerates the parts of the reference documentation that come from the code.

    python tools/docs_reference.py           # rewrite the generated blocks (from backend/)
    python tools/docs_reference.py --check   # exit 1 if a block is out of date (run by the test suite)

A generated block sits between `<!-- generated:NAME -->` and `<!-- /generated:NAME -->` in a Markdown file;
everything outside the markers is written by hand.
"""
from __future__ import annotations

import os
import re
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
DOCS = BACKEND.parent / "docs" / "reference"
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("BI_DATA_DIR", tempfile.mkdtemp(prefix="bi-docs-"))


def permissions() -> str:
    from app.services.security import PERMISSIONS, ROLE_PERMISSIONS, ROLES

    names = {"ADMIN": "Admin", "ENGINEER": "Engineer", "TECHNICIAN": "Technician", "QSSE": "QSSE", "VIEWER": "Viewer"}
    out = ["| Permission | What it allows | " + " | ".join(names[r] for r in ROLES) + " |",
           "|---|---|" + "|".join([":-:"] * len(ROLES)) + "|"]
    for p, d in PERMISSIONS.items():
        out.append(f"| `{p}` | {d} | " + " | ".join("✓" if p in ROLE_PERMISSIONS[r] else "—" for r in ROLES) + " |")
    return "\n".join(out)


def kpis() -> str:
    from app.routers.masterdata import kpi_direction
    from app.services.kpis import KPI_DEFS

    out = ["| # | Indicator | Unit | Calculation | Better when |", "|---|---|---|---|---|"]
    for i, k in enumerate(KPI_DEFS, 1):
        f = k.formula.replace("{per_batch}", "*tests in the plan for each batch*").replace("{per_blast}", "*tests in the plan for each blast*")
        out.append(f"| {i} | **{k.name}** (`{k.key}`) | {k.unit} | {f} | {'Higher' if kpi_direction(k.key) == 'HIGHER' else 'Lower'} |")
    return "\n".join(out)


def api() -> str:
    from app.main import app

    groups: dict[str, list] = defaultdict(list)
    for path, ops in app.openapi()["paths"].items():
        for method, op in ops.items():
            tag = (op.get("tags") or ["System"])[0]
            desc = (op.get("description") or "").strip().split("\n")[0] or op.get("summary", "")
            groups[tag].append((path, method.upper(), desc.replace("|", "/")))
    order = {"GET": 0, "POST": 1, "PUT": 2, "PATCH": 3, "DELETE": 4}
    out = []
    for tag, rows in groups.items():
        out += [f"### {tag}", "", "| Method | Path | Description |", "|---|---|---|"]
        out += [f"| `{m}` | `{p}` | {d} |" for p, m, d in sorted(rows, key=lambda r: (r[0], order.get(r[1], 9)))]
        out.append("")
    return "\n".join(out).rstrip()


BLOCKS = {"permissions.md": ("permissions", permissions), "kpis.md": ("kpis", kpis), "api.md": ("api", api)}


def main(argv: list[str]) -> int:
    check = "--check" in argv
    stale = []
    for fname, (name, fn) in BLOCKS.items():
        path = DOCS / fname
        text = path.read_text(encoding="utf-8")
        pat = re.compile(rf"(<!-- generated:{name} -->\n)(.*?)(\n<!-- /generated:{name} -->)", re.S)
        if not pat.search(text):
            print(f"{path}: markers for '{name}' not found")
            return 2
        new = pat.sub(lambda m: m.group(1) + fn() + m.group(3), text)
        if new != text:
            stale.append(fname)
            if not check:
                path.write_text(new, encoding="utf-8")
    if check and stale:
        print("Out of date (run python tools/docs_reference.py): " + ", ".join(stale))
        return 1
    print(("Checked" if check else "Written") + ": " + ", ".join(BLOCKS) + ("" if not stale else f" — changed: {', '.join(stale)}"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
