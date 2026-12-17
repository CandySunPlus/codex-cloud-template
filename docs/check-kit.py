"""Check project files without installing or starting any skill."""
from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
locked = json.loads((root/'skills-lock.json').read_text())['skills']
required = 'wayfinder grilling domain-modeling ask-matt grill-with-docs to-spec to-tickets implement-spec tdd code-review setup-matt-pocock-skills'.split()
missing = [name for name in sorted(set(required) | set(locked)) if not (root/'.agents/skills'/name/'SKILL.md').is_file()]
missing += [name for name in ['AGENTS.md','docs/lead-workflow.md','docs/agents/issue-tracker.md','docs/agents/triage-labels.md','docs/agents/domain.md','docs/status-template.md'] if not (root/name).is_file()]
if missing:
    raise SystemExit('Missing: '+', '.join(missing))
print(f'{len(locked)} locked skill files and workflow documents found. Native discovery not tested.')
