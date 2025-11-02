# =============================
# meal_mate/storage.py — persistance JSON locale
# =============================
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

ROOT = Path(".meal_mate")
ROOT.mkdir(exist_ok=True)


def save_json(name: str, obj: Any) -> Path:
    p = ROOT / f"{name}.json"
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    return p


def load_json(name: str, default: Any = None) -> Any:
    p = ROOT / f"{name}.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return default
