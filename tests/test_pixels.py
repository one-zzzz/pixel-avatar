"""Run with: python -m unittest discover tests"""
import contextlib
import io
import json
import re
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import pixels  # noqa: E402


def run(module, *args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = module.main([str(a) for a in args])
    return code, out.getvalue() + err.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name).resolve()

    def file(self, name, content="x"):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())
        return path


class SkillFile(unittest.TestCase):
    def test_header_and_links(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        name, about = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text).groups()
        self.assertEqual(name, "pixel-avatar")
        self.assertLessEqual(len(about), 1024)
        self.assertNotRegex(about, r"[<>]|: ")
        for path in re.findall(r"\b(?:scripts|examples)/[\w.]+", text):
            self.assertTrue((ROOT / path).exists(), path)


class Pixels(Base):
    def size(self, path):
        data = path.read_bytes()
        width, height = struct.unpack(">II", data[16:24])
        at = data.index(b"IDAT")
        length = struct.unpack(">I", data[at - 4:at])[0]
        self.assertEqual(len(zlib.decompress(data[at + 4:at + 4 + length])), height * (width * 3 + 1))
        return width, height

    def test_example(self):
        code, out = run(pixels, ROOT / "examples/ghost.json", self.dir / "out")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Warning", out)
        self.assertEqual(self.size(self.dir / "out/night.png"), (1024, 1024))
        self.size(self.dir / "out/sheet.png")

    def test_mistakes_are_explained(self):
        good = {"grid": ["..", ".#"], "palettes": {"a": {".": "#000000", "#": "#ffffff"}}}
        cases = {"has 1 squares": {**good, "grid": ["..", "."]}, "no color for: #": {**good, "palettes": {"a": {".": "#000000"}}},
                 "isn't a color": {**good, "palettes": {"a": {".": "black", "#": "#ffffff"}}},
                 "can only have": {**good, "palettes": {"../a": good["palettes"]["a"]}}, "needs a grid": {}}
        for message, design in cases.items():
            code, out = run(pixels, self.file("d.json", json.dumps(design)), self.dir / "out")
            self.assertEqual(code, 1)
            self.assertIn(message, out)

    def test_cut_off(self):
        self.assertEqual(pixels.cut_off(["...#", ".##.", "....", "...."]), 1)
        self.assertEqual(pixels.cut_off(["....", "...#", "....", "...."]), 1)  # only its corner
        self.assertEqual(pixels.cut_off(["....", ".##.", ".##.", "...."]), 0)


if __name__ == "__main__":
    unittest.main()
