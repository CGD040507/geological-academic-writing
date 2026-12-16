"""GRAWS v1.81 本地安装与发布包契约校验脚本；仅依赖 Python 3.9+ 标准库。"""
import argparse
from pathlib import Path
import re
import shutil
import sys
import tempfile
from uuid import uuid4

NAME = "geological-academic-writing"
VERSION = "1.81"
REQUIRED = (
    "SKILL.md", "README.md", "INSTALL.md", "agents/openai.yaml",
    "scripts/manage_skill.py", "tests/test_manage_skill.py", "tests/writing-evals.md", "tests/e03-section.svg",
    "assets/outcrop-correlation.svg", "references/geological-figure-design.md",
    "references/chinese-geological-prose.md",
    "references/discipline-protocols.md",
    "references/dynamics-and-integrated-petroleum-protocol.md",
    "references/fault-tectonics-petroleum-protocol.md",
    "references/manuscript-playbook.md",
    "references/validation-and-examples.md", "references/writing-toolkit.md",
)


def checked_file(root, relative):
    """校验包内相对路径不是符号链接且文件存在非空。"""
    path = root / relative
    if any(p.is_symlink() for p in [path, *path.parents] if p != root and root in p.parents):
        raise ValueError(f"Symlink in package path: {relative}")
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty file: {relative}")
    return path


def _count_markdown_table_rows(block_text):
    """统计 Markdown 表格中表头行与数据行总数，自动剔除表头分隔行（兼容有无空格）。"""
    rows = 0
    for line in block_text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        if re.match(r"^\|[\s:|-]+\|$", stripped):
            continue
        rows += 1
    return rows


def validate_content(content):
    """校验当前发布版本的文档标题、SVG XML、本地链接、关键表格及回归编号契约。"""
    import posixpath
    from xml.etree import ElementTree

    # 校验 SKILL.md 正文一级标题版本号
    skill_body = content["SKILL.md"].split("\n---\n", 1)[1].lstrip()
    if skill_body.splitlines()[0].split()[:3] != ["#", "GRAWS", f"v{VERSION}"]:
        raise ValueError("Wrong title version: SKILL.md")

    for name in ("README.md", "INSTALL.md", "tests/writing-evals.md"):
        if content[name].splitlines()[0].split()[:3] != ["#", "GRAWS", f"v{VERSION}"]:
            raise ValueError(f"Wrong title version: {name}")

    for name, body in content.items():
        if name.endswith(".svg"):
            try:
                root = ElementTree.fromstring(body)
            except ElementTree.ParseError as exc:
                raise ValueError(f"Invalid SVG: {name}") from exc
            if root.tag != "{http://www.w3.org/2000/svg}svg":
                raise ValueError(f"Invalid SVG root: {name}")
        if not name.endswith(".md"):
            continue
        for target in re.findall(r"\]\(([^)]+)\)", body):
            target = target.partition("#")[0]
            if not target or target.startswith(("https://", "http://", "mailto:")):
                continue
            local = posixpath.join(posixpath.dirname(name), target)
            # 仅针对包内相对路径进行规范化核对。
            if posixpath.normpath(local) not in content:
                raise ValueError(f"Missing local link: {name} -> {target}")

    playbook = content["references/manuscript-playbook.md"]
    for heading, count in (("1.2", 5), ("7.1", 8)):
        block = re.search(r"^### " + re.escape(heading) + r" [^\n]+\n(.*?)(?=^#{1,3} |\Z)",
                          playbook, re.M | re.S)
        if not block or _count_markdown_table_rows(block[1]) != count + 1:
            raise ValueError(f"Missing or incomplete playbook section {heading}")

    checks = [
        ("tests/writing-evals.md", "E", 22),
        ("references/chinese-geological-prose.md", "V14-", 20),
        ("references/validation-and-examples.md", "V11-", 18),
        ("references/validation-and-examples.md", "V12-", 20),
        ("references/validation-and-examples.md", "V13-", 24),
        ("references/validation-and-examples.md", "V15-", 16),
    ]
    for name, prefix, count in checks:
        ids = re.findall(r"^\| (" + re.escape(prefix) + r"\d+)\b", content[name], re.M)
        if ids != [f"{prefix}{i:02}" for i in range(1, count + 1)]:
            raise ValueError(f"Missing, duplicate or unordered {prefix} cases: {name}")


def validate(root):
    """校验技能包固定元数据格式、文件清单及跨文件引用契约。"""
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
    short_desc = re.findall(r'^  short_description: "([^"]+)"$', ui, re.M)
    default_prompt = re.findall(r'^  default_prompt: "([^"]+)"$', ui, re.M)
    if len(short_desc) != 1 or not short_desc[0].strip() or len(default_prompt) != 1 or not default_prompt[0].strip():
        raise ValueError("UI metadata missing short_description or default_prompt")
    validate_content(content)
    return len(content)


def install(source, base, update=False):
    """仅复制白名单包文件；更新时完整备份旧安装并支持异常回滚。"""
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
