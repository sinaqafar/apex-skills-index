"""Discover every SKILL.md on GitHub via code search (filename:SKILL.md).

Unlike topic search, code search finds repositories that carry no skill
topic at all -- the gap that makes topic-only counts undercount GitHub.

Constraints (GitHub code search API):
  - Authentication is required (401 unauthenticated); in Actions the
    GITHUB_TOKEN works.
  - At most 1,000 results are returned per query, so the size space is
    split adaptively: any size range with >1,000 files is halved
    recursively until each slice fits under the cap.
  - Code search is rate limited per token; requests are throttled and
    retried with backoff on 403/429. Sharding across a 256-job Actions
    matrix gives each shard its own token/IP budget.

Modes:
  probe      print total_count for filename:SKILL.md and size buckets
  enumerate  list every file in a size range as JSONL {repo, path, sha}
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Authenticated code search allows ~10 requests/minute; stay below it.
SEARCH_INTERVAL = float(os.environ.get("CODE_SEARCH_INTERVAL", "6.5"))
_last_search = 0.0
requests_made = 0


def search_code(query: str, page: int = 1, per_page: int = 100) -> tuple[dict, dict]:
    global _last_search, requests_made
    wait = SEARCH_INTERVAL - (time.time() - _last_search)
    if wait > 0:
        time.sleep(wait)
    url = ("https://api.github.com/search/code?q="
           + urllib.parse.quote(query) + f"&per_page={per_page}&page={page}")
    headers = {"User-Agent": "apex-skills-index",
               "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    for attempt in range(10):
        _last_search = time.time()
        requests_made += 1
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8")), dict(resp.headers)
        except urllib.error.HTTPError as exc:
            if exc.code not in (403, 429) or attempt == 9:
                body = exc.read().decode("utf-8", "replace")[:300]
                raise RuntimeError(f"code search {exc.code}: {body}") from exc
            retry_after = exc.headers.get("Retry-After")
            wait = int(retry_after) if retry_after else min(60 * (attempt + 1), 300)
            print(f"rate limited ({exc.code}), waiting {wait}s", flush=True)
            time.sleep(wait)
    raise RuntimeError("unreachable")


def split_range(lo: int, hi: int) -> tuple[tuple[int, int], tuple[int, int]] | None:
    """Halve an inclusive size range; None when it cannot be split."""
    if hi <= lo:
        return None
    mid = (lo + hi) // 2
    return (lo, mid), (mid + 1, hi)


def size_query(lo: int, hi: int) -> str:
    return f"filename:SKILL.md size:{lo}..{hi}"


def enumerate_range(lo: int, hi: int, out, stats: dict, depth: int = 0) -> None:
    first, _ = search_code(size_query(lo, hi), page=1)
    total = first.get("total_count", 0)
    if total > 1000:
        halves = split_range(lo, hi)
        if halves:
            print(f"[size {lo}..{hi}] {total} files > 1000 cap, splitting",
                  flush=True)
            for a, b in halves:
                enumerate_range(a, b, out, stats, depth + 1)
            return
        # Single byte size with >1,000 files: code search cannot page past
        # 1,000, so record the shortfall honestly instead of hiding it.
        stats["capped_ranges"].append({"size": lo, "total": total, "retrieved": 1000})
        print(f"[size {lo}] {total} files, capped at 1000 retrieved", flush=True)
    items = list(first.get("items", []))
    pages = (min(total, 1000) + 99) // 100
    for page in range(2, pages + 1):
        items.extend(search_code(size_query(lo, hi), page=page)[0].get("items", []))
    for item in items:
        out.write(json.dumps({
            "repo": item["repository"]["full_name"],
            "path": item["path"],
            "sha": item.get("sha"),
        }) + "\n")
    stats["files"] += len(items)
    stats["ranges"] += 1
    if stats["ranges"] % 20 == 0:
        print(f"[{lo}..{hi}] cumulative {stats['files']} files, "
              f"{requests_made} requests", flush=True)


def probe() -> None:
    data, headers = search_code("filename:SKILL.md", page=1, per_page=1)
    print(f"filename:SKILL.md total_count={data.get('total_count')} "
          f"incomplete={data.get('incomplete_results')}")
    for key in ("X-RateLimit-Limit", "X-RateLimit-Remaining",
                "X-RateLimit-Resource"):
        if key in headers:
            print(f"{key}: {headers[key]}")
    buckets = [(0, 0), (1, 100), (101, 500), (501, 1000), (1001, 2000),
               (2001, 5000), (5001, 10000), (10001, 50000),
               (50001, 1000000), (1000001, 100000000)]
    for lo, hi in buckets:
        data, _ = search_code(size_query(lo, hi), page=1, per_page=1)
        print(f"size {lo}..{hi}: {data.get('total_count')}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["probe", "enumerate"])
    ap.add_argument("--size-min", type=int, default=0)
    ap.add_argument("--size-max", type=int, default=100_000_000)
    ap.add_argument("--out", default=str(ROOT / "data" / "code-discover" / "files.jsonl"))
    args = ap.parse_args()
    if args.mode == "probe":
        probe()
        return
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    stats = {"files": 0, "ranges": 0, "capped_ranges": []}
    with open(out_path, "w", encoding="utf-8") as out:
        enumerate_range(args.size_min, args.size_max, out, stats)
    stats["requests"] = requests_made
    (out_path.parent / "stats.json").write_text(
        json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    print(f"COMPLETE size {args.size_min}..{args.size_max}: "
          f"{stats['files']} files in {stats['ranges']} ranges, "
          f"{requests_made} requests, capped={stats['capped_ranges']}")


if __name__ == "__main__":
    main()
