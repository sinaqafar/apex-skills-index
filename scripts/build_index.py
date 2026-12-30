"""Generate category pages + INDEX.md from the canonical registry.

One canonical record per skill in data/skills.json; every category in its
`categories` list gets the skill on its generated page (multi-category views,
no duplicated copies). Pages are generated only for populated categories.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_skills(path: Path | None = None) -> list[dict]:
    path = path or ROOT / "data" / "skills.json"
    return json.loads(path.read_text(encoding="utf-8"))["skills"]


def category_filename(category: str) -> str:
    return category.replace("/", "__") + ".md"


def build(skills: list[dict], out_dir: Path | None = None) -> dict[str, int]:
    out_dir = out_dir or ROOT / "categories"
    out_dir.mkdir(parents=True, exist_ok=True)

    by_category: dict[str, list[dict]] = defaultdict(list)
    for skill in skills:
        for category in skill.get("categories", []):
            by_category[category].append(skill)

    # Remove stale generated pages for categories that no longer have skills.
    expected = {category_filename(c) for c in by_category}
    for existing in out_dir.glob("*.md"):
        if existing.name not in expected:
            existing.unlink()

    for category, items in sorted(by_category.items()):
        lines = [f"# {category}", "", f"{len(items)} skill(s) in this category.", ""]
        for s in sorted(items, key=lambda x: x["name"].lower()):
            cats = ", ".join(f"`{c}`" for c in s.get("categories", []))
            lines.append(f"- [{s['name']}]({s['url']}) — {s.get('description', '').strip()}")
            lines.append(f"  - Source: `{s.get('source_repo', '')}` · License: {s.get('license', 'UNKNOWN')} · Categories: {cats}")
        (out_dir / category_filename(category)).write_text("\n".join(lines) + "\n", encoding="utf-8")

    index = ["# Skills Index", "", f"Total skills: **{len(skills)}** · Categories in use: **{len(by_category)}**", "",
             "| Category | Skills |", "|---|---:|"]
    for category in sorted(by_category):
        index.append(f"| [{category}](categories/{category_filename(category)}) | {len(by_category[category])} |")
    (ROOT / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    return {c: len(v) for c, v in by_category.items()}


if __name__ == "__main__":
    counts = build(load_skills())
    print(f"Built {len(counts)} category pages: {counts}")
