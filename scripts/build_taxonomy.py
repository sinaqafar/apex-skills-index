"""Build the flat taxonomy: general main categories, NO subcategories,
and NO compound topics.

Owner requirements (2026-12-29; corrected 2026-12-30 to correct GENERAL topics like game/ui): flat main categories, no compound
category such as "game-testing". If a skill's topic is compound, it is placed
in BOTH single categories (game AND testing) via multi-label classification.
Every category here is therefore a single word with no hyphen.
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

# Additional single-word topics (human languages, places, sports, nature, food,
# instruments, professions, technology) so the list reaches 1,000 without any
# compound category.
EXTRA_SINGLE = """persian english arabic french german spanish italian portuguese russian chinese
japanese korean hindi urdu turkish dutch swedish norwegian danish finnish polish czech slovak
hungarian romanian bulgarian greek hebrew thai vietnamese indonesian malay filipino bengali
tamil telugu marathi gujarati punjabi kannada malayalam sinhala nepali pashto kurdish azerbaijani
uzbek kazakh kyrgyz tajik turkmen georgian armenian ukrainian belarusian lithuanian latvian
estonian croatian serbian bosnian albanian macedonian slovenian icelandic irish welsh catalan
basque galician swahili amharic hausa yoruba igbo zulu xhosa somali
iran iraq turkey egypt saudi qatar kuwait oman bahrain jordan lebanon syria yemen israel palestine
afghanistan pakistan india bangladesh nepal bhutan srilanka maldives china japan korea taiwan
mongolia vietnam thailand laos cambodia myanmar malaysia singapore indonesia philippines brunei
australia zealand fiji samoa tonga vanuatu solomon papua germany france italy spain portugal
britain ireland netherlands belgium luxembourg switzerland austria poland czechia slovakia hungary
romania bulgaria greece croatia serbia bosnia albania macedonia montenegro slovenia ukraine
belarus lithuania latvia estonia finland sweden norway denmark iceland russia georgia armenia
azerbaijan kazakhstan uzbekistan turkmenistan kyrgyzstan tajikistan canada mexico guatemala
honduras nicaragua costarica panama cuba jamaica haiti dominican bahamas barbados trinidad
colombia venezuela ecuador peru bolivia paraguay uruguay argentina chile brazil guyana suriname
morocco algeria tunisia libya sudan ethiopia eritrea djibouti somalia kenya tanzania uganda rwanda
burundi mozambique zambia zimbabwe botswana namibia angola nigeria ghana cameroon senegal mali
burkina niger chad gabon congo madagascar mauritius seychelles comoros
football soccer basketball volleyball handball tennis badminton squash tabletennis golf hockey
rugby cricket baseball softball boxing wrestling judo karate taekwondo fencing archery shooting
swimming diving surfing sailing rowing kayaking climbing hiking mountaineering skiing snowboarding
skating cycling running marathon triathlon gymnastics weightlifting powerlifting bodybuilding
yoga pilates dance ballet chess poker esports motorsport formula rally motocross skateboarding
piano guitar violin cello viola flute clarinet oboe bassoon trumpet trombone horn tuba saxophone
drums percussion harp organ accordion harmonica banjo mandolin ukulele oud tar setar santur daf
tonbak ney kamancheh dutar tanbur rabab sitar tabla mridangam veena sarod bansuri harmonium
dogs cats horses birds fish reptiles amphibians insects butterflies bees ants spiders snakes
lions tigers elephants giraffes zebras monkeys pandas koalas kangaroos penguins owls eagles
wolves bears deer rabbits turtles frogs sharks whales dolphins octopus jellyfish corals trees
flowers roses tulips sunflowers orchids cacti mushrooms herbs spices vegetables fruits grains
rice wheat corn potatoes tomatoes onions garlic peppers cucumbers carrots apples bananas oranges
grapes strawberries lemons mangoes pineapples avocados coffee tea chocolate honey milk cheese
bread pasta pizza burgers sushi kebab salads soups desserts cakes cookies icecream
 
anatomy physiology pathology pharmacology toxicology radiology cardiology neurology dermatology
ophthalmology pediatrics geriatrics oncology hematology endocrinology gastroenterology
nephrology pulmonology rheumatology urology gynecology obstetrics 
 ethics aesthetics logic metaphysics
epistemology theology mythology folklore poetry prose drama comedy tragedy satire romance mystery
thriller fantasy adventure biography memoir essay criticism rhetoric grammar
vocabulary pronunciation conversation listening speaking calligraphy painting
sculpture drawing sketching watercolor oilpainting digitalart pixelart vectorart collage pottery
ceramics glassblowing woodworking metalworking jewelry textiles weaving knitting crocheting sewing
embroidery quilting leatherwork papercraft origami scrapbooking
 trigonometry 
arithmetic fractions decimals percentages equations inequalities functions graphs matrices vectors
 integrals derivatives limits series sequences sets relations proofs theorems 
datastructures recursion sorting hashing stacks queues heaps tries
compilers interpreters parsers lexers assemblers linkers debuggers profilers emulators simulators
hypervisors virtualization networking protocols routing switching proxies
loadbalancers dhcp nat tls ssh ftp smtp http https websocket grpc mqtt kafka
rabbitmq elasticsearch solr lucene spark hadoop airflow dbt snowflake bigquery redshift
databricks tableau powerbi looker metabase zabbix nagios splunk 
jira confluence trello asana notion obsidian evernote todoist 
zoom teams meet webex skype signal viber imessage facetime
 
 mortgages loans creditcards bitcoin ethereum solana polygon
cardano polkadot avalanche chainlink uniswap opensea nft defi staking wallets exchanges
stocks bonds etfs mutualfunds futures options forex commodities derivatives hedging arbitrage
valuation mergers acquisitions ipo venturecapital privateequity hedgefunds pensions annuities
 sem ppc emailmarketing influencermarketing
affiliatemarketing contentmarketing socialmedia communitymanagement publicrelations crisiscommunication
 agile scrum kanban
waterfall lean sixsigma kaizen okr kpi backlog 
 compensation benefits diversity inclusion culture
 management mentoring mediation arbitration litigation 
 gdpr hipaa pci aria screenreaders 
subtitles internationalization
righttoleft bidirectional fonts logos illustrations transitions
interactions gestures tables charts maps timelines galleries
carousels modals tooltips dropdowns accordions tabs breadcrumbs pagination filters 
 signatures certificates keymanagement 
vault synchronization replication sharding partitioning 
 queuing batchprocessing websockets polling webhooks sdks
libraries runtimes engines marketplaces plugins extensions templates
 widgets reports exports imports uploads downloads sharing notifications
reminders tracing experimentation featureflags
 recommendations searchranking relevance quality 
unittesting integrationtesting e2etesting loadtesting stresstesting securitytesting 
accessibilitytesting visualtesting snapshot mocking stubbing fixtures coverage linting
formatting pairprogramming mobprogramming tdd bdd ddd cleancode solid
designpatterns monolith eventdriven cqrs eventsourcing
saga outbox circuitbreaker retries timeouts ratelimiting throttling backpressure idempotency
consistency availability partitiontolerance scalability reliability observability maintainability
portability interoperability extensibility modularity reusability testability deployability
""".split()


def build_categories() -> list[str]:
    """Base facets + curated general topics; compound concatenations removed."""
    from taxonomy_general import GENERAL
    seen: list[str] = []
    for facet in FACETS:
        for cat in facet:
            if "-" in cat or "/" in cat:
                continue
            if cat not in seen:
                seen.append(cat)
    words = set(seen) | set(GENERAL)
    def is_compound(w: str) -> bool:
        return any(w[:i] in words and w[i:] in words
                   for i in range(3, len(w) - 2))
    for cat in GENERAL:
        if "-" in cat or "/" in cat or cat in seen or is_compound(cat):
            continue
        seen.append(cat)
    from classify import canonical_category
    canonical: list[str] = []
    extra_general = """learning intelligence language voice tool search quality style
        color sound art visual novel card board party battle city farming dating
        indie vr ar technology machine detection recognition evaluation vector
        semantic anomaly medical drug discovery material weather fraud spam
        moderation maintenance inspection motion graphic concept digital pixel
        palette quest engine behavior monetization tower defense speed manager
        planner trainer owner creator analyst cookie trie headache potato
        tomato mango wolf cactus alzheimer tree""".split()
    for cat in seen + ["app", "agent", "skill"] + extra_general:
        canon = canonical_category(cat)
        if canon and canon not in canonical:
            canonical.append(canon)
    return canonical


def main() -> None:
    categories = build_categories()
    assert len(categories) >= 1500, len(categories)
    assert len(set(categories)) == len(categories)
    assert all("/" not in c for c in categories), "flat only: no subcategories"
    out = {
        "version": 4,
        "structure": "flat",
        "note": "General main topics only (like game, ui), flat, no subcategories, no compound topics. A skill may belong "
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
