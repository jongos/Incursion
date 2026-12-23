"""Isolated regression checks. Only the test's temporary files are removed."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_release import build, digest, filename, verify
from validate import ROOT, validate


class Checks(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.files = validate()
        for name, data in self.files.items():
            target = self.root / "skills" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data.replace(b"\n", b"\r\n"))
        (self.root / "docs").mkdir()
        (self.root / "downloads").mkdir()
        for name in ("docs/index.html", *map(lambda p: p.relative_to(ROOT), (ROOT / "downloads").glob("*.zip*")),
                     "README.md", "tests/behavior.md", "VERSION", "CHANGELOG.md"):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / name).read_bytes())
        self.core = self.root / "skills/incursion/SKILL.md"

    def test_portable(self):
        self.assertEqual(build(validate(self.root)), build(self.files))
        self.assertEqual(filename(self.root), filename(ROOT))

    def test_drift(self):
        (self.root / "VERSION").write_bytes(b"v9.9.9")
        self.assertRaises(ValueError, filename, self.root)

    def test_missing(self):
        (self.core.parent / "references/design.md").unlink()
        self.assertRaises(ValueError, validate, self.root)

    def test_broken_route(self):
        self.core.write_bytes(self.core.read_bytes().replace(b"design.md", b"missing.md"))
        self.assertRaises(ValueError, validate, self.root)

    def test_extra(self):
        (self.core.parent / ".env").write_bytes(b"synthetic")
        self.assertRaises(ValueError, validate, self.root)

    def test_budget(self):
        self.core.write_bytes(b"x" * 4097)
        self.assertRaisesRegex(ValueError, "Invalid size", validate, self.root)

    def test_corruption(self):
        name = filename(self.root)
        data = build(self.files)
        self.assertRaises(ValueError, verify, data, name, "wrong", self.files)
        for key in ("incursion/SKILL.md", "../outside"):
            altered = build({**self.files, key: b"altered"})
            self.assertRaises(ValueError, verify, altered, name, digest(altered, name), self.files)


if __name__ == "__main__":
    unittest.main()
