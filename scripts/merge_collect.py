"""Merge collector shard results into the canonical registry.

Usage: python scripts/merge_collect.py data/collect-shard-*.json
Updates each record with skill_md_count and head_sha (incremental collection:
a repo whose head_sha is unchanged next run can be skipped).
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main(patterns: list[str]) -> None:
    files: list[str] = []
    for pattern in patterns:
        files.extend(sorted(glob.glob(pattern)))
    if not files:
        print("No collector shard files matched.")
        return
    by_repo: dict[str, dict] = {}
    for file in files:
        data = json.loads(Path(file).read_text(encoding="utf-8"))
        for result in data.get("results", []):
            if result.get("error") is None:
                by_repo[result["source_repo"]] = result

    path = ROOT / "data" / "skills.json"
    registry = json.loads(path.read_text(encoding="utf-8"))
    updated = 0
    for record in registry["skills"]:
        result = by_repo.get(record["source_repo"])
        if result:
            record["skill_md_count"] = result["skill_md_count"]
            record["head_sha"] = result.get("head_sha")
            updated += 1
    path.write_text(json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total = sum(r.get("skill_md_count") or 0 for r in registry["skills"])
    counted = sum(1 for r in registry["skills"] if r.get("skill_md_count") is not None)
    print(f"Merged {len(files)} shard file(s); updated {updated} records. "
          f"Registry: {counted}/{len(registry['skills'])} repos counted, "
          f"{total} SKILL.md files total.")


if __name__ == "__main__":
    main(sys.argv[1:] or ["data/collect-shard-*.json"])
