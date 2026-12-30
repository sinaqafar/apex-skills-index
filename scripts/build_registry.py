"""Build the canonical registry (data/skills.json) from shard artifacts.

Reads repos.jsonl (search metadata) and results.jsonl (SKILL.md counts)
from every shard artifact, deduplicates by source_repo, classifies each
repository into the flat 3,000 main categories (multi-label: a game-UI
skill lands in both game and ui), and preserves categories already present
in the existing registry. Run by the count-all merge job on full runs.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from classify import classify  # noqa: E402


def main() -> None:
    meta: dict[str, dict] = {}
    for path in sorted(ROOT.glob("artifacts*/**/repos.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                meta.setdefault(rec["source_repo"], rec)
    counts: dict[str, dict] = {}
    for path in sorted(ROOT.glob("artifacts*/**/results.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                prev = counts.get(rec["source_repo"])
                if prev is None or (prev["error"] and not rec["error"]):
                    counts[rec["source_repo"]] = rec
    existing: dict[str, dict] = {}
    registry_path = ROOT / "data" / "skills.json"
    if registry_path.exists():
        for rec in json.loads(registry_path.read_text(encoding="utf-8"))["skills"]:
            existing[rec["source_repo"]] = rec

    skills = []
    for repo, rec in meta.items():
        categories = set(classify(rec["name"], rec.get("description", ""),
                                  rec.get("topics", [])))
        categories.add("skills")
        if repo in existing:
            categories |= set(existing[repo].get("categories", []))
        count = counts.get(repo, {})
        skills.append({
            "name": rec["name"],
            "description": rec.get("description", ""),
            "url": rec["url"],
            "source_repo": repo,
            "license": rec.get("license", "UNKNOWN"),
            "stars": rec.get("stars", 0),
            "topics": rec.get("topics", []),
            "updated_at": rec.get("updated_at"),
            "kind": "repository",
            "categories": sorted(categories),
            "skill_md_count": count.get("skill_md_count"),
        })
    # Keep previously known repositories the sweep did not rediscover.
    for repo, rec in existing.items():
        if repo not in meta:
            skills.append(rec)
    skills.sort(key=lambda r: (-(r.get("stars") or 0), r["source_repo"]))
    registry_path.write_text(
        json.dumps({"skills": skills}, ensure_ascii=False,
                   separators=(",", ":")) + "\n", encoding="utf-8")
    populated = len({c for r in skills for c in r["categories"]})
    placements = sum(len(r["categories"]) for r in skills)
    print(f"registry: {len(skills)} records, {populated} populated categories, "
          f"{placements} placements")


if __name__ == "__main__":
    main()
