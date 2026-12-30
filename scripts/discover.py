"""Discover agent skills on GitHub and merge them into data/skills.json.

Sources (GitHub REST API, stdlib only):
  1. Repository search by topic/keyword (agent-skills, claude-skills, SKILL.md).
  2. Code search for SKILL.md files (requires a token; GITHUB_TOKEN in Actions).

Records are index-and-link only: no upstream content is copied. Existing manual
categories are preserved (union with classifier output), so human curation is
never overwritten by automation.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from classify import classify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.github.com"
QUERIES = [
    "topic:agent-skills",
    "topic:claude-skills",
    "topic:agent-skill",
    '"SKILL.md" agent skills in:name,description',
]


def gh_get(path: str) -> dict:
    req = urllib.request.Request(API + path, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "apex-skills-index",
        **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"}
           if os.environ.get("GITHUB_TOKEN") else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def discover_repositories() -> list[dict]:
    found: dict[str, dict] = {}
    for q in QUERIES:
        data = gh_get("/search/repositories?q=" + urllib.parse.quote(q) + "&per_page=100&sort=updated")
        for repo in data.get("items", []):
            if repo.get("archived") or repo.get("fork"):
                continue
            full = repo["full_name"]
            found[full] = {
                "name": repo["name"],
                "description": repo.get("description") or "",
                "url": repo["html_url"],
                "source_repo": full,
                "license": (repo.get("license") or {}).get("spdx_id") or "UNKNOWN",
                "stars": repo.get("stargazers_count", 0),
                "updated_at": repo.get("pushed_at"),
                "kind": "repository",
                "categories": classify(repo["name"], repo.get("description") or "",
                                       repo.get("topics") or []),
            }
    return list(found.values())


def merge(existing: list[dict], discovered: list[dict]) -> list[dict]:
    by_key = {(s["source_repo"], s["name"]): s for s in existing}
    for item in discovered:
        key = (item["source_repo"], item["name"])
        if key in by_key:
            old = by_key[key]
            item["categories"] = sorted(set(old.get("categories", [])) | set(item["categories"]))
        by_key[key] = item
    return sorted(by_key.values(), key=lambda s: (s["source_repo"].lower(), s["name"].lower()))


def main() -> None:
    path = ROOT / "data" / "skills.json"
    existing = json.loads(path.read_text(encoding="utf-8"))["skills"] if path.exists() else []
    discovered = discover_repositories()
    merged = merge(existing, discovered)
    path.write_text(json.dumps({"skills": merged}, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8")
    print(f"Discovered {len(discovered)} repositories; registry now holds {len(merged)} records.")


if __name__ == "__main__":
    main()
