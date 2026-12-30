"""Deterministic multi-label classifier for agent skills.

A skill receives EVERY category whose keywords match its name, description,
or topics -- never just one. A game-UI skill is tagged both "game" and "ui".
"""
from __future__ import annotations

import re

# category -> keywords (matched on word boundaries, case-insensitive)
RULES: dict[str, list[str]] = {
    "ui": ["ui", "user interface", "interface design", "hud", "menu design"],
    "ux": ["ux", "user experience", "usability", "wireframe", "prototype"],
    "design": ["design", "figma", "visual", "typography", "color palette"],
    "game": ["game", "gaming", "gameplay", "unity", "unreal", "godot", "level design", "npc"],
    "web": ["web", "website", "frontend", "front-end", "react", "vue", "html", "css"],
    "mobile": ["mobile", "ios", "android", "swift", "kotlin", "flutter", "react native"],
    "backend": ["backend", "back-end", "api", "server", "microservice", "rest", "graphql"],
    "database": ["database", "sql", "postgres", "mysql", "mongodb", "redis", "sqlite"],
    "ai": ["ai", "llm", "machine learning", "ml", "agent", "prompt", "rag", "embedding"],
    "data": ["data", "analytics", "etl", "dataset", "visualization", "pandas"],
    "devops": ["devops", "docker", "kubernetes", "ci/cd", "deployment", "terraform", "cloud"],
    "security": ["security", "vulnerability", "pentest", "encryption", "authentication", "audit"],
    "testing": ["testing", "test", "qa", "e2e", "unit test", "playwright", "selenium"],
    "automation": ["automation", "workflow", "scripting", "browser automation", "rpa"],
    "documents": ["document", "pdf", "docx", "spreadsheet", "presentation", "slides"],
    "writing": ["writing", "copywriting", "blog", "documentation", "translation"],
    "marketing": ["marketing", "seo", "social media", "ads", "campaign", "growth"],
    "business": ["business", "finance", "sales", "crm", "startup", "product management"],
    "media": ["image", "video", "audio", "music", "photo", "animation", "3d", "blender"],
    "accessibility": ["accessibility", "a11y", "screen reader", "wcag", "blind", "low vision"],
    "education": ["education", "learning", "tutorial", "teaching", "course"],
    "productivity": ["productivity", "task management", "calendar", "email", "notes", "planning"],
    "research": ["research", "search", "discovery", "index", "catalog", "awesome list"],
    "skills": ["skill", "skills", "skill.md", "agent skills"],
}


def classify(name: str, description: str = "", topics: list[str] | None = None) -> list[str]:
    """Return sorted list of ALL matching categories (multi-label)."""
    text = " ".join([name or "", description or "", " ".join(topics or [])]).lower()
    text = text.replace("-", " ").replace("_", " ")
    matched: set[str] = set()
    for category, keywords in RULES.items():
        for kw in keywords:
            pattern = r"(?<![a-z0-9])" + re.escape(kw) + r"(?![a-z0-9])"
            if re.search(pattern, text):
                matched.add(category)
                break
    return sorted(matched)
