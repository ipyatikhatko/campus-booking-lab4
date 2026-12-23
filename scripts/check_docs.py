"""Check lab 5 documents without executing any content from Markdown."""
from pathlib import Path
import argparse
import re
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--full", action="store_true")
args = parser.parse_args()
parts = {
    "api": ["api", "pipeline", "tc-2"],
    "quality": ["quality", "tc-1"],
    "testing": ["plan", "defects", "tc-3"],
    "release": ["risks", "release", "tc-4"],
}
root = Path("docs")
errors = []
checked = []
for part, names in parts.items():
    paths = [root / (name + ".md") for name in names]
    if not args.full and not any(p.exists() for p in paths):
        continue
    checked.append(part)
    for path in paths:
        if path.is_symlink() or not path.is_file():
            errors.append(f"Missing or unsafe file: {path}")
            continue
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            errors.append(f"Empty: {path}")
        if path.stem.startswith("tc-"):
            first = 4 * (int(path.stem[-1]) - 1) + 1
            expected = [f"TC-{i:02}" for i in range(first, first+4)]
            actual = re.findall(r"^## (TC-[^\s]+)", content, re.M)
            if actual != expected:
                errors.append(f"{path}: expected {expected}, got {actual}")
            for case in re.split(r"^## TC-\d+.*$", content, flags=re.M)[1:]:
                for field in ("Передумов", "1. ", "2. ", "Очікування", "Статус"):
                    if field not in case:
                        errors.append(f"{path}: missing {field} in case")
if not checked:
    errors.append("No lab 5 documents found")
if errors:
    sys.exit("\n".join(errors))
print("Checked:", ", ".join(checked))
