import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from build_index import build  # noqa: E402
from classify import classify  # noqa: E402
from discover import merge  # noqa: E402


def test_game_ui_skill_gets_both_categories():
    cats = classify("game-hud-designer", "Design game UI and HUD menus for Unity games")
    assert "game" in cats
    assert "ui" in cats


def test_multi_category_pages_from_one_record(tmp_path):
    skills = [{
        "name": "game-hud-designer",
        "description": "Design game UI and HUD menus",
        "url": "https://example.com/skill",
        "source_repo": "example/game-hud-designer",
        "license": "MIT",
        "categories": ["game", "ui"],
    }]
    counts = build(skills, out_dir=tmp_path, taxonomy=["game", "ui"])
    assert counts == {"game": 1, "ui": 1}
    assert "game-hud-designer" in (tmp_path / "game.md").read_text()
    assert "game-hud-designer" in (tmp_path / "ui.md").read_text()


def test_merge_preserves_manual_categories():
    existing = [{"name": "s", "source_repo": "a/b", "categories": ["game", "ui"]}]
    discovered = [{"name": "s", "source_repo": "a/b", "categories": ["ai"]}]
    merged = merge(existing, discovered)
    assert merged[0]["categories"] == ["ai", "game", "ui"]


def test_taxonomy_is_general_flat_main_categories():
    import json
    from pathlib import Path
    path = Path(__file__).resolve().parent.parent / "data" / "taxonomy.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    cats = [c["id"] for c in data["categories"]]
    assert 50 <= len(cats) <= 200
    assert len(set(cats)) == len(cats)
    assert all("/" not in c for c in cats)  # no subcategories
    assert all("-" not in c for c in cats)  # no compound topics
    assert all("parent" not in c for c in data["categories"])
    assert "game" in cats and "ui" in cats
    assert "science" in cats and "biology" not in cats and "physics" not in cats
    assert "audio" in cats and "audiobook" not in cats


def test_classifier_is_multi_label_not_single():
    cats = classify("accessible-game-ui", "Accessibility-first game user interface testing")
    assert {"accessibility", "game", "ui", "testing"} <= set(cats)


def test_collector_frontmatter_and_shard_math():
    from collect import parse_frontmatter
    fm = parse_frontmatter("---\nname: game-ui\ndescription: Game UI skill\nlicense: MIT\n---\nBody")
    assert fm == {"name": "game-ui", "description": "Game UI skill", "license": "MIT"}
    # shard assignment covers every record exactly once
    records = list(range(588))
    shards = [[i for i in records if i % 32 == s] for s in range(32)]
    assert sorted(i for shard in shards for i in shard) == records


def test_code_search_size_splitting_covers_range():
    from code_discover import split_range
    assert split_range(5, 5) is None
    # recursive splitting partitions the range with no gaps or overlaps
    leaves, stack = [], [(0, 100000)]
    while stack:
        lo, hi = stack.pop()
        if hi - lo <= 10:
            leaves.append((lo, hi))
        else:
            stack.extend(split_range(lo, hi))
    leaves.sort()
    assert leaves[0][0] == 0 and leaves[-1][1] == 100000
    assert all(leaves[i][1] + 1 == leaves[i + 1][0]
               for i in range(len(leaves) - 1))
