"""Count SKILL.md in ALL repositories under the skill topics, resumably.

Universe: topic:skill OR topic:skills OR topic:agent OR topic:agent-skills
(118,729 unique repositories observed 2026-12-29; grows daily).

Method (rate-limit aware):
  1. Discovery is sharded adaptively by created-date range: any range with
     >1,000 results (the search API cap) is split in half recursively.
     Search requests are throttled below the limit (9/min unauthenticated,
     29/min with GITHUB_TOKEN).
  2. Each discovered repository is counted by blobless git clone
     (see collect.py) -- no REST budget -- with parallel workers.
  3. Everything is checkpointed to JSONL after each range, so the run can be
     stopped and resumed without recounting: data/count-all/state.json,
     repos.jsonl, results.jsonl.

Usage: python scripts/count_all.py [--workers 16] [--max-ranges N]
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collect import collect_one  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
WORK = Path(os.environ.get("COUNT_ALL_WORK", ROOT / "data" / "count-all"))
BASE_QUERY = (
    "topic:skill,skills,agent,agent-skills,claude-skills,codex-skills,"
    "ai-skills,agent-skill,claude-code-skills,cursor-skills,gemini-skills,"
    "openai-skills,copilot-skills,windsurf-skills,kiro-skills,"
    "ai-agent-skills,skill-md,skills-md,claude-skill,codex-skill,"
    "mcp-skills,llm-skills,chatgpt-skills"
)
SEARCH_INTERVAL = 60 / (29 if os.environ.get("GITHUB_TOKEN") else 9)
_last_search = 0.0


def search(query: str, page: int = 1, per_page: int = 100) -> dict:
    global _last_search
    wait = SEARCH_INTERVAL - (time.time() - _last_search)
    if wait > 0:
        time.sleep(wait)
    url = ("https://api.github.com/search/repositories?q="
           + urllib.parse.quote(query) + f"&per_page={per_page}&page={page}")
    headers = {"User-Agent": "apex-skills-index",
               "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    req = urllib.request.Request(url, headers=headers)
    for attempt in range(8):
        _last_search = time.time()
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code not in (403, 429) or attempt == 7:
                raise
            wait = min(60 * (attempt + 1), 300)
            print(f"search rate limited ({exc.code}), waiting {wait}s", flush=True)
            time.sleep(wait)


def load_state() -> dict:
    WORK.mkdir(parents=True, exist_ok=True)
    path = WORK / "state.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"done_ranges": [], "repos_discovered": 0, "repos_counted": 0,
            "skill_md_total": 0, "failed": 0}


def save_state(state: dict) -> None:
    (WORK / "state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def counted_repos() -> set[str]:
    path = WORK / "results.jsonl"
    done = set()
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["source_repo"])
    return done


def process_range(start: dt.datetime, end: dt.datetime, state: dict,
                  workers: int, depth: int = 0) -> None:
    """Discover + count one created range, splitting if over the cap.

    Splits by timestamp, so even a single day with >1,000 new repositories
    (observed 2026-12-02: 1,085) is handled.
    """
    key = f"{start.isoformat()}..{end.isoformat()}"
    if key in state["done_ranges"]:
        return
    query = f"{BASE_QUERY} created:{start.isoformat()}..{end.isoformat()}"
    first = search(query, page=1)
    total = first.get("total_count", 0)
    if total > 1000 and end - start > dt.timedelta(minutes=1):
        mid = start + (end - start) / 2
        print(f"[{key}] {total} repos > 1000 cap, splitting at {mid}", flush=True)
        process_range(start, mid, state, workers, depth + 1)
        process_range(mid + dt.timedelta(seconds=1), end, state, workers, depth + 1)
        state["done_ranges"].append(key)
        save_state(state)
        return

    items = list(first.get("items", []))
    pages = (total + 99) // 100
    for page in range(2, pages + 1):
        items.extend(search(query, page=page).get("items", []))
    repos = [{
        "source_repo": r["full_name"],
        "name": r["name"],
        "description": r.get("description") or "",
        "url": r["html_url"],
        "stars": r.get("stargazers_count", 0),
        "topics": r.get("topics", []),
        "license": (r.get("license") or {}).get("spdx_id") or "UNKNOWN",
        "updated_at": r.get("updated_at"),
    } for r in items if not r.get("archived") and not r.get("fork")]
    already = counted_repos()
    todo = [r for r in repos if r["source_repo"] not in already]
    print(f"[{key}] {total} repos, {len(todo)} to count", flush=True)

    with open(WORK / "repos.jsonl", "a", encoding="utf-8") as fh:
        for r in repos:
            fh.write(json.dumps(r) + "\n")
    state["repos_discovered"] += len(repos)

    if todo:
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(lambda r: collect_one(r), todo))
        with open(WORK / "results.jsonl", "a", encoding="utf-8") as fh:
            for res in results:
                fh.write(json.dumps(res) + "\n")
                state["repos_counted"] += 1
                state["skill_md_total"] += res["skill_md_count"] or 0
                if res["error"]:
                    state["failed"] += 1
    state["done_ranges"].append(key)
    save_state(state)
    print(f"[{key}] done. Cumulative: {state['repos_counted']} repos counted, "
          f"{state['skill_md_total']} SKILL.md, {state['failed']} failed", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--start", default="2008-01-01")
    ap.add_argument("--end", default=dt.date.today().isoformat())
    args = ap.parse_args()
    state = load_state()
    print(f"Resuming: {state['repos_counted']} counted, "
          f"{state['skill_md_total']} SKILL.md so far", flush=True)
    start = dt.datetime.combine(dt.date.fromisoformat(args.start), dt.time.min)
    end = dt.datetime.combine(dt.date.fromisoformat(args.end),
                              dt.time(23, 59, 59))
    process_range(start, end, state, args.workers)
    print(f"COMPLETE: {state['repos_counted']} repositories, "
          f"{state['skill_md_total']} SKILL.md files, {state['failed']} failed")


if __name__ == "__main__":
    main()
