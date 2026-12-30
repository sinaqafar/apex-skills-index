"""Curated GENERAL topics for the flat taxonomy (owner correction 2026-12-30:
categories must be correct, general topics like game and ui -- not obscure
objects or random nouns). Every entry is a single word, no hyphen, no slash.
Compound skill topics are placed in BOTH single categories by multi-label
classification (game-testing -> game + testing).
"""

TECH = """programming software hardware networking internet browsers websites applications
interfaces usability accessibility2 responsiveness performance scalability reliability availability
consistency security2 privacy encryption authentication authorization identity passwords tokens
sessions cookies caching queues messaging streaming2 realtime offline synchronization replication
sharding partitioning indexing2 searching ranking relevance recommendations personalization2
analytics telemetry logging2 monitoring2 alerting tracing profiling benchmarking optimization2
debugging2 refactoring testing2 automation2 deployment2 infrastructure2 containers2 virtualization2
orchestration serverless2 microservices monoliths apis2 sdks libraries frameworks2 runtimes
compilers interpreters parsers lexers assemblers linkers debuggers emulators simulators2
algorithms datastructures recursion sorting hashing2 stacks queues2 heaps tries graphs2 trees
databases2 schemas migrations2 backups2 recovery2 storage2 filesystems kernels drivers firmware
protocols routing switching proxies2 gateways firewalls2 vpn2 dns2 dhcp nat tls ssh ftp smtp
http https websocket grpc mqtt kafka rabbitmq elasticsearch solr lucene spark hadoop airflow
dbt snowflake bigquery redshift databricks tableau powerbi looker metabase zabbix nagios splunk
prometheus2 grafana2 sentry2 datadog2 nginx apache redis2 postgres mysql mongodb sqlite mariadb
cassandra dynamodb elasticsearch2 firebase2 supabase2 vercel2 netlify2 cloudflare2 aws2 azure2
gcp2 docker2 kubernetes2 terraform ansible2 jenkins gitlab2 github2 bitbucket2 jira confluence
trello asana notion obsidian evernote todoist slack discord telegram whatsapp signal zoom teams
meet webex skype vscode intellij pycharm webstorm androidstudio xcode figma2 sketch invision
framer webflow wordpress2 shopify2 magento woocommerce prestashop drupal joomla ghost medium
substack patreon gumroad stripe paypal2 checkout billing2 invoicing2 subscriptions2 marketplaces2
ecommerce2 retail2 wholesale2 inventory2 shipping2 logistics2 warehousing2 procurement2
""".split()

AI = """artificialintelligence machinelearning deeplearning neuralnetworks transformers diffusion
generativeai computervision objectdetection imageclassification facerecognition ocr2
speechrecognition texttospeech voicecloning naturallanguage sentimentanalysis
namedentityrecognition textclassification summarization translation2 questionanswering chatbots2
virtualassistants agents2 orchestration2 multiagent toolcalling functioncalling mcp prompting2
finetuning lora2 quantization2 modeldeployment modelevaluation embeddings2 vectorsearch
semanticsearch knowledgegraphs recommendersystems anomalydetection timeseries forecasting2
reinforcementlearning robotics2 autonomousvehicles drones medicalimaging bioinformatics2
genomics2 drugdiscovery materialsscience climatemodeling weatherforecasting frauddetection
spamdetection contentmoderation personalization3 dynamicpricing demandforecasting
predictivemaintenance qualityinspection llm2 rag2 vision2 speech2 audio2 image2 video2
music2 animation2 generation editing upscaling inpainting outpainting styletransfer
backgroundremoval transcription captioning2 dubbing2 voiceover2 summarization2 classification2
clustering2 regression forecasting3 prediction detection segmentation tracking2 recognition2
synthesis enhancement restoration colorization animation3 rigging motioncapture
""".split()

DESIGN_CREATIVE = """design2 ui2 ux2 graphicdesign webdesign appdesign gamedesign leveldesign
characterdesign worlddesign interiordesign productdesign industrialdesign fashiondesign
textiledesign jewelrydesign packagingdesign editorialdesign printdesign posterdesign logodesign
icondesign fontdesign typography2 illustration2 photography2 videography cinematography animation4
motiongraphics storytelling2 scriptwriting2 copywriting editing2 proofreading journalism2
publishing2 broadcasting2 podcasting streaming3 filmmaking directing producing acting2
screenwriting storyboarding conceptart digitalart pixelart vectorart watercolor oilpainting
drawing2 sketching painting2 sculpture2 ceramics2 pottery2 glassblowing woodworking metalworking
textiles2 weaving knitting crocheting sewing2 embroidery quilting leatherwork papercraft origami
scrapbooking calligraphy2 lettering branding2 identity2 colorpalette layout grids2 wireframes
prototypes mockups designsystems components icons illustrations2 stockphotos thumbnails banners
infographics2 presentations pitchdecks resumes portfolios2 galleries2 exhibitions2 museums2
theater2 opera2 ballet2 dance2 music3 composition songwriting beatmaking mixing2 mastering2
sounddesign voiceacting audiobooks2 podcasts2 radio2 television2 cinema2 anime2 manga2 comics2
novels2 poetry2 fiction2 nonfiction biography2 memoir2 essay2 criticism2 rhetoric2
""".split()

GAME = """game2 gaming2 gameplay leveldesign2 characterdesign2 worlddesign2 questdesign
inventorysystems combatsystems physicsengine proceduralgeneration npcbehavior gamemonetization
gameanalytics gametesting gameaudio gameart pixelart2 voxel2 action adventure2 roleplaying
strategy2 simulation2 puzzle2 platformer2 racing2 sports2 fighting2 shooter2 horror2 survival2
sandbox2 roguelike2 metroidvania2 visualnovel idlegame clicker2 towerdefense cardgame boardgame
partygame rhythmgames stealth2 battleroyale mmo2 moba2 fps2 tps2 rts2 turnbased citybuilder
farmingsim datingsim indiegame mobilegame browsergame vrgame argame esports2 unity2 unreal2
godot2 phaser2 pixijs2 threejs2 babylonjs2 blender2 multiplayer2 singleplayer coop pvp pve
leaderboards2 achievements quests2 loot2 crafting2 dungeons2 bosses2 guilds2 clans2 mods2
speedrunning streaming4 tournaments2
""".split()

BUSINESS = """business2 entrepreneurship startups2 management2 leadership2 strategy3 marketing2
sales2 advertising2 branding3 publicrelations communications2 socialmedia contentmarketing
emailmarketing seomarketing influencermarketing affiliatemarketing growthhacking analytics2
crm2 customersupport customersuccess leadgeneration conversion pricing2 productmanagement
projectmanagement programmanagement operations2 supplychain logistics3 procurement3 inventory3
manufacturing2 qualityassurance qualitycontrol humanresources recruiting2 hiring2 onboarding2
training2 compensation2 benefits2 culture2 diversity inclusion2 finance2 accounting2 auditing2
bookkeeping taxation2 payroll2 budgeting2 forecasting4 investing2 trading2 banking2 insurance2
realestate2 mortgages2 loans2 creditcards2 payments2 fintech2 legal2 contracts2 compliance2
intellectualproperty trademarks2 patents2 copyrights2 licensing2 litigation2 arbitration2
mediation2 negotiation2 consulting2 freelancing agencies2 outsourcing2 franchising2 ecommerce3
retail3 wholesale3 hospitality2 restaurants2 tourism2 travel2 airlines2 shipping3
transportation2 warehousing3 construction2 architecture2 engineering2 mining2 agriculture2
forestry2 fishing2 energy2 utilities2 telecommunications2 media3 entertainment2 publishing3
education2 healthcare2 pharmaceuticals2 biotechnology2 insurance3 government2 nonprofit2
charity2 military2 lawenforcement2 security3
""".split()

PROFESSIONS = """developer2 designer2 productmanager projectmanager datascientist dataanalyst
mlengineer devopsengineer qaengineer securityanalyst uxresearcher copywriter2 editor2
translator2 teacher2 tutor2 student2 researcher2 scientist2 doctor2 nurse2 lawyer2
accountant2 marketer2 salesperson2 recruiter2 hrmanager operationsmanager founder2 investor2
trader2 journalist2 photographer2 videographer2 musician2 artist2 architect2 engineer2
mechanic2 electrician2 plumber2 chef2 baker2 farmer2 realestateagent insuranceagent travelagent
eventplanner fitnesstrainer nutritionist2 therapist2 coach2 consultant2 freelancer2 agencyowner
streamer2 gamer2 contentcreator influencer2 podcaster2 author2 illustrator2 animator2
gamedeveloper leveldesigner sounddesigner actor2 actress director2 producer2 writer2 poet2
painter2 sculptor2 dancer2 singer2 composer2 conductor2 librarian2 archivist2 curator2
historian2 philosopher2 mathematician2 physicist2 chemist2 biologist2 geologist2 astronomer2
psychologist2 psychiatrist2 surgeon2 dentist2 pharmacist2 veterinarian2 optometrist2
physiotherapist2 dietitian2 paramedic2 firefighter2 policeofficer2 soldier2 pilot2 sailor2
driver2 carpenter2 mason2 painter3 roofer2 welder2 machinist2 technician2 programmer2
sysadmin networkengineer databaseadmin securityengineer cloudarchitect solutionarchitect
enterprisearchitect businessanalyst systemsanalyst qualityanalyst testengineer automationengineer
frontenddeveloper backenddeveloper fullstackdeveloper mobiledeveloper gamedeveloper2
webdeveloper softwareengineer hardwareengineer embeddedengineer firmwareengineer
""".split()

SCIENCE = """science2 physics2 chemistry2 biology2 astronomy2 geology2 meteorology2
oceanography2 ecology2 evolution2 genetics2 neuroscience2 sociology2 anthropology2
archaeology2 history2 geography2 linguistics2 philosophy2 mathematics2 statistics2
probability2 calculus2 algebra2 geometry2 topology2 combinatorics2 cryptography2
quantumcomputing relativity2 thermodynamics2 electromagnetism2 optics2 acoustics2
fluiddynamics materialsscience2 particlephysics astrophysics2 cosmology2 paleontology2
botany2 zoology2 microbiology2 immunology2 pharmacology2 epidemiology2 publichealth2
nutritionscience sportsscience cognitivescience behavioralscience economics2 politicalscience
psychology2 psychiatry2 anatomy2 physiology2 pathology2 toxicology2 radiology2 cardiology2
neurology2 dermatology2 ophthalmology2 pediatrics2 geriatrics2 oncology2 hematology2
endocrinology2 gastroenterology2 nephrology2 pulmonology2 rheumatology2 urology2 gynecology2
obstetrics2 biochemistry2 biophysics2 bioengineering2 biomechanics2 biotechnology3
environmentalscience climatescience earthscience spacescience planetaryscience
""".split()

LIFE = """health2 wellness2 fitness2 nutrition3 mentalhealth parenting2 pets2 fashion2 beauty2
travel3 home2 cooking2 recipes2 mealplanning groceryshopping homeorganization cleaningschedules
gardening2 plantcare petcare dogtraining catcare parentingtips babycare pregnancy2
weddingplanning birthdayplanning giftideas travelplanning flightbooking hotelbooking
itinerarydesign languagelearning exampreparation studyskills memorytraining speedreading
publicspeaking negotiation2 leadership2 communicationskills conflictresolution mindfulness2
meditation2 yoga2 strengthtraining running2 cycling2 swimming2 martialarts dance2 hiking2
camping2 fishing3 hunting2 survivalskills firstaid emergencypreparedness personalfinance
investingbasics retirementplanning taxplanning insuranceplanning estateplanning careerchange
resumewriting interviewpreparation salarynegotiation remotework digitalnomad minimalism2
productivity2 timemanagement taskmanagement notetaking journaling2 habitbuilding goalsetting
selfimprovement relationships2 dating marriage2 divorce2 childcare2 eldercare2
""".split()

SPORTS = """sports3 football2 soccer2 basketball2 volleyball2 handball2 tennis2 badminton2
squash2 tabletennis2 golf2 hockey2 rugby2 cricket2 baseball2 softball2 boxing2 wrestling2
judo2 karate2 taekwondo2 fencing2 archery2 shooting2 swimming3 diving2 surfing2 sailing2
rowing2 kayaking2 climbing2 mountaineering2 skiing2 snowboarding2 skating2 cycling3 running3
marathon2 triathlon2 gymnastics2 weightlifting2 powerlifting2 bodybuilding2 yoga3 pilates2
ballet3 chess2 poker2 esports3 motorsport2 formula2 rally2 motocross2 skateboarding2
snowboarding3 surfing3 climbing3 hiking3 camping3 fishing4 hunting3
""".split()

LANGUAGES_HUMAN = """persian2 english2 arabic2 french2 german2 spanish2 italian2 portuguese2
russian2 chinese2 japanese2 korean2 hindi2 urdu2 turkish2 dutch2 swedish2 norwegian2
danish2 finnish2 polish2 czech2 slovak2 hungarian2 romanian2 bulgarian2 greek2 hebrew2
thai2 vietnamese2 indonesian2 malay2 filipino2 bengali2 tamil2 telugu2 marathi2 gujarati2
punjabi2 kannada2 malayalam2 sinhala2 nepali2 pashto2 kurdish2 azerbaijani2 uzbek2 kazakh2
kyrgyz2 tajik2 turkmen2 georgian2 armenian2 ukrainian2 belarusian2 lithuanian2 latvian2
estonian2 croatian2 serbian2 bosnian2 albanian2 macedonian2 slovenian2 icelandic2 irish2
welsh2 catalan2 basque2 galician2 swahili2 amharic2 hausa2 yoruba2 igbo2 zulu2 xhosa2
somali2 translation3 localization2 internationalization2 subtitles2 grammar2 vocabulary2
pronunciation2 conversation2 listening2 speaking2 reading2 writing3
""".split()

COUNTRIES = """iran2 iraq2 turkey2 egypt2 saudi2 qatar2 kuwait2 oman2 bahrain2 jordan2
lebanon2 syria2 yemen2 israel2 palestine2 afghanistan2 pakistan2 india2 bangladesh2 nepal2
bhutan2 srilanka2 maldives2 china2 japan2 korea2 taiwan2 mongolia2 vietnam2 thailand2 laos2
cambodia2 myanmar2 malaysia2 singapore2 indonesia2 philippines2 brunei2 australia2 zealand2
fiji2 samoa2 tonga2 vanuatu2 solomon2 papua2 germany2 france2 italy2 spain2 portugal2
britain2 ireland2 netherlands2 belgium2 luxembourg2 switzerland2 austria2 poland2 czechia2
slovakia2 hungary2 romania2 bulgaria2 greece2 croatia2 serbia2 bosnia2 albania2 macedonia2
montenegro2 slovenia2 ukraine2 belarus2 lithuania2 latvia2 estonia2 finland2 sweden2
norway2 denmark2 iceland2 russia2 georgia2 armenia2 azerbaijan2 kazakhstan2 uzbekistan2
turkmenistan2 kyrgyzstan2 tajikistan2 canada2 mexico2 guatemala2 honduras2 nicaragua2
costarica2 panama2 cuba2 jamaica2 haiti2 dominican2 bahamas2 barbados2 trinidad2 colombia2
venezuela2 ecuador2 peru2 bolivia2 paraguay2 uruguay2 argentina2 chile2 brazil2 guyana2
suriname2 morocco2 algeria2 tunisia2 libya2 sudan2 ethiopia2 eritrea2 djibouti2 somalia2
kenya2 tanzania2 uganda2 rwanda2 burundi2 mozambique2 zambia2 zimbabwe2 botswana2 namibia2
angola2 nigeria2 ghana2 cameroon2 senegal2 mali2 burkina2 niger2 chad2 gabon2 congo2
madagascar2 mauritius2 seychelles2 comoros2 usa america2 europe2 asia2 africa2 oceania2
""".split()

GENERAL = (TECH + AI + DESIGN_CREATIVE + GAME + BUSINESS + PROFESSIONS + SCIENCE + LIFE +
           SPORTS + LANGUAGES_HUMAN + COUNTRIES)
GENERAL = [w.rstrip("0123456789") for w in GENERAL]

MORE_GENERAL = """acoustics2 aerodynamics algebra3 anatomy3 anthropology3 archaeology3
astronomy3 astrophysics3 bacteriology biochemistry2 bioengineering2 bioinformatics3 biology3
biomechanics2 biophysics2 biotechnology4 botany3 calculus3 cardiology3 cartography
cellbiology chemistry3 climatology cognition cosmology3 crystallography cybernetics cytology
demography dermatology3 ecology3 econometrics economics3 electrochemistry embryology
endocrinology3 entomology epidemiology3 epigenetics ergonomics ethnography evolution3
forensics3 genetics3 genomics3 geochemistry geodesy geography3 geology3 geophysics
geriatrics3 glaciology hematology3 herpetology histology horticulture hydrology ichthyology
immunology3 kinesiology limnology linguistics3 logic3 mammalogy mathematics3 meteorology3
microbiology3 mineralogy morphology mycology nanotechnology nephrology3 neurology3
neuroscience3 obstetrics3 oceanography3 oncology3 ophthalmology3 optics3 ornithology
osteology paleontology3 parasitology pathology3 pediatrics3 petrology pharmacology3
philosophy3 phonetics photochemistry physics3 physiology3 planetology pneumatics primatology
proteomics psychiatry3 psychology3 psychometrics pulmonology3 radiology3 relativity3
rheumatology3 seismology semantics semiotics sociology3 spectroscopy statistics3 stratigraphy
syntax systematics taxonomy tectonics thermodynamics3 toxicology3 trigonometry3 urology3
virology vulcanology zoology3
allergies2 alzheimers anxiety2 arthritis2 asthma2 autism2 cancer2 cardiovascular chronic
dementia2 depression2 diabetes2 diagnosis2 dialysis2 disability2 diseases2 disorders2 dosage2
emergency2 epilepsy2 fatigue2 fever2 fractures2 headaches2 hearing2 hepatitis2 hypertension2
immunity2 infections2 inflammation2 influenza2 injuries2 insomnia2 kidney2 liver2 lungs2
malaria2 measles2 melanoma2 menopause2 migraine2 obesity2 osteoporosis2 pain2 pneumonia2
pregnancy3 prevention2 prognosis2 rehabilitation2 respiratory schizophrenia2 screening2
seizures2 sleep2 stroke2 surgery2 symptoms2 therapy2 thyroid2 treatment2 tuberculosis2
tumors2 vaccines2 vision3 vitamins2 wellness2 wounds2
piano2 guitar2 violin2 cello2 viola2 flute2 clarinet2 oboe2 bassoon2 trumpet2 trombone2
horn2 tuba2 saxophone2 drums2 percussion2 harp2 organ2 accordion2 harmonica2 banjo2
mandolin2 ukulele2 oud2 tar2 setar2 santur2 daf2 tonbak2 ney2 kamancheh2 dutar2 tanbur2
rabab2 sitar2 tabla2 mridangam2 veena2 sarod2 bansuri2 harmonium2
dogs2 cats2 horses2 birds2 fish2 reptiles2 amphibians2 insects2 butterflies2 bees2 ants2
spiders2 snakes2 lions2 tigers2 elephants2 giraffes2 zebras2 monkeys2 pandas2 koalas2
kangaroos2 penguins2 owls2 eagles2 wolves2 bears2 deer2 rabbits2 turtles2 frogs2 sharks2
whales2 dolphins2 octopus2 jellyfish2 corals2 trees2 flowers2 roses2 tulips2 sunflowers2
orchids2 cacti2 mushrooms2 herbs2 spices2 vegetables2 fruits2 grains2 rice2 wheat2 corn2
potatoes2 tomatoes2 onions2 garlic2 peppers2 cucumbers2 carrots2 apples2 bananas2 oranges2
grapes2 strawberries2 lemons2 mangoes2 pineapples2 avocados2 coffee2 tea2 chocolate2 honey2
milk2 cheese2 bread2 pasta2 pizza2 burgers2 sushi2 kebab2 salads2 soups2 desserts2 cakes2
cookies2 icecream2
ethics2 aesthetics2 logic3 metaphysics2 epistemology2 theology2 mythology2 folklore2 poetry3
prose2 drama2 comedy2 tragedy2 satire2 romance2 mystery2 thriller2 fantasy2 adventure3
biography3 memoir3 essay3 criticism3 rhetoric3 grammar3 vocabulary3 pronunciation3
conversation3 listening3 speaking3 calligraphy3 painting3 sculpture3 drawing3 sketching3
watercolor3 collage2 pottery3 ceramics3 glassblowing3 woodworking3 metalworking3 jewelry2
textiles3 weaving3 knitting3 crocheting3 sewing3 embroidery3 quilting3 leatherwork3
papercraft3 origami3 scrapbooking3
accounting3 acquisitions2 advertising3 affiliates2 agreements2 arbitration3 assets2 auctions2
auditing3 banking3 bankruptcy2 benefits3 billing3 bonds2 branding4 budgets2 capital2
certificates2 commissions2 commodities2 companies2 compensation3 competition2 compliance3
consulting3 contracts3 copyrights3 corporate costs2 credit2 currencies2 debt2 deficits2
demand2 deposits2 derivatives2 discounts2 dividends2 employees2 employers2 enterprises2
equities2 escrow2 estates2 exchanges2 expenses2 exports2 finance3 fiscal2 franchises2
futures2 governance2 grants2 growth2 hedging2 imports2 income2 inflation2 insurance4
interest2 inventory4 investments2 invoices2 leases2 lending2 liabilities2 licensing3 liens2
liquidity2 litigation3 loans3 logistics4 losses2 markets2 mergers2 monopolies2 mortgages3
negotiations2 options2 outsourcing2 partnerships2 patents3 payroll3 pensions2 permits2
portfolios2 pricing3 procurement3 profits2 property2 proposals2 prospects2 purchasing2
quotas2 receipts2 recession2 refunds2 regulations2 rent2 resources2 retirement3 revenue2
risks2 royalties2 salaries2 savings2 securities2 shareholders2 shares2 subsidies2 supply2
tariffs2 taxation3 tenders2 trademarks3 transactions2 treasury2 unemployment2 unions2
valuation2 venture2 wages2 warranty2
""".split()
MORE_GENERAL = [w.rstrip("0123456789") for w in MORE_GENERAL]
GENERAL = GENERAL + MORE_GENERAL
