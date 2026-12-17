"""Prepare only a specifically selected, already-committed review-approved draft."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    if len(sys.argv) != 2 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]*", sys.argv[1]):
        raise SystemExit("Pass the exact dated draft slug, e.g. 2026-12-16-topic.")
    slug = sys.argv[1]
    post = ROOT / "linkedin-queue" / f"{slug}.md"
    base = ROOT / "published" / slug
    article = base / "ARTICLE.md"
    sample = base / "sample"
    image = base / "diagram.png"
    for path in (post, article, sample / "README.md", image):
        if not path.is_file():
            raise SystemExit(f"Missing review material: {path}")
    if post.with_suffix(".published.json").exists():
        raise SystemExit("Draft already published; refusing duplicate.")
    if (sample / "Program.cs").exists() and not list(sample.glob("*.csproj")):
        raise SystemExit("Missing .NET project file; complete and test the sample first.")
    if (sample / "main.py").exists():
        compile((sample / "main.py").read_text(encoding="utf-8"), "main.py", "exec")
    title = article.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
    manifest = dict(generated=True, reviewed=True, title=title, topic=slug,
                    linkedin_file=post.relative_to(ROOT).as_posix(),
                    image_file=image.relative_to(ROOT).as_posix())
    (ROOT / ".devpulse_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Prepared explicitly reviewed draft: {slug}")

if __name__ == "__main__":
    main()
