"""Local GRAWS v1.5 installer and package validator; Python 3.9+, stdlib only."""
import argparse
from pathlib import Path
import re
import shutil
import sys
import tempfile
from uuid import uuid4

NAME = "geological-academic-writing"
VERSION = "1.5"
REQUIRED = (
    "SKILL.md", "README.md", "CHANGELOG.md", "INSTALL.md", "agents/openai.yaml",
    "scripts/manage_skill.py", "tests/test_manage_skill.py", "tests/writing-evals.md",
    "references/chinese-core-writing-corpus-2019-2026.md",
    "references/chinese-geological-prose.md",
    "references/corpus-study-1996-2021-tectonics.md",
    "references/corpus-study-2021-2025-dynamics.md",
    "references/corpus-study-2025-2026.md",
    "references/discipline-protocols.md",
    "references/dynamics-and-integrated-petroleum-protocol.md",
    "references/fault-tectonics-petroleum-protocol.md",
    "references/manuscript-playbook.md", "references/source-mapping.md",
    "references/validation-and-examples.md", "references/writing-toolkit.md",
)


def checked_file(root, relative):
    path = root / relative
    if any(p.is_symlink() for p in [path, *path.parents] if p != root and root in p.parents):
        raise ValueError(f"Symlink in package path: {relative}")
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty file: {relative}")
    return path


def validate(root):
    """Check this package's fixed metadata format and inventory, not general YAML."""
    root = Path(root).resolve()
    content = {p: checked_file(root, p).read_text(encoding="utf-8") for p in REQUIRED}
    skill = content["SKILL.md"]
    if not skill.startswith("---\n") or "\n---\n" not in skill[4:]:
        raise ValueError("Missing SKILL.md front matter")
    front = skill.split("\n---\n", 1)[0]
    name = re.findall(r"^name: ([a-z0-9-]+)$", front, re.M)
    desc = re.findall(r"^description: (.+)$", front, re.M)
    if name != [NAME] or len(desc) != 1 or not 1 <= len(desc[0].strip()) <= 1024:
        raise ValueError("Invalid name or description")
    if f'  version: "{VERSION}"' not in front.splitlines():
        raise ValueError("Unexpected package version")
    references = set(re.findall(r"`(references/[^`]+\.md)`", skill))
    if not references.issubset(REQUIRED):
        raise ValueError(f"Unknown reference: {sorted(references - set(REQUIRED))}")
    if set(p for p in REQUIRED if p.startswith("references/")) - references:
        raise ValueError("SKILL.md does not index every reference")
    ui = content["agents/openai.yaml"]
    if f'  display_name: "GRAWS v{VERSION}"' not in ui.splitlines() or f"${NAME}" not in ui:
        raise ValueError("UI metadata does not match the skill")
    return len(content)


def install(source, base, update=False):
    """Copy only package files; preserve an entire previous install on update."""
    source, base = Path(source).resolve(), Path(base).resolve()
    target = base / NAME
    if target.is_symlink() or source == target.resolve() or target.resolve() in source.parents or source in target.resolve().parents:
        raise ValueError("Use a separate source checkout; destination must not be a symlink")
    validate(source)
    if target.exists() and (not target.is_dir() or not (target / "SKILL.md").is_file()):
        raise ValueError(f"Destination is not a skill directory: {target}")
    if target.exists() and not update:
        raise FileExistsError(f"Already installed: {target}; use --update to back it up")
    if update and not target.exists():
        raise FileNotFoundError(f"No existing installation: {target}")
    base.mkdir(parents=True, exist_ok=True)
    backups = base.parent / "skill-backups"
    if backups.is_symlink():
        raise ValueError("Backup directory must not be a symlink")
    backup = None
    with tempfile.TemporaryDirectory(prefix="graws-stage-", dir=base.parent) as tmp:
        stage = Path(tmp) / NAME
        for relative in REQUIRED:
            dest = stage / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(checked_file(source, relative), dest)
        validate(stage)
        if update:
            backups.mkdir(parents=True, exist_ok=True)
            backup = backups / f"{NAME}-{uuid4().hex}"
            target.rename(backup)
        try:
            stage.rename(target)
        except BaseException:
            if backup is not None and not target.exists():
                backup.rename(target)
            raise
    return target, backup


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("validate", "install"))
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--project-root", type=Path, help="Install into this project's .agents/skills; otherwise user scope")
    parser.add_argument("--update", action="store_true", help="Back up and replace an existing installation")
    args = parser.parse_args()
    try:
        if args.command == "validate":
            print(f"GRAWS v{VERSION}: {validate(args.root)} required files OK")
        else:
            base = (args.project_root or Path.home()) / ".agents" / "skills"
            target, backup = install(args.root, base, args.update)
            print(f"Installed GRAWS v{VERSION}: {target}")
            if backup:
                print(f"Previous installation preserved: {backup}")
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
