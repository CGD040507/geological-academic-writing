"""Run: python -m unittest discover -s tests -v"""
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
            path.write_text("fixture\n", encoding="utf-8")
        refs = "\n".join(f"- `{p}`" for p in m.REQUIRED if p.startswith("references/"))
        (self.src / "SKILL.md").write_text(f'---\nname: {m.NAME}\ndescription: Test fixture\nmetadata:\n  version: "{m.VERSION}"\n---\n{refs}\n', encoding="utf-8")
        (self.src / "agents/openai.yaml").write_text(f'interface:\n  display_name: "GRAWS v{m.VERSION}"\n  default_prompt: "Use ${m.NAME}"\n', encoding="utf-8")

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
