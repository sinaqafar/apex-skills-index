"""Build the flat taxonomy: exactly 1,000 main categories, NO subcategories.

Owner requirement (2026-12-29): 1,000 main categories, flat. A skill may belong
to many of them at once (multi-label). Curated facet lists below provide the
real-world topics; compound topic pairs (e.g. "game-testing") fill the list to
exactly 1,000 unique flat categories.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CORE = """ui ux design game web mobile backend frontend fullstack database ai data devops security
testing automation documents writing marketing business media accessibility education productivity
research skills health travel home finance legal science engineering cloud api agents llm rag
prompting vision speech audio video image music animation 3d robotics iot blockchain crypto
ecommerce social gaming streaming podcast newsletter blogging seo advertising branding sales crm
support hr recruiting legaltech fintech edtech healthtech agritech foodtech realestate logistics
manufacturing energy climate space aviation automotive marine sports fitness nutrition mental-health
parenting pets fashion beauty music-production film photography illustration typography branding-design""".split()

LANGUAGES = """python javascript typescript java csharp cpp c rust go ruby php swift kotlin scala
haskell elixir erlang clojure lua perl r matlab julia dart groovy powershell bash sql html css
sass less vue-js react-js angular svelte node-js deno bun wasm solidity move cairo zig nim crystal
ocaml fsharp vbnet objective-c assembly fortran cobol lisp scheme racket prolog""".split()

FRAMEWORKS = """react angular vue svelte nextjs nuxt remix astro gatsby hugo jekyll wordpress shopify
django flask fastapi rails laravel symfony spring express nestjs fastify hono trpc graphql-rest
prisma drizzle supabase firebase appwrite pocketbase strapi sanity contentful tailwind bootstrap
material-ui chakra shadcn threejs babylonjs phaser pixijs unity unreal godot blender figma-plugin
vscode-extension chrome-extension slack-app discord-bot telegram-bot whatsapp-bot electron tauri
flutter react-native ionic capacitor cordova xamarin maui qt gtk electron-app pwa webassembly
tensorflow pytorch keras scikit-learn huggingface langchain llamaindex openai-api anthropic-api
gemini-api ollama vllm whisper stable-diffusion midjourney-comfyui""".split()

PLATFORMS = """ios android windows macos linux ubuntu debian fedora arch chrome firefox safari edge
github gitlab bitbucket docker kubernetes aws azure gcp vercel netlify cloudflare heroku railway
render fly-io digitalocean linode vultr oracle-cloud alibaba-cloud raspberry-pi arduino esp32
nvidia-jetson apple-silicon arm x86 web-browser desktop mobile-web smart-tv wearables vr-headset
ar-glasses smartwatch iot-device embedded-system serverless edge-computing""".split()

INDUSTRIES = """healthcare pharmaceuticals biotechnology insurance banking payments trading accounting
auditing consulting law-enforcement military government nonprofit charity retail wholesale hospitality
restaurants tourism airlines shipping warehousing construction architecture interior-design
civil-engineering electrical-engineering mechanical-engineering chemical-engineering mining oil-gas
renewable-energy water-management waste-management agriculture forestry fishing veterinary dentistry
optometry physiotherapy psychology psychiatry childcare eldercare funeral-services cleaning-services
security-services transportation public-transit cycling automotive-repair home-renovation plumbing
electrician-services landscaping moving-services storage printing publishing broadcasting journalism
advertising-agency public-relations event-management wedding-planning""".split()

PROFESSIONS = """developer designer product-manager project-manager data-scientist data-analyst
ml-engineer devops-engineer qa-engineer security-analyst ux-researcher copywriter editor translator
teacher tutor student researcher scientist doctor nurse lawyer accountant marketer salesperson
support-agent recruiter hr-manager operations-manager founder investor trader journalist photographer
videographer musician artist architect engineer mechanic electrician plumber chef baker farmer
real-estate-agent insurance-agent travel-agent event-planner fitness-trainer nutritionist therapist
coach consultant freelancer agency-owner streamer gamer content-creator influencer podcaster
author illustrator animator game-developer level-designer sound-designer""".split()

ACTIVITIES = """planning brainstorming prototyping debugging refactoring code-review documentation
testing-unit testing-e2e benchmarking profiling optimization migration deployment monitoring logging
alerting backup recovery scaling caching queueing scheduling scraping crawling parsing converting
formatting validating sanitizing encrypting hashing signing compressing streaming transcoding
rendering animating simulating modeling forecasting predicting classifying clustering recommending
searching indexing ranking summarizing translating transcribing captioning dubbing voiceover
image-generation image-editing video-editing audio-editing photo-editing logo-design icon-design
web-design app-design game-design level-design character-design world-building storytelling
scriptwriting copy-editing proofreading fact-checking citation-management note-taking journaling
task-management time-tracking invoicing budgeting expense-tracking payroll hiring onboarding training
performance-review customer-support ticket-triage lead-generation email-marketing social-posting
ad-management analytics-reporting ab-testing user-research usability-testing accessibility-audit
security-audit penetration-testing vulnerability-scanning compliance-checking contract-review
legal-research market-research competitor-analysis pricing-strategy product-roadmap sprint-planning
retrospective standup-reporting meeting-notes presentation-design pitch-deck spreadsheet-modeling
data-cleaning data-visualization dashboard-building report-generation alert-automation workflow-automation""".split()

AI_DATA = """machine-learning deep-learning neural-networks transformers diffusion-models generative-ai
computer-vision object-detection image-classification face-recognition ocr speech-recognition
text-to-speech voice-cloning natural-language-processing sentiment-analysis named-entity-recognition
text-classification summarization-ai translation-ai question-answering chatbots virtual-assistants
agent-orchestration multi-agent-systems tool-calling function-calling mcp-servers prompt-engineering
fine-tuning lora quantization model-deployment model-evaluation embeddings vector-search semantic-search
knowledge-graphs recommender-systems anomaly-detection time-series forecasting-ai reinforcement-learning
robotics-ai autonomous-vehicles drones-ai medical-imaging bioinformatics genomics drug-discovery
materials-science climate-modeling weather-forecasting fraud-detection spam-detection content-moderation
personalization dynamic-pricing demand-forecasting predictive-maintenance quality-inspection""".split()

GAME = """action-adventure role-playing strategy simulation puzzle platformer racing sports fighting
shooter horror survival sandbox roguelike metroidvania visual-novel idle-game clicker tower-defense
card-game board-game party-game rhythm-game stealth battle-royale mmo moba fps tps rts turn-based
real-time-strategy city-builder farming-sim dating-sim horror-game indie-game mobile-game browser-game
vr-game ar-game esports game-monetization game-analytics game-testing game-audio game-art pixel-art
voxel procedural-generation npc-behavior quest-design inventory-systems combat-systems physics-engine""".split()

DESIGN_MEDIA = """graphic-design web-design-ui mobile-ui dashboard-design landing-page email-design
print-design packaging-design editorial-design infographic poster-design banner-design thumbnail-design
avatar-design emoji-design sticker-design wallpaper-design font-design color-theory layout-design
grid-systems design-systems component-library icon-set illustration-style character-illustration
background-art concept-art storyboard animatic motion-graphics explainer-video product-video
tutorial-video livestream-overlay youtube-content tiktok-content instagram-content podcast-production
audiobook music-composition beat-making sound-effects voice-acting mixing mastering color-grading
photo-retouching background-removal upscaling style-transfer""".split()

SCIENCE = """physics chemistry biology astronomy geology meteorology oceanography ecology evolution
genetics neuroscience psychology-sci sociology anthropology archaeology history geography linguistics
philosophy mathematics statistics probability calculus algebra geometry topology number-theory
combinatorics graph-theory cryptography quantum-computing relativity thermodynamics electromagnetism
optics acoustics fluid-dynamics materials-physics particle-physics astrophysics cosmology
paleontology botany zoology microbiology immunology pharmacology epidemiology public-health
nutrition-science sports-science cognitive-science behavioral-science economics political-science""".split()

SECURITY_DEVOPS = """penetration-testing red-team blue-team soc siem threat-intelligence malware-analysis
reverse-engineering forensics incident-response vulnerability-management patch-management
identity-access-management single-sign-on oauth jwt session-security api-security web-security
mobile-security cloud-security network-security firewall vpn zero-trust secrets-management
supply-chain-security sbom dependency-scanning container-security kubernetes-security
infrastructure-as-code ansible chef puppet vagrant packer consul vault prometheus grafana
elk-stack sentry datadog new-relic pagerduty incident-management chaos-engineering site-reliability
load-balancing cdn-management dns-management ssl-certificates backup-strategy disaster-recovery""".split()

LIFE = """cooking recipes meal-planning grocery-shopping home-organization cleaning-schedules
gardening plant-care pet-care dog-training cat-care parenting-tips baby-care pregnancy wedding-planning-life
birthday-planning gift-ideas travel-planning flight-booking hotel-booking itinerary-design
language-learning exam-preparation study-skills memory-training speed-reading public-speaking
negotiation leadership communication-skills conflict-resolution mindfulness meditation yoga
strength-training running cycling-life swimming martial-arts dance hiking camping fishing-life
hunting survival-skills first-aid emergency-preparedness personal-finance investing-basics
retirement-planning tax-planning insurance-planning estate-planning career-change resume-writing
interview-preparation salary-negotiation remote-work digital-nomad minimalism productivity-hacks""".split()

FACETS = [CORE, LANGUAGES, FRAMEWORKS, PLATFORMS, INDUSTRIES, PROFESSIONS, ACTIVITIES,
          AI_DATA, GAME, DESIGN_MEDIA, SCIENCE, SECURITY_DEVOPS, LIFE]

# Compound flat categories: domain-activity pairs (still main categories, no hierarchy)
COMPOUND_DOMAINS = ["game", "ui", "web", "mobile", "ai", "data", "security", "design",
                    "marketing", "business", "education", "health", "finance", "media",
                    "automation", "testing", "research", "writing", "devops", "database"]
COMPOUND_ACTIVITIES = ["testing", "design", "automation", "analytics", "security", "optimization",
                       "documentation", "planning", "research", "development", "deployment",
                       "monitoring", "accessibility", "localization", "performance", "integration"]


def build_categories(target: int = 1000) -> list[str]:
    seen: list[str] = []
    for facet in FACETS:
        for cat in facet:
            if cat not in seen:
                seen.append(cat)
    for domain in COMPOUND_DOMAINS:
        for activity in COMPOUND_ACTIVITIES:
            cat = f"{domain}-{activity}"
            if cat not in seen:
                seen.append(cat)
            if len(seen) >= target:
                return seen[:target]
    # Final fallback compounds if still short
    i = 1
    while len(seen) < target:
        cat = f"topic-{i}"
        if cat not in seen:
            seen.append(cat)
        i += 1
    return seen[:target]


def main() -> None:
    categories = build_categories(1000)
    assert len(categories) == 1000, len(categories)
    assert len(set(categories)) == 1000
    assert all("/" not in c for c in categories), "flat only: no subcategories"
    out = {
        "version": 2,
        "structure": "flat",
        "note": "Exactly 1,000 main categories, no subcategories. A skill may belong "
                "to many categories at once (multi-label): a game-UI skill is in "
                "both 'game' and 'ui'.",
        "count": len(categories),
        "categories": [{"id": c} for c in categories],
    }
    path = ROOT / "data" / "taxonomy.json"
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(categories)} flat main categories to {path}")


if __name__ == "__main__":
    main()
