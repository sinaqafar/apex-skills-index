# Research notes (2026-12-29)

## Existing implementations found (GitHub)
- `sagara-ds/awesome-agent-tools` — 2,000+ auto-discovered repos, daily GitHub
  Actions crawler, category files, security ratings. Proves scheduled auto-discovery works.
- `aicodedecode/awesome-muse-skills` — 3,485 skills (950 originals + 2,535 curated
  imports), 60 combined categories, pinned attributed snapshots; removed unsafe imports.
- `MertGedik35/awesome-agent-skills` — 261 skills / 50 upstream repos / 28 categories,
  index-only (links to original publisher, does not copy third-party skills), JSON catalog.
- `Sagargupta16/awesome-skills` — CI-checked curated list; entry rules: real `SKILL.md`
  with name+description, open-source license, recently pushed, not archived; hourly rebuild.
  Note: it forces each entry into exactly one category — the opposite of the Owner's
  multi-category requirement, which is this project's differentiator.

## Standards and official sources
- Agent Skills specification (agentskills.io/specification): a skill is a directory with
  `SKILL.md`; YAML frontmatter requires `name` (≤64 chars, lowercase/hyphens) and
  `description` (≤1024 chars); optional `license`, `compatibility`, `metadata`,
  `allowed-tools`. This is the discovery + parsing contract.
- GitHub Actions scheduled workflows run on cron (UTC, 5-minute minimum interval),
  only from the default branch; public repos have schedules disabled after 60 days
  without repository activity — the auto-commit itself counts as activity.

## Cactus Compute relevance check (mandatory per APEX constitution)
Cactus Compute provides on-device/small-model inference (tool calling, speech, vision).
It is **not relevant** to a GitHub-hosted skills index whose classification is
deterministic and runs in CI. Verdict: NOT RELEVANT for this project; revisit only if
offline on-device semantic classification is ever required.

## Design conclusions
1. Canonical record + generated multi-category views beats copying a skill into
   several folders (no drift, single update point).
2. Index-and-link by default; mirror content only under permissive licenses.
3. Deterministic keyword classification first (auditable, testable); optional
   semantic/LLM classification later, with human-reviewable tag diffs.
4. Taxonomy must scale to 1,000+ leaves while generating pages only for populated
   categories.
