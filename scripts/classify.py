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
    "document": ["document", "pdf", "docx", "spreadsheet", "presentation", "slides"],
    "writing": ["writing", "copywriting", "blog", "documentation", "translation"],
    "marketing": ["marketing", "seo", "social media", "ads", "campaign", "growth"],
    "business": ["business", "finance", "sales", "crm", "startup", "product management"],
    "media": ["image", "video", "audio", "music", "photo", "animation", "3d", "blender"],
    "accessibility": ["accessibility", "a11y", "screen reader", "wcag", "blind", "low vision"],
    "education": ["education", "learning", "tutorial", "teaching", "course"],
    "productivity": ["productivity", "task management", "calendar", "email", "notes", "planning"],
    "research": ["research", "search", "discovery", "index", "catalog", "awesome list"],
    "skill": ["skill", "skills", "skill.md", "agent skills"],
}


_TAXONOMY_CACHE: list[str] | None = None
_TAXONOMY_SET: set[str] | None = None


def _taxonomy_set() -> set[str]:
    global _TAXONOMY_SET
    if _TAXONOMY_SET is None:
        _TAXONOMY_SET = set(_taxonomy_categories())
    return _TAXONOMY_SET


def _taxonomy_categories() -> list[str]:
    """Flat general main categories from data/taxonomy.json (no subcategories)."""
    global _TAXONOMY_CACHE
    if _TAXONOMY_CACHE is None:
        try:
            import json
            from pathlib import Path
            path = Path(__file__).resolve().parent.parent / "data" / "taxonomy.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            _TAXONOMY_CACHE = [c["id"] for c in data.get("categories", [])]
        except Exception:
            _TAXONOMY_CACHE = []
    return _TAXONOMY_CACHE


# One general category per concept: plural/variant forms merge into the
# singular general topic (audiobooks -> audiobook, websites -> web).
_KEEP_PLURAL = {
    "devops", "sales", "sports", "nextjs", "rails", "nestjs", "threejs",
    "babylonjs", "pixijs", "keras", "ios", "windows", "macos", "kubernetes",
    "aws", "fps", "tps", "rts", "esports", "dns", "tls", "https",
    "databricks", "nagios", "postgres", "jenkins", "teams", "pilates",
    "maldives", "laos", "philippines", "netherlands", "honduras", "bahamas",
    "barbados", "seychelles", "comoros", "alzheimers", "diabetes", "measles",
    "securities", "savings", "futures", "options", "operations", "pharmaceuticals",
    "microservices", "communications", "news", "physics", "mathematics",
    "statistics", "economics", "linguistics", "robotics", "analytics",
    "ethics", "aesthetics", "dynamics", "series", "species", "business",
    "fitness", "wellness", "mindfulness", "accessibility", "acoustics",
    "genetics", "genomics", "mechanics", "optics", "thermodynamics",
    "electromagnetism", "relativity", "humanresources",
}
_ALIASES = {
    "websites": "web", "website": "web", "applications": "app",
    "application": "app", "gaming": "game", "fish": "fishing",
    "rendering": "render", "podcasting": "podcast",
    "storyboarding": "storyboard", "humanresources": "hr",
    "publicrelations": "communications", "apis": "api",
    "cooky": "cookie", "cookies": "cookie", "tries": "trie", "try": "trie",
    "headach": "headache", "potatoe": "potato", "tomatoe": "tomato",
    "mangoe": "mango", "wolve": "wolf", "cacti": "cactus",
    "alzheimers": "alzheimer", "soccer": "football", "america": "usa",
    "actress": "actor", "pharmaceutical": "pharmaceuticals",
}
_DROP = {
    "neuralnetworks", "virtualassistants", "knowledgegraphs",
    "recommendersystems", "timeseries", "autonomousvehicles",
    "designsystems", "stockphotos", "pitchdecks", "inventorysystems",
    "combatsystems", "rhythmgames", "creditcards", "cleaningschedules",
    "parentingtips", "giftideas", "studyskills", "communicationskills",
    "martialarts", "datastructures", "filesystems", "turnbased",
    "sentimentanalysis", "motiongraphics", "infographics",
    "customersuccess", "fluiddynamics", "particlephysics",
    "emergencypreparedness", "investingbasics",
    "artificialintelligence", "machinelearning", "deeplearning",
    "generativeai", "computervision", "objectdetection", "facerecognition",
    "texttospeech", "voicecloning", "naturallanguage",
    "namedentityrecognition", "textclassification", "questionanswering",
    "multiagent", "toolcalling", "functioncalling", "finetuning",
    "modeldeployment", "modelevaluation", "vectorsearch", "semanticsearch",
    "anomalydetection", "reinforcementlearning", "medicalimaging",
    "drugdiscovery", "materialsscience", "weatherforecasting",
    "frauddetection", "spamdetection", "contentmoderation", "dynamicpricing",
    "predictivemaintenance", "qualityinspection", "styletransfer",
    "backgroundremoval", "motioncapture", "graphicdesign", "appdesign",
    "leveldesign", "characterdesign", "worlddesign", "interiordesign",
    "productdesign", "industrialdesign", "textiledesign", "packagingdesign",
    "editorialdesign", "printdesign", "posterdesign", "logodesign",
    "icondesign", "fontdesign", "conceptart", "digitalart", "pixelart",
    "vectorart", "colorpalette", "sounddesign", "voiceacting", "questdesign",
    "physicsengine", "proceduralgeneration", "npcbehavior",
    "gamemonetization", "gameart", "visualnovel", "idlegame", "towerdefense",
    "cardgame", "boardgame", "partygame", "battleroyale", "citybuilder",
    "farmingsim", "datingsim", "indiegame", "browsergame", "vrgame",
    "argame", "speedrunning", "contentmarketing", "emailmarketing",
    "affiliatemarketing", "growthhacking", "customersupport",
    "leadgeneration", "productmanagement", "projectmanagement",
    "programmanagement",
    "supplychain", "qualityassurance", "qualitycontrol",
    "intellectualproperty", "lawenforcement", "productmanager",
    "projectmanager", "dataanalyst", "mlengineer", "qaengineer",
    "securityanalyst", "uxresearcher", "hrmanager", "operationsmanager",
    "realestateagent", "insuranceagent", "travelagent", "eventplanner",
    "fitnesstrainer", "agencyowner", "contentcreator", "leveldesigner",
    "sounddesigner", "policeofficer", "networkengineer", "databaseadmin",
    "solutionarchitect", "enterprisearchitect", "businessanalyst",
    "systemsanalyst", "qualityanalyst", "testengineer", "embeddedengineer",
    "quantumcomputing", "publichealth", "cognitivescience",
    "behavioralscience", "politicalscience", "environmentalscience",
    "earthscience", "planetaryscience", "mentalhealth", "mealplanning",
    "groceryshopping", "homeorganization", "plantcare", "petcare",
    "dogtraining", "catcare", "babycare", "weddingplanning",
    "birthdayplanning", "flightbooking", "hotelbooking", "itinerarydesign",
    "languagelearning", "exampreparation", "memorytraining", "speedreading",
    "publicspeaking", "conflictresolution", "strengthtraining", "firstaid",
    "personalfinance", "taxplanning", "estateplanning", "careerchange",
    "resumewriting", "interviewpreparation", "salarynegotiation",
    "remotework", "digitalnomad", "timemanagement", "taskmanagement",
    "notetaking", "habitbuilding", "goalsetting", "selfimprovement",
    "tabletennis", "cellbiology", "legaltech", "fintech", "edtech",
    "healthtech", "agritech", "foodtech", "salesperson", "animatic",
    "icecream", "chronic", "zealand", "dominican",
}


def canonical_category(word: str) -> str | None:
    """Map a word to its single general category, or None to drop it."""
    if word in _DROP:
        return None
    if word in _ALIASES:
        return _ALIASES[word]
    if word in _KEEP_PLURAL:
        return word
    singular = word
    if word.endswith("ies") and len(word) > 4:
        singular = word[:-3] + "y"
    elif word.endswith("ves"):
        singular = word[:-3] + "f"
    elif word.endswith("oes"):
        singular = word[:-2]
    elif word.endswith(("ches", "shes", "xes", "zes", "sses")):
        singular = word[:-2]
    elif word.endswith("s") and not word.endswith(("ss", "us", "is", "ics")):
        singular = word[:-1]
    singular = _ALIASES.get(singular, singular)
    from taxonomy_main import MAIN_MAP
    return MAIN_MAP.get(singular)


def classify(name: str, description: str = "", topics: list[str] | None = None) -> list[str]:
    """Return sorted list of ALL matching categories (multi-label).

    Matches curated keyword rules plus any of the flat general main categories
    whose name appears in the skill text. Compound categories (game-testing)
    match when all their words appear.
    """
    text = " ".join([name or "", description or "", " ".join(topics or [])]).lower()
    text = text.replace("-", " ").replace("_", " ")
    matched: set[str] = set()
    for category, keywords in RULES.items():
        for kw in keywords:
            pattern = r"(?<![a-z0-9])" + re.escape(kw) + r"(?![a-z0-9])"
            if re.search(pattern, text):
                matched.add(category)
                break
    words = set(re.findall(r"[a-z0-9]+", text))
    taxonomy = _taxonomy_set()
    for word in words:
        canon = canonical_category(word)
        if canon is None or canon not in taxonomy:
            continue
        if len(canon) < 3 and canon not in {"ui", "ux", "ai", "qa", "ml", "vr", "ar", "3d"}:
            continue
        matched.add(canon)
    return sorted(matched)
