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
    counts = build(skills, out_dir=tmp_path)
    assert counts == {"game": 1, "ui": 1}
    assert "game-hud-designer" in (tmp_path / "game.md").read_text()
    assert "game-hud-designer" in (tmp_path / "ui.md").read_text()


def test_merge_preserves_manual_categories():
    existing = [{"name": "s", "source_repo": "a/b", "categories": ["game", "ui"]}]
    discovered = [{"name": "s", "source_repo": "a/b", "categories": ["ai"]}]
    merged = merge(existing, discovered)
    assert merged[0]["categories"] == ["ai", "game", "ui"]


def test_classifier_is_multi_label_not_single():
    cats = classify("accessible-game-ui", "Accessibility-first game user interface testing")
    assert {"accessibility", "game", "ui", "testing"} <= set(cats)
