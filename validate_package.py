"""Validate the portable skill using only the Python standard library."""
from pathlib import Path
import re
import sys


def main():
    root = Path(__file__).resolve().parent
    required = ["SKILL.md", "README.md", "LICENSE",
                "format-specification.md", "preview.html",
                "report.mplstyle", "figure-comparison.png",
                "make_example.py"]
    errors = []
    for rel in required:
        if not (root / rel).is_file():
            errors.append("Missing " + rel)
    skill = (root / "SKILL.md").read_text(encoding="utf8")
    if not skill.startswith("---" + chr(10)) or "name: report-format-standard" not in skill:
        errors.append("Invalid skill entrypoint")
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path.suffix.lower() in (".ttf", ".otf", ".woff", ".woff2"):
            errors.append("Font binaries must not be distributed: " + path.name)
        if path.suffix.lower() in (".md", ".py", ".yaml", ".yml", ".html", ".txt", ".mplstyle"):
            text = path.read_text(encoding="utf8")
            if re.search(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]", text):
                errors.append("Absolute Windows path: " + path.relative_to(root).as_posix())
            if "%TSD-Header-###%" in text and path.name != "validate_package.py":
                errors.append("Unreadable encrypted content: " + path.name)
            if re.search(r"(?:ghp_|github_pat_)[A-Za-z0-9_]{20,}", text):
                errors.append("Possible credential: " + path.name)
            if path.suffix == ".md":
                for link in re.findall(r"\]\(([^)]+)\)", text):
                    if "://" in link or link.startswith("#"):
                        continue
                    target = path.parent / link.split("#", 1)[0]
                    if not target.exists():
                        errors.append("Broken relative link: " + link)
    if errors:
        print("\n".join(errors))
        return 1
    print("PASS: skill structure, links, portable paths, no bundled fonts or detected credentials")
    return 0


if __name__ == "__main__":
    sys.exit(main())
