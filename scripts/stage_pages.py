"""Verify the public export and stage only the browser assets."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "PUBLIC-PROVENANCE.json"
ATLAS = {
    ".nojekyll", "index.html", "404.html", "app.js", "styles.css", "favicon.ico",
    "favicon.svg", "favicon-32.png", "apple-touch-icon.png",
    "data/tokens/collibra.tokens.json", "data/ui/components.json",
    "data/ux/patterns.json", "data/visual/visual.json", "data/content/voice.json",
    "data/content/guide-patterns.json", "examples/documents/internal-sop.html",
    "examples/documents/employee-guide.html", "examples/documents/quick-task.html",
}


def stage(root, output):
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    if manifest.get("privatePathsIncluded") is not False:
        raise ValueError("Missing public export boundary")
    verified = set()
    site = set()
    for item in manifest["files"]:
        name = item["path"]
        path = root / name
        if (not name or name in verified or path.resolve() != path.absolute()
                or not path.resolve().is_relative_to(root.resolve()) or not path.is_file()
                or hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]):
            raise ValueError(f"Invalid publication entry: {name}")
        verified.add(name)
        if item["sourceId"] == "design-atlas":
            site.add(name)
    if site != ATLAS:
        raise ValueError("Unexpected or missing atlas asset")
    output.mkdir(parents=True, exist_ok=False)
    for name in sorted(site | {MANIFEST}):
        (output / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / name, output / name)


if __name__ == "__main__":
    stage(ROOT, Path(sys.argv[1]))
