"""Stage upstream skill changes in the working tree without executing them."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "mattpocock/skills"


def digest(folder):
    # skills CLI 1.11.0, lock v2: sorted relative path, size and normalized bytes.
    h = hashlib.sha256()
    for path in sorted(folder.rglob("*"), key=lambda p: p.relative_to(folder).as_posix()):
        if path.is_symlink():
            raise ValueError(f"Unexpected link: {path}")
        if path.is_file():
            data = path.read_bytes()
            if b"\0" not in data:
                data = data.replace(b"\r\n", b"\n")
            h.update(path.relative_to(folder).as_posix().encode() + b"\0")
            h.update(str(len(data)).encode() + b"\0" + data)
    return h.hexdigest()


def refresh(root, upstream, sha):
    lock = root / "skills-lock.json"
    dest = root / ".agents/skills"
    if any(p.is_symlink() for p in (lock, dest.parent, dest, upstream / "skills", upstream / "LICENSE")):
        raise ValueError("Unexpected symlink")
    if (root / "third-party/matt-skills-LICENSE.txt").read_bytes().strip() != (upstream / "LICENSE").read_bytes().strip():
        raise ValueError("Review upstream license changes")
    state = json.loads(lock.read_text())
    if state["version"] != 2 or not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("Unsupported lock version or commit")
    skills = state["skills"]
    old = {k: v for k, v in skills.items() if v["source"] == SOURCE}
    incoming = {}
    changes = {}
    for file in sorted((upstream / "skills").rglob("SKILL.md")):
        name = file.parent.name
        if not re.fullmatch("[a-z0-9][a-z0-9-]*", name) or name in incoming:
            raise ValueError(f"Invalid or duplicate name: {name}")
        if file.is_symlink() or not re.search(rf"^name: +{name} *$", file.read_text().split("---", 2)[1], re.M):
            raise ValueError(f"Review skill metadata: {name}")
        target = dest / name
        if target.is_symlink() or (name not in old and (name in skills or target.exists())):
            raise ValueError(f"Local collision: {name}")
        if name in old and digest(target) != old[name]["computedHash"]:
            raise ValueError(f"Local edits: {name}")
        entry = dict(commit=sha, computedHash=digest(file.parent),
                     skillPath=file.relative_to(upstream).as_posix(), source=SOURCE, sourceType="github")
        incoming[name] = entry
        if any(old.get(name, {}).get(k) != v for k, v in entry.items() if k != "commit"):
            changes[name] = file.parent
    if not old or old.keys() - incoming.keys():
        raise ValueError(f"Review missing skills: {old.keys() - incoming.keys()}")
    if changes:
        for name, folder in changes.items():
            if name in old:
                shutil.rmtree(dest / name)
            shutil.copytree(folder, dest / name)
        skills.update(incoming)
        lock.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")
    print(sha, len(incoming), "skills checked. Changed:", sorted(changes))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        repo = Path(temp)
        subprocess.run(["git", "clone", "--depth=1", f"https://github.com/{SOURCE}.git", temp], check=True)
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=temp, text=True).strip()
        refresh(ROOT, repo, sha)
