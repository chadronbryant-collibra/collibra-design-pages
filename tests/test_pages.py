import json
from pathlib import Path
import tempfile
import unittest

from scripts.stage_pages import ATLAS, MANIFEST, ROOT, stage


class PagesTests(unittest.TestCase):
    def test_only_verified_atlas_files_ship(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "atlas"
            stage(ROOT, out)
            files = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}
            self.assertEqual(files, ATLAS | {MANIFEST})
            self.assertIn('#studio/compose', (out / "index.html").read_text())
            self.assertIn('function initComposer(', (out / "app.js").read_text())

    def test_bad_hash_fails_before_staging(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp).resolve()
            (folder / "index.html").write_text("changed")
            manifest = {"privatePathsIncluded": False, "files": [
                {"path": "index.html", "sha256": "0" * 64, "sourceId": "design-atlas"}
            ]}
            (folder / MANIFEST).write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "Invalid publication"):
                stage(folder, folder / "out")
            self.assertFalse((folder / "out").exists())
