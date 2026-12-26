"""Offline smoke tests using tiny synthetic images and no external fonts."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

from PIL import Image, ImageDraw, ImageFont

SKILL = Path(__file__).resolve().parents[1] / "artifact-editorial-poster"
SCRIPTS = SKILL / "scripts"
sys.path.insert(0, str(SCRIPTS))
from typeset_poster import wrap_text


class PackageTests(unittest.TestCase):
    def test_zip_matches_installable_sources(self):
        archive = SKILL.parent / "Artifact-Editorial-Poster-器物纸志-v1.0.zip"
        sources = [SKILL / "SKILL.md", SKILL / "agents/openai.yaml",
                   *SKILL.glob("references/*.md"), *SCRIPTS.glob("*.py")]
        with zipfile.ZipFile(archive) as bundle:
            self.assertIsNone(bundle.testzip())
            for entry in bundle.infolist():
                self.assertNotIn("\\", entry.orig_filename)
                self.assertNotIn("__pycache__", entry.filename)
                self.assertFalse(entry.filename.endswith(".pyc"))
            for source in sources:
                member = source.relative_to(SKILL.parent).as_posix()
                self.assertEqual(bundle.read(member).decode("utf-8").replace("\r\n", "\n"),
                                 source.read_text(encoding="utf-8"), member)


class ScriptTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.image = self.folder / "sample.png"
        self.copy = self.folder / "copy.json"
        self.output = self.folder / "output.png"
        Image.new("RGB", (80, 60)).save(self.image)

    def run_script(self, name, *args):
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", SCRIPTS / name, *args],
            cwd=self.folder, capture_output=True, encoding="utf-8",
        )

    def test_rectangular_mask_has_a_visible_outline_and_clear_center(self):
        mask = Image.new("L", (80, 60))
        mask.paste(255, (10, 10, 70, 50))
        path = self.folder / "mask.png"
        mask.save(path)
        result = self.run_script("build_title_emblem.py", self.image, self.output,
                                 "--mask", path, "--size", "96", "--padding", "0")
        self.assertEqual(result.returncode, 0, result.stderr)
        with Image.open(self.output) as output:
            alpha = output.getchannel("A")
            self.assertEqual(alpha.getbbox(), (0, 0, 96, 64))
            self.assertEqual(alpha.getpixel((48, 32)), 0)

    def test_opaque_input_requires_a_mask(self):
        result = self.run_script("build_title_emblem.py", self.image, self.output)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--mask", result.stderr)
        self.assertFalse(self.output.exists())

    def test_exif_orientation(self):
        exif = Image.Exif()
        exif[274] = 6
        Image.new("RGB", (80, 60)).save(self.image, exif=exif)
        result = self.run_script("inspect_image.py", self.image)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual((report["width"], report["height"], report["orientation"]),
                         (60, 80, "portrait"))

    def test_oversized_word_never_overflows_the_panel(self):
        draw = ImageDraw.Draw(Image.new("RGB", (100, 100)))
        font = ImageFont.load_default()
        word = "W" * 30
        lines = wrap_text(draw, "A " + word, font, 80)
        self.assertEqual("".join(lines).replace(" ", ""), "A" + word)
        for line in lines:
            left, _, right, _ = draw.textbbox((0, 0), line, font=font)
            self.assertLessEqual(right - left, 80)

    def test_invalid_copy_fails_in_both_commands(self):
        for payload in (b"[]", b"null", b'{"title":null}', b'{"title":"A","metadata":1}', b"\xff"):
            with self.subTest(payload=payload):
                self.copy.write_bytes(payload)
                check = self.run_script("validate_output.py", self.image, "--copy", self.copy)
                self.assertEqual(check.returncode, 1, check.stderr)
                self.assertFalse(json.loads(check.stdout)["passed"])
                result = self.run_script("typeset_poster.py", self.image, self.copy, self.output,
                                         "--font", "unused.ttf")
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(self.output.exists())

    def test_valid_copy_with_warnings_passes(self):
        self.copy.write_text('{"title":"示例","metadata":["Test"]}', encoding="utf-8")
        check = self.run_script("validate_output.py", self.image, "--copy", self.copy)
        self.assertEqual(check.returncode, 0, check.stderr)
        report = json.loads(check.stdout)
        self.assertTrue(report["passed"])
        self.assertTrue(report["warnings"])

    def test_tiny_panel_fails_before_opening_a_font(self):
        self.copy.write_text('{"title":"Sample"}', encoding="utf-8")
        result = self.run_script("typeset_poster.py", self.image, self.copy, self.output,
                                 "--font", "unused.ttf")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("panel", result.stderr)
        self.assertFalse(self.output.exists())

    def test_truncated_image_fails_validation(self):
        self.image.write_bytes(self.image.read_bytes()[:45])
        check = self.run_script("validate_output.py", self.image)
        self.assertEqual(check.returncode, 1, check.stderr)
        self.assertFalse(json.loads(check.stdout)["passed"])


if __name__ == "__main__":
    unittest.main()
