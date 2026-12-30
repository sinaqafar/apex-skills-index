"""Canonical registry I/O: data/skills.json.gz (150k records, gzipped)."""
from __future__ import annotations

import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "data" / "skills.json.gz"


def load_registry(path: Path | None = None) -> list[dict]:
    path = path or REGISTRY
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            return json.load(fh)["skills"]
    return json.loads(path.read_text(encoding="utf-8"))["skills"]


def save_registry(skills: list[dict], path: Path | None = None) -> None:
    path = path or REGISTRY
    payload = json.dumps({"skills": skills}, ensure_ascii=False,
                         separators=(",", ":"))
    if path.suffix == ".gz":
        with gzip.open(path, "wt", encoding="utf-8") as fh:
            fh.write(payload + "\n")
    else:
        path.write_text(payload + "\n", encoding="utf-8")
