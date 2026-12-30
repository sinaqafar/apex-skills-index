"""Merge code-search shard artifacts into a summary.

Deduplicates by (repo, path). Writes data/code-search-summary.json and a
gzipped repository list (data/code-search-repos.json.gz) with per-repo
SKILL.md counts, so the discovered universe can feed the registry later.
"""
from __future__ import annotations

import collections
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    seen: set[tuple[str, str]] = set()
    per_repo: collections.Counter = collections.Counter()
    capped = []
    shards = 0
    for path in sorted((ROOT / "artifacts").rglob("files.jsonl")):
        shards += 1
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            item = json.loads(line)
            key = (item["repo"], item["path"])
            if key in seen:
                continue
            seen.add(key)
            per_repo[item["repo"]] += 1
    for path in sorted((ROOT / "artifacts").rglob("stats.json")):
        capped.extend(json.loads(path.read_text(encoding="utf-8"))
                      .get("capped_ranges", []))
    summary = {
        "method": "GitHub code search filename:SKILL.md, size-sharded",
        "skill_md_files": len(seen),
        "repositories": len(per_repo),
        "shards_merged": shards,
        "capped_ranges": capped,
        "note": ("Default-branch files only; content duplicates across "
                 "repositories are counted per copy."),
    }
    (ROOT / "data" / "code-search-summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    repos = [{"source_repo": repo, "skill_md_count": count}
             for repo, count in per_repo.most_common()]
    with gzip.open(ROOT / "data" / "code-search-repos.json.gz", "wt",
                   encoding="utf-8") as fh:
        json.dump(repos, fh)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
