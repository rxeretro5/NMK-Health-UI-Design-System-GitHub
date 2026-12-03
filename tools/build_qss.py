from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
theme = ROOT / "themes/pyside6"
source = (theme / "theme.qss.in").read_text(encoding="utf-8")
tokens = json.loads((ROOT / "design_tokens/design_tokens.json").read_text(encoding="utf-8"))
for mode, colors in tokens["modes"].items():
    (theme / (mode + ".qss")).write_text(re.sub(r"@([a-zA-Z]+)@", lambda m:colors[m[1]], source), encoding="utf-8")

