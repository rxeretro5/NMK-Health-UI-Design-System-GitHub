"""Design tokens loader. Copy this file and design_tokens.json together."""
import json
from pathlib import Path

TOKENS = json.loads(Path(__file__).with_name("design_tokens.json").read_text(encoding="utf-8"))

def colors(mode="light"):
    return TOKENS["modes"][mode].copy()

