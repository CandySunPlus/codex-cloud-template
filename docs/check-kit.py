"""Verify local files offline. Native skill discovery is a separate check."""
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
docs = ["AGENTS.md", "docs/lead-workflow.md", "docs/agents/issue-tracker.md",
        "docs/agents/triage-labels.md", "docs/agents/domain.md", "docs/status-template.md"]
missing = [name for name in docs if not (root / name).is_file()]
if missing:
    raise SystemExit("Missing: " + ", ".join(missing))
try:
    runpy.run_path(str(root / "scripts/install-skills.py"))["verify"](root / ".agents")
except (OSError, ValueError, KeyError) as error:
    raise SystemExit(str(error))
