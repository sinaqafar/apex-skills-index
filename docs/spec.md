# APEX Skills Index — Specification

## Owner objective (2026-12-29, Persian, paraphrased faithfully)
Create a GitHub repository containing all created skills, automatically updated,
organized into up to ~1,000 different categories (e.g. `ui`, `game`). A skill that
belongs to several topics must appear in **every** relevant category: a game-UI
skill appears in both `game` and `ui`.

## Key design decision: one canonical record, many generated views
A skill is stored **once** in `data/skills.json` with a list of category tags.
Category pages under `categories/` are **generated views** of that single record.
This gives true multi-category placement (game + ui) without duplicated copies
that drift out of sync when the upstream skill updates.

## Architecture
- `data/skills.json` — canonical registry: one record per skill
  (name, description, source repo, path, URL, license, stars, updated_at, categories[]).
- `data/taxonomy.json` — **exactly 1,000 main categories, flat, no subcategories**
  (Owner requirement, 2026-12-29). Built by `scripts/build_taxonomy.py` from curated
  facet lists (domains, languages, frameworks, platforms, industries, professions,
  activities, AI/data, game, design/media, science, security/devops, life) plus
  compound topic pairs. One page per category is generated under `categories/`.
- `scripts/discover.py` — discovers skills via the GitHub API (repository search
  by topic/keyword + code search for `SKILL.md`), parses YAML frontmatter
  (`name`, `description` per the Agent Skills specification), classifies, merges.
- `scripts/classify.py` — deterministic multi-label classifier: keyword rules map
  name+description+topics to **all** matching categories (never just one).
- `scripts/build_index.py` — regenerates `categories/*.md`, `INDEX.md`, `README` stats.
- `.github/workflows/update.yml` — daily scheduled run (GitHub Actions cron) +
  manual dispatch; commits only when data actually changed.
- `tests/` — classifier and index-generation tests, including the game+ui case.

## Licensing and safety rules
- Index and link to upstream by default; do **not** copy skill contents into this
  repo unless the upstream license clearly permits redistribution, with attribution.
- Every record carries its license (or `UNKNOWN`) and a link to the source.
- Listing is not a safety certification: skills can ship scripts; users must read
  a skill before installing it. Records flag whether scripts are present when known.

## Acceptance criteria
1. A skill tagged `["game", "ui"]` appears in both `categories/game.md` and
   `categories/ui.md`, generated from one canonical record. (tested)
2. Re-running discovery + build is idempotent: no diff when nothing changed.
3. The scheduled workflow updates the registry and category pages automatically.
4. Taxonomy is exactly 1,000 flat main categories with no subcategories,
   each with a generated page. (tested)
5. No skill content is copied without a permissive license; attribution preserved.

## Owner decisions
- Source scope (2026-12-29): **all public GitHub agent skills**.
- Repository name/visibility: proposed `apex-skills-index`, public — pending Owner
  confirmation and GitHub account connection.

## Scale reality check (observed 2026-12-29)
`topic:agent-skills` alone reports 73,767 repositories; related topics add tens of
thousands more (with overlap). The search API caps each query at 1,000 results and
rate-limits requests, so literal one-shot collection of "all" is impossible through
search alone. Strategy: bounded sweeps sorted by stars for the head, then sharded
backfill by created-date ranges across scheduled runs, with incremental
recently-updated sweeps. Quality gates (verified `SKILL.md`, license, activity)
separate real skills from topic spam. First bounded sweep: 586 repositories
discovered, 588 registry records, 24 categories in use, 580 multi-category.
