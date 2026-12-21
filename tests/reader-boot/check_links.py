"""Static check for the reader boot files (T0). Run from the repository root."""
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
FILES = ["README.md", "START.md", "demo/README.md", "demo/ANSWER_KEY.md",
         "docs/reader-boot/DESIGN.md", "tests/reader-boot/README.md",
         "WITHOUT_GIT.md", "GITHUB_BASICS.md", "FIRST_HANDOFF.md", "GETTING_STARTED.md"]
FILES += [str(p.relative_to(ROOT)) for p in ROOT.glob("demo/sample-project/*.md")]
LINK = re.compile(r"\]\(([^)#\s]+)(#[^)]*)?\)")
START_LIMIT = 600

failures = []
for name in FILES:
    path = ROOT / name
    if not path.exists():
        failures.append(f"missing file: {name}")
        continue
    for target, _ in LINK.findall(path.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (path.parent / target).resolve().exists():
            failures.append(f"{name}: broken link {target}")

words = len((ROOT / "START.md").read_text(encoding="utf-8").split())
if words >= START_LIMIT:
    failures.append(f"START.md has {words} words; limit {START_LIMIT}")

print(f"files checked: {len(FILES)}; START.md words: {words}")
for f in failures:
    print("FAIL", f)
print("PASS" if not failures else f"{len(failures)} failure(s)")
sys.exit(1 if failures else 0)
