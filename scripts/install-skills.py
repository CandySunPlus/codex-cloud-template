"""Install the current Matt Pocock catalog in this checkout only."""
from pathlib import Path
import hashlib
import json
import os
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "mattpocock/skills"
REQUIRED = set("wayfinder grilling domain-modeling ask-matt grill-with-docs to-spec to-tickets implement-spec tdd code-review setup-matt-pocock-skills writing-for-agents".split())


def digest(folder):
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"Expected a skill directory: {folder}")
    h = hashlib.sha256()
    for path in sorted(folder.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {path}")
        if path.is_file():
            h.update(path.relative_to(folder).as_posix().encode() + b"\0")
            h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def check_name(name):
    if not re.fullmatch("[a-z0-9][a-z0-9-]*", name):
        raise ValueError(f"Invalid skill name: {name}")


def install(base, stage, sha):
    dest = base / "skills"
    state = base / "matt-skills.json"
    if state.is_symlink() or dest.is_symlink():
        raise ValueError("Unexpected symlink in .agents")
    old = json.loads(state.read_text())["hashes"] if state.exists() else {}
    entries = json.loads((stage / "skills-lock.json").read_text())["skills"]
    src = stage / ".agents/skills"
    if REQUIRED - entries.keys():
        raise ValueError(f"Missing required skills: {REQUIRED - entries.keys()}")
    hashes = {}
    for name, entry in entries.items():
        check_name(name)
        if entry["source"] != SOURCE or entry["commit"] != sha:
            raise ValueError("Upstream changed during installation. Run again.")
        if not (src / name / "SKILL.md").is_file():
            raise ValueError(f"Incomplete skill: {name}")
        hashes[name] = digest(src / name)

    dest.mkdir(exist_ok=True)
    replace = []
    for name in sorted(old.keys() | hashes.keys()):
        check_name(name)
        path = dest / name
        if path.is_symlink():
            raise ValueError(f"Unexpected link: {path}")
        current = digest(path) if path.exists() else None
        if current == hashes.get(name):
            continue
        if current and current != old.get(name):
            raise ValueError(f"Preserving local changes: {path}")
        replace.append(name)

    # Keep backups on the same filesystem until the manifest is published.
    backup = stage / "backup"
    backup.mkdir()
    moved, added = [], []
    try:
        for name in replace:
            if (dest / name).exists():
                (dest / name).rename(backup / name)
                moved.append(name)
            if name in hashes:
                (src / name).rename(dest / name)
                added.append(name)
        manifest = stage / "manifest"
        manifest.write_text(json.dumps(dict(commit=sha, hashes=hashes), indent=2) + "\n")
        manifest.replace(state)
    except BaseException:
        for name in reversed(added):
            (dest / name).rename(src / name)
        for name in reversed(moved):
            (backup / name).rename(dest / name)
        raise
    print(f"Matt Skills {sha}: {len(hashes)} installed, {len(replace)} changed")


def verify(base):
    state = base / "matt-skills.json"
    if not state.is_file():
        raise ValueError("Run python3 scripts/install-skills.py first")
    data = json.loads(state.read_text())
    hashes = data["hashes"]
    if REQUIRED - hashes.keys():
        raise ValueError("Incomplete skill set")
    for name, expected in hashes.items():
        check_name(name)
        folder = base / "skills" / name
        if not (folder / "SKILL.md").is_file() or digest(folder) != expected:
            raise ValueError(f"Missing or modified skill: {name}")
    print(f"Verified {len(hashes)} skills at {data['commit']}")
    return data["commit"]


def main():
    base = ROOT / ".agents"
    if base.is_symlink():
        raise ValueError("Expected a local .agents directory")
    base.mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(DISABLE_TELEMETRY="1", GIT_TERMINAL_PROMPT="0")
    sha = subprocess.check_output(
        ["git", "ls-remote", "--exit-code", f"https://github.com/{SOURCE}.git", "HEAD"],
        env=env, text=True, timeout=60).split()[0]
    if (base / "matt-skills.json").is_file():
        try:
            if verify(base) == sha:
                return
        except ValueError:
            pass  # Reinstall missing files. install() protects modified files.
    with tempfile.TemporaryDirectory(prefix=".matt-", dir=base) as temp:
        stage = Path(temp)
        env.setdefault("npm_config_cache", str(stage / "npm-cache"))
        subprocess.run(["npx", "--yes", "skills@1.11.0", "add", SOURCE, "--project",
                        "-a", "codex", "--skill", "*", "-y"], cwd=stage,
                       env=env, check=True, timeout=240)
        install(base, stage, sha)


if __name__ == "__main__":
    main()
