"""Merge count-all shard artifacts into one deduplicated summary.

Reads every results.jsonl under artifacts/ (one per shard), deduplicates by
source_repo (keeping the first successful count), and writes
data/count-all-summary.json with totals.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    by_repo: dict[str, dict] = {}
    for path in sorted((ROOT / "artifacts").rglob("results.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            repo = rec["source_repo"]
            if repo not in by_repo or (by_repo[repo]["error"] and not rec["error"]):
                by_repo[repo] = rec
    total = sum(r["skill_md_count"] or 0 for r in by_repo.values())
    failed = sum(1 for r in by_repo.values() if r["error"])
    with_skill = sum(1 for r in by_repo.values() if (r["skill_md_count"] or 0) > 0)
    summary = {
        "repositories_counted": len(by_repo),
        "skill_md_total": total,
        "repositories_with_skill_md": with_skill,
        "failed": failed,
    }
    import os
    out = ROOT / "data" / os.environ.get("SUMMARY_FILE", "count-all-summary.json")
    out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
