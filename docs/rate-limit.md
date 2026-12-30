# Rate-limit solution: sharded git collectors

## The problem (observed limits)
- REST core API: 60 requests/hour unauthenticated; 1,000/hour for the
  `GITHUB_TOKEN` inside GitHub Actions (per repository).
- Search API: 10/minute unauthenticated, 30/minute authenticated, and at most
  1,000 results per query — while `topic:agent-skills` alone has ~73,770 repos.
- Counting SKILL.md files through the API would need one tree request per repo:
  73,770 requests = days of budget. Not viable.

## The solution: don't use the API for counting — clone with git
The git protocol has no per-request API budget. Each collector runs:

```
git clone --depth 1 --filter=blob:none --no-checkout --single-branch <repo>
git ls-tree -r --name-only HEAD | grep -c 'SKILL.md'
```

`--filter=blob:none` downloads commits and trees (file names) but zero file
contents; `--depth 1` takes only the tip commit; `--no-checkout` avoids
materializing files. Counting is therefore a few KB–MB per repo instead of a
full clone. When extraction is needed, only the SKILL.md blobs are fetched on
demand (`git show HEAD:<path>`), never the whole repository content.

## Parallel collectors (sharding)
- The registry is split into N shards (`index % N`); a GitHub Actions matrix
  runs one collector job per shard (matrix maximum: 256 jobs per run,
  `max-parallel` capped to plan concurrency, `fail-fast: false` so one bad
  shard never cancels the rest).
- Inside each collector, 8 parallel workers clone concurrently, with bounded
  retries and exponential backoff. One failing repo never blocks the shard.
- Each shard uploads a JSON artifact; a merge job combines all shards into the
  canonical registry and commits only if something changed.
- Scale math: 73,770 repos / 256 shards ≈ 288 repos per collector. At ~1–3 s
  per blobless clone with 8 workers, a full sweep is roughly 1–2 minutes of
  clone time per shard (plus runner startup), versus days through the REST API.

## Incremental updates (avoid re-cloning everything)
Each record stores `head_sha`. A cheap `git ls-remote` check (or the search
API's `pushed_at`) identifies changed repos; unchanged repos keep their count.
Daily runs therefore clone only new/changed repositories.

## Discovery beyond the 1,000-result search cap
Search queries are sharded by created-date ranges
(`topic:agent-skills created:2026-01-01..2026-01-31`, etc.), each range under
the 1,000 cap, rotating through ranges across scheduled runs. Deduplication is
by `source_repo` in the canonical registry.

## Guardrails
- Bounded concurrency and backoff; respect secondary/abuse limits — if GitHub
  throttles, shards slow down instead of hammering.
- Index-and-link only: cloning is for counting/extracting metadata, not for
  redistributing upstream content without a permissive license.
