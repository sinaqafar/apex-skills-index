"""Collector: count/extract SKILL.md files by cloning, bypassing REST rate limits.

Why cloning instead of the REST API:
  - REST core: 60 req/hour unauthenticated, 1,000/hour for GITHUB_TOKEN in Actions.
  - Search: 10-30 req/minute, max 1,000 results per query.
  - Git protocol has no such per-request API budget. A blobless, shallow,
    no-checkout clone (`--filter=blob:none --depth 1 --no-checkout`) downloads
    only commits+trees (file names), so `git ls-tree` can count every SKILL.md
    without downloading file contents. Contents are fetched on demand only for
    the SKILL.md blobs themselves when --extract is used.

Sharding: --shard I --shards N processes only records where index % N == I, so
a GitHub Actions matrix can run many collectors in parallel (max 256 jobs),
each handling one slice, then a merge job combines the artifacts.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_RE = re.compile(r"(^|/)SKILL\.md$")


def clone_url(source_repo: str) -> str:
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        return f"https://x-access-token:{token}@github.com/{source_repo}.git"
    return f"https://github.com/{source_repo}.git"


def collect_one(record: dict, extract: bool = False, retries: int = 2) -> dict:
    repo = record["source_repo"]
    result = {"source_repo": repo, "skill_md_count": None, "skill_paths": [],
              "head_sha": None, "error": None}
    for attempt in range(retries + 1):
        tmp = tempfile.mkdtemp(prefix="apex-collect-")
        try:
            dest = os.path.join(tmp, "repo")
            subprocess.run(
                ["git", "clone", "--quiet", "--depth", "1", "--filter=blob:none",
                 "--no-checkout", "--single-branch", clone_url(repo), dest],
                check=True, capture_output=True, text=True, timeout=120,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
            head = subprocess.run(["git", "-C", dest, "rev-parse", "HEAD"],
                                  check=True, capture_output=True, text=True, timeout=30)
            result["head_sha"] = head.stdout.strip()
            tree = subprocess.run(["git", "-C", dest, "ls-tree", "-r", "--name-only", "HEAD"],
                                  check=True, capture_output=True, text=True, timeout=60)
            paths = [p for p in tree.stdout.splitlines() if SKILL_RE.search(p)]
            result["skill_paths"] = paths
            result["skill_md_count"] = len(paths)
            if extract:
                skills = []
                for path in paths:
                    show = subprocess.run(["git", "-C", dest, "show", f"HEAD:{path}"],
                                          capture_output=True, text=True, timeout=60)
                    if show.returncode == 0:
                        skills.append({"path": path, "frontmatter": parse_frontmatter(show.stdout)})
                result["skills"] = skills
            result["error"] = None
            return result
        except Exception as exc:  # clone failure, timeout, empty repo, ...
            result["error"] = str(exc)[:300]
            if attempt < retries:
                time.sleep(2 ** attempt * 2)  # backoff: 2s, 4s
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    return result


def parse_frontmatter(text: str) -> dict:
    """Minimal YAML frontmatter reader for name/description/license."""
    out: dict[str, str] = {}
    if not text.startswith("---"):
        return out
    end = text.find("\n---", 3)
    if end == -1:
        return out
    for line in text[3:end].splitlines():
        m = re.match(r"^(name|description|license|compatibility):\s*(.+)$", line.strip())
        if m:
            out[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0, help="0 = all in shard")
    ap.add_argument("--extract", action="store_true", help="also fetch SKILL.md frontmatter")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    records = json.loads((ROOT / "data" / "skills.json").read_text(encoding="utf-8"))["skills"]
    shard_records = [r for i, r in enumerate(records) if i % args.shards == args.shard]
    if args.limit:
        shard_records = shard_records[:args.limit]
    print(f"Shard {args.shard}/{args.shards}: {len(shard_records)} repositories, "
          f"{args.workers} parallel collectors", flush=True)

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(collect_one, r, args.extract): r for r in shard_records}
        for done, fut in enumerate(concurrent.futures.as_completed(futures), 1):
            results.append(fut.result())
            if done % 50 == 0 or done == len(shard_records):
                ok = sum(1 for r in results if r["error"] is None)
                total = sum(r["skill_md_count"] or 0 for r in results)
                print(f"  {done}/{len(shard_records)} done, {ok} ok, SKILL.md so far: {total}",
                      flush=True)

    results.sort(key=lambda r: r["source_repo"].lower())
    total = sum(r["skill_md_count"] or 0 for r in results)
    failed = [r["source_repo"] for r in results if r["error"]]
    out_path = Path(args.out) if args.out else ROOT / "data" / f"collect-shard-{args.shard}.json"
    out_path.write_text(json.dumps(
        {"shard": args.shard, "shards": args.shards, "repositories": len(results),
         "skill_md_total": total, "failed": failed, "results": results},
        ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Shard {args.shard}: {len(results)} repos, {total} SKILL.md files, "
          f"{len(failed)} failed -> {out_path}")


if __name__ == "__main__":
    main()
