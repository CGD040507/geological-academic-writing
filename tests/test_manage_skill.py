"""运行方式：python -B -m unittest discover -s tests -v"""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import manage_skill as m


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.src = root / "checkout"
        self.base = root / "home" / ".agents" / "skills"
        for name in m.REQUIRED:
            path = self.src / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((Path(__file__).resolve().parents[1] / name).read_bytes())

    def test_real_package_roundtrip(self):
        original = Path(__file__).resolve().parents[1]
        target, backup = m.install(original, self.base)
        self.assertIsNone(backup)
        paths = {p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file()}
        self.assertEqual(paths, set(m.REQUIRED))
        for name in paths:
            self.assertEqual((target / name).read_bytes(), (original / name).read_bytes())

    def test_missing_playbook_section(self):
        path = self.src / "references/manuscript-playbook.md"
        path.write_text(path.read_text(encoding="utf-8").replace("### 1.2 ", "### 1.9 "), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "section 1.2"):
            m.validate(self.src)

    def test_playbook_table_separator_with_spaces(self):
        path = self.src / "references/manuscript-playbook.md"
        body = path.read_text(encoding="utf-8")
        patched = body.replace("|---|---|---|", "| --- | --- | --- |", 1)
        path.write_text(patched, encoding="utf-8")
        self.assertEqual(m.validate(self.src), len(m.REQUIRED))

    def test_duplicate_question(self):
        path = self.src / "tests/writing-evals.md"
        path.write_text(path.read_text(encoding="utf-8").replace("| E22 ", "| E21 "), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate"):
            m.validate(self.src)

    def test_missing_v15(self):
        path = self.src / "references/validation-and-examples.md"
        path.write_text(path.read_text(encoding="utf-8").split("## 8. V15")[0], encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "V15"):
            m.validate(self.src)

    def test_broken_link_prevents_update(self):
        target, _ = m.install(self.src, self.base)
        with (self.src / "README.md").open("a", encoding="utf-8") as stream:
            stream.write("\n[figure](assets/missing.svg)\n")
        with self.assertRaisesRegex(ValueError, "Missing local link"):
            m.install(self.src, self.base, update=True)
        self.assertEqual(m.validate(target), len(m.REQUIRED))

    def test_wrong_eval_version(self):
        path = self.src / "tests/writing-evals.md"
        path.write_text(path.read_text(encoding="utf-8").replace("v" + m.VERSION, "v0.1"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "title version"):
            m.validate(self.src)

    def test_wrong_skill_heading_version(self):
        path = self.src / "SKILL.md"
        path.write_text(path.read_text(encoding="utf-8").replace(f"# GRAWS v{m.VERSION}", "# GRAWS v0.1"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Wrong title version: SKILL.md"):
            m.validate(self.src)

    def test_empty_ui_prompt(self):
        path = self.src / "agents/openai.yaml"
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.startswith("  default_prompt:")]
        lines.append('  default_prompt: ""')
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "UI metadata"):
            m.validate(self.src)

    def test_malformed_figure(self):
        (self.src / "tests/e03-section.svg").write_text("<svg>", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Invalid SVG"):
            m.validate(self.src)

    def test_valid_package(self):
        self.assertEqual(m.validate(self.src), len(m.REQUIRED))

    def test_missing_file(self):
        (self.src / "references/chinese-geological-prose.md").unlink()
        with self.assertRaises(ValueError):
            m.validate(self.src)

    def test_wrong_name(self):
        p = self.src / "SKILL.md"
        p.write_text(p.read_text(encoding="utf-8").replace(m.NAME, "wrong-name"), encoding="utf-8")
        with self.assertRaises(ValueError):
            m.validate(self.src)

    def test_install_and_no_overwrite(self):
        (self.src / "private.pdf").write_text("never copy this", encoding="utf-8")
        target, backup = m.install(self.src, self.base)
        self.assertIsNone(backup)
        self.assertEqual(target.name, m.NAME)
        self.assertFalse((target / "private.pdf").exists())
        self.assertEqual(m.validate(target), len(m.REQUIRED))
        with self.assertRaises(FileExistsError):
            m.install(self.src, self.base)

    def test_update_preserves_old_files(self):
        target, _ = m.install(self.src, self.base)
        (target / "local-notes.txt").write_text("keep", encoding="utf-8")
        new, backup = m.install(self.src, self.base, update=True)
        self.assertEqual(new, target)
        self.assertEqual((backup / "local-notes.txt").read_text(encoding="utf-8"), "keep")
        self.assertFalse((new / "local-notes.txt").exists())
        self.assertTrue(backup.parent.samefile(self.base.parent / "skill-backups"))

    def test_invalid_update_keeps_original(self):
        target, _ = m.install(self.src, self.base)
        (self.src / "references/chinese-geological-prose.md").unlink()
        with self.assertRaises(ValueError):
            m.install(self.src, self.base, update=True)
        self.assertEqual(m.validate(target), len(m.REQUIRED))

    def test_failed_rename_restores_original(self):
        target, _ = m.install(self.src, self.base)
        original_rename = Path.rename
        def fail_stage(path, dest):
            if path.parent.name.startswith("graws-stage-"):
                raise OSError("simulated failure")
            return original_rename(path, dest)
        with patch.object(Path, "rename", fail_stage), self.assertRaises(OSError):
            m.install(self.src, self.base, update=True)
        self.assertEqual(m.validate(target), len(m.REQUIRED))

    def test_same_source_rejected(self):
        target, _ = m.install(self.src, self.base)
        with self.assertRaises(ValueError):
            m.install(target, self.base, update=True)


if __name__ == "__main__":
    unittest.main()
