"""Isolated regression checks. Only the test's temporary files are removed."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_release import build, check_archive, digest, filename, verify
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
        archive = filename(ROOT)
        (self.root / "tests/next").mkdir(parents=True, exist_ok=True)
        for name in ("tests/next/README.md", "tests/next/behavior.md", "tests/roadmap.md",
                     "tests/next/legacy/briefs.txt", "tests/next/a/briefs.txt", "tests/next/b/briefs.txt",
                     "docs/index.html", "docs/worlds.webp", "docs/mobile.webp", "docs/incursion.svg", f"downloads/{archive}", f"downloads/{archive}.sha256",
                     "README.md", "ROADMAP.md", "RESEARCH.md", "tests/behavior.md", "tests/results.md", "tests/blind.md", "tests/briefs.txt",
                     "tests/comparison/packet0.json", "tests/retest/packet0.json", "tests/retest/votes0.json", "tests/fixture/index.html",
                     "VERSION", "CHANGELOG.md", "LICENSE"):
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / name).read_bytes())
        self.core = self.root / "skills/incursion/SKILL.md"

    def test_preview_evidence(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from compare import score
        for folder in ("a", "b", "legacy"):
            with redirect_stdout(StringIO()):
                score(ROOT / "tests/next" / folder)

    def test_blank_canvas(self):
        interface = self.core.parent / "agents/openai.yaml"
        with interface.open("ab") as stream:
            stream.write(b'  default_prompt: "Use $incursion to make X for Y."\n')
        self.assertRaises(ValueError, validate, self.root)

    def test_portable(self):
        self.assertEqual(build(validate(self.root)), build(self.files))
        self.assertEqual(filename(self.root), filename(ROOT))

    def test_drift(self):
        (self.root / "VERSION").write_bytes(b"v9.9.9")
        self.assertRaises(ValueError, filename, self.root)

    def mutate(self, relative, before, after):
        target = self.root / relative
        original = target.read_text(encoding="utf8")
        self.assertIn(before, original)
        target.write_text(original.replace(before, after, 1), encoding="utf8")

    def test_example_link(self):
        self.mutate("docs/index.html", "references/examples.md", "references/missing.md")
        self.assertRaisesRegex(ValueError, "Example destination", filename, self.root)

    def test_comparison_link(self):
        self.mutate("docs/index.html", "tests/blind.md", "tests/missing.md")
        self.assertRaisesRegex(ValueError, "Comparison destination", filename, self.root)

    def test_missing_art(self):
        self.mutate("docs/index.html", 'srcset="mobile.webp"', 'srcset="lost.webp"')
        self.assertRaisesRegex(ValueError, "Missing or oversized page art", filename, self.root)

    def test_portable_install_docs(self):
        for name in ("README.md", "docs/index.html"):
            text = (self.root / name).read_text(encoding="utf8")
            self.assertIn(".agents/skills", text)
            self.assertNotIn(".codex/skills", text.lower().replace("\\", "/"))

    def test_visible_tagline(self):
        self.mutate("docs/index.html", ">Where Worlds Collide<", ">Compare apps<")
        self.assertRaisesRegex(ValueError, "Tagline drift", filename, self.root)

    def test_missing_anchor(self):
        self.mutate("docs/index.html", 'href="#install"', 'href="#missing"')
        self.assertRaisesRegex(ValueError, "Broken anchor", filename, self.root)

    def test_wrong_download_host(self):
        self.mutate("docs/index.html", "raw.githubusercontent.com", "invalid.example")
        self.assertRaisesRegex(ValueError, "Landing page actions", filename, self.root)

    def test_readme_viewer(self):
        self.mutate("README.md", "raw.githubusercontent.com", "github.com")
        self.assertRaisesRegex(ValueError, "README ZIP", filename, self.root)

    def test_stale_archive(self):
        folder = self.root / "downloads"
        name = filename(self.root)
        check_archive(folder, name, self.files)
        self.mutate("skills/incursion/references/design.md", "# ", "# Revised ")
        self.assertRaisesRegex(ValueError, "design.md", check_archive,
                               folder, name, validate(self.root))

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
