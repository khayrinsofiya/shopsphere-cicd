"""Build/validation stage: check required files, Python syntax and HTML presence."""
import compileall
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
required = ["app/catalogue.py", "app/server.py", "app/static/index.html", "requirements.txt"]
missing = [f for f in required if not (ROOT / f).is_file()]
if missing:
    sys.exit(f"Missing files: {missing}")
if not compileall.compile_dir(ROOT / "app", quiet=1):
    sys.exit("Syntax errors found")
if "<title>" not in (ROOT / "app/static/index.html").read_text(encoding="utf-8"):
    sys.exit("index.html has no <title>")
print("Validation passed:", ", ".join(required))
