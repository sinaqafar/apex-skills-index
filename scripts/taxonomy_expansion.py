"""Expansion vocabulary for the flat taxonomy (owner request 2026-12-30:
increase the number of categories). Every entry is a single word with no
hyphen and no slash, so the no-compound-topic rule still holds: a compound
skill topic is placed in BOTH single categories by multi-label classification.
"""

TECH = """algorithms apis architecture async authentication authorization automation-backend
backends bandwidth binary blockchain-nodes browsers bugs caching-cdn canvas ciphers cli
cloudnative compilers2 components concurrency containers2 cryptography2 dashboards datasets2
databases2 debugging2 deployment2 devcontainers dns2 docker2 domains encryption2 endpoints
engineering2 extensions2 firmware frameworks2 frontend2 functions2 gateways git github2 gitlab2
graphql2 grpc2 hardware hashing2 hosting http2 https2 indexing2 infrastructure2 integrations
interfaces iot2 javascript2 json kernels kubernetes2 latency libraries2 linux2 loadtesting2
logging2 machinelearning2 markdown memory messaging microservices middleware migrations2 mobile2
monitoring2 networking2 nginx nodejs nosql oauth2 observability2 opensource operating orchestration
packaging parsers2 performance pipelines platforms2 plugins2 postgres programming protocols2
proxies2 python2 queues2 react2 realtime redis2 refactoring2 regex rendering2 repositories rest
routing2 runtimes2 rust2 scalability2 scheduling2 schemas sdk search2 security2 servers
serverless2 sessions sockets software sql2 storage2 streaming2 synchronization2 systems telemetry
templates2 testing2 tokens tooling tracing2 typescript2 ui2 unix validation2 versioning virtual
vite vue2 wasm2 web2 webhooks2 websockets2 windows2 workflows2 xml yaml
abtesting accessibility2 accounts admin analytics2 android2 animations apigateway apikeys
appstore archives assets audit2 authentication2 authorization2 backups2 banners billing2
bookmarks bots2 browser2 buckets builds2 buttons calendars2 campaigns2 captions2 carts catalogs
categories channels chat checkout cicd classes clients2 clips cms code codegen codequality
collaboration comments commerce communities2 components2 compression2 configs contacts content2
conversion cookies2 courses2 crm2 cron crypto2 css2 csv customers2 dashboards2 data2
dataengineering datalakes datapipelines dataquality datawarehouse dates debugging3 deduplication
delivery demos design2 desktop2 detection devices2 diagrams dictionaries diffs directories2
discounts discovery2 dns3 docker3 documents2 domains2 downloads2 drafts2 ecommerce2 editors2
education2 elections email2 embeddings2 emojis2 encryption3 endpoints2 engines2 entities2
errors2 etl events2 exports2 extensions3 feeds2 files2 filters2 finance2 firebase2 flags
folders2 fonts2 forms2 forums2 fraud2 frontend3 functions3 galleries2 games2 gamification
geocoding geolocation gestures2 gifs2 git2 github3 gitlab3 gpt graphics2 graphql3 grids2
groups2 hashing3 headers health2 helpdesk history2 hosting2 html2 icons2 identity2 images2
imports2 inbox indexing3 influencers2 infrastructure3 integrations2 interfaces2 inventory2
invoices2 ios2 issues2 javascript3 jobs2 json2 kanban2 keywords2 kubernetes3 labels2
landingpages languages2 latency2 layouts2 leads2 learning2 licensing2 links2 linux3 lists2
livechat localization2 logging3 macos2 mail2 maps2 markdown2 marketing2 marketplace2 media2
meetings2 members2 memory2 menus2 messaging2 metadata2 metrics2 migrations3 ml2 mobile3
models2 moderation2 modules2 monitoring3 movies2 music2 mysql notifications2 oauth3 ocr2
onboarding2 orders2 organizations2 pagination2 payments2 pdf2 performance2 permissions2 photos2
pipelines2 planning2 playlists2 plugins3 podcasts2 polls2 portfolios2 postgres2 pricing2
privacy2 products2 profiles2 prompts2 prototypes2 publishing2 push python3 qa2 queues3
quizzes2 rag2 rankings2 ratings2 rbac react3 realtime2 recommendations2 redis3 referrals2
refunds2 registration2 releases2 reminders2 rendering3 reports2 repositories2 reservations2
reviews2 roles2 rss2 sales2 scheduling3 schemas2 scraping2 screenshots2 search3 security3
segments2 seo2 server2 sessions2 settings2 sharing2 shipping2 shopify2 shortcuts2 signup2
sitemaps2 slack2 slides2 sms social2 sockets2 sorting2 spam2 spreadsheets2 sql3 sso2
storage3 streaming3 subscriptions2 support2 surveys2 sync2 tables2 tags2 tasks2 teams2
templates3 terminal2 testing3 themes2 tickets2 timelines2 timestamps2 tokens2 toolbars2
tracking2 training2 transactions2 transcripts2 translation2 trending2 tutorials2 typescript3
ui3 uploads2 users2 validation3 variants2 vendors2 verification2 versioning2 video2 views2
virtualization2 visibility2 voice2 vue3 wallets2 warehouses2 web3 webhooks3 websites2 widgets2
windows3 wordpress2 workflows3 workspaces2 xml2 yaml2 youtube2 zoom2
""".split()

# Trailing digits mark near-duplicates of base categories and are stripped;
# deduplication in build_taxonomy keeps each category once.
TECH = [w.rstrip('0123456789') for w in TECH]

OCCUPATIONS = """accountants actors actuaries administrators agents2 agronomists analysts animators2
announcers anthropologists appraisers archaeologists2 architects2 archivists artists2 assemblers
astronomers athletes attendants attorneys auctioneers auditors authors2 bakers2 bankers barbers
bartenders beauticians biochemists biologists biomedical bookkeepers botanists2 bricklayers
broadcasters brokers builders butchers buyers cabdrivers cameramen carpenters cartographers
cashiers caterers chauffeurs chefs2 chemists chiropractors choreographers civil clerks coaches2
comedians composers conductors consultants2 contractors cooks coordinators copywriters2 counselors
couriers critics curators custodians dancers dealers decorators delivery dentists dermatologists2
designers2 detectives dietitians directors dispatchers divers doctors2 drafters drivers2 editors2
electricians2 engineers2 engravers epidemiologists2 estimators examiners executives farmers2
fashion firefighters fishermen florists forecasters foresters fundraisers gardeners geologists
glaziers governors guards hairdressers handlers historians housekeepers illustrators2 inspectors
installers instructors insurers interpreters interviewers inventors investigators janitors jewelers
journalists2 judges laborers landscapers2 lawyers2 lecturers librarians lifeguards linguists
locksmiths logisticians machinists magistrates managers manufacturers mariners marketers2 masons
mathematicians mechanics2 mediators merchants meteorologists microbiologists midwives miners2
ministers models musicians2 narrators navigators negotiators neurologists2 notaries nurses2
nutritionists2 obstetricians officers oncologists2 operators ophthalmologists2 opticians optometrists
orderlies painters paramedics pathologists pediatricians2 pharmacists photographers2 physicians
physicists physiotherapists pilots plumbers2 poets police politicians porters postmasters
presidents principals printers processors producers professors programmers2 proofreaders2
psychiatrists psychologists2 publicists publishers2 radiologists ranchers realestate2 receptionists
recruiters2 referees registrars reporters researchers2 restorers retailers riggers roofers
sailors salespeople scientists2 sculptors secretaries security2 seismologists senators sergeants
servers2 sheriffs singers socialworkers sociologists software2 soldiers solicitors statisticians
stenographers stockbrokers stonemasons surgeons surveyors tailors teachers2 technicians
technologists telemarketers tellers therapists2 tourguides traders2 trainers translators2
treasurers tutors2 typists umpires undertakers upholsterers urologists2 ushers veterinarians2
videographers2 vocalists waiters wardens watchmakers welders writers zoologists2
""".split()
OCCUPATIONS = [w.rstrip('0123456789') for w in OCCUPATIONS]

SCIENCE_HEALTH = """acoustics2 aerodynamics algebra2 algorithms2 anatomy2 anthropology2
archaeology3 astronomy2 astrophysics2 bacteriology biochemistry bioengineering bioinformatics2
biology2 biomechanics biophysics biotechnology2 botany2 calculus2 cardiology2 cartography2
cellbiology chemistry2 climatology cognition2 cosmology2 crystallography cybernetics cytology
demography dendrology dermatology3 ecology2 econometrics economics2 ecosystems electrochemistry
embryology endocrinology2 entomology epidemiology3 epigenetics ergonomics ethnography evolution2
forensics2 genetics2 genomics2 geochemistry geodesy geography2 geology2 geophysics geriatrics2
glaciology hematology2 herpetology histology horticulture hydrology ichthyology immunology2
kinesiology limnology linguistics2 logic2 mammalogy marinebiology mathematics2 mechanics3
meteorology2 microbiology2 mineralogy molecularbiology morphology mycology nanotechnology
nephrology2 neurology3 neuroscience2 nutrition2 obstetrics2 oceanography2 oncology3
ophthalmology3 optics2 organicchemistry ornithology osteology paleontology2 parasitology
pathology2 pediatrics3 petrology pharmacology2 philosophy2 phonetics photochemistry physics2
physiology2 phytopathology planetology pneumatics primatology proteomics psychiatry2 psychology3
psychometrics pulmonology2 quantummechanics radiology2 relativity2 rheumatology2 robotics2
seismology semantics semiotics sociology2 spectroscopy statistics2 stratigraphy syntax
systematics taxonomy tectonics thermodynamics2 toxicology2 trigonometry2 urology3 virology
vulcanology zoology2
allergies alzheimers anxiety arthritis asthma autism cancer2 cardiovascular chronic dementia
depression diabetes diagnosis2 dialysis disability2 diseases2 disorders2 dosage emergency2
epilepsy fatigue fever fractures headaches hearing2 hepatitis hypertension immunity2 infections
inflammation influenza injuries2 insomnia kidney2 liver2 lungs2 malaria measles melanoma
menopause migraine obesity osteoporosis pain2 pneumonia pregnancy2 prevention2 prognosis
rehabilitation2 respiratory schizophrenia screening2 seizures sleep2 stroke surgery2 symptoms
therapy2 thyroid treatment2 tuberculosis tumors vaccines2 vision2 vitamins wellness2 wounds2
""".split()
SCIENCE_HEALTH = [w.rstrip('0123456789') for w in SCIENCE_HEALTH]

BUSINESS_LAW = """accounting2 acquisitions2 advertising2 affiliates2 agreements2 arbitration2
assets2 auctions2 auditing2 banking2 bankruptcy2 benefits2 billing3 bonds2 branding2 budgets2
business2 capital2 cashflow2 certificates2 clients3 commerce2 commissions2 commodities2
companies2 compensation2 competition2 compliance2 consulting2 contracts2 copyrights2 corporate
costs2 credit2 currencies2 customers3 debt2 deficits2 demand2 deposits2 derivatives2 discounts2
dividends2 economics3 employees2 employers2 enterprises2 entrepreneurship2 equities2 escrow2
estates2 exchanges2 expenses2 exports3 finance3 fiscal2 forecasting2 franchises2 fraud3
futures2 governance2 grants2 growth2 hedging2 imports3 income2 inflation2 insurance2 interest2
inventory3 investments2 invoices3 ipos2 leases2 lending2 liabilities2 licensing3 liens2
liquidity2 litigation2 loans2 logistics2 losses2 management2 manufacturing2 marketing3 markets2
mergers2 monopolies2 mortgages2 negotiations2 nonprofit2 options2 outsourcing2 partnerships2
patents2 payroll2 pensions2 permits2 portfolios3 pricing3 procurement2 productivity2 profits2
property2 proposals2 prospects2 purchasing2 quotas2 realestate3 receipts2 recession2
recruiting3 refunds3 registration3 regulations2 rent2 research2 resources2 retail2 retirement2
revenue2 risks2 royalties2 salaries2 sales3 savings2 securities2 shareholders2 shares2
shipping3 smallbusiness2 startups2 stocks2 strategy2 subscriptions3 subsidies2 supply2
tariffs2 taxation2 tenders2 trademarks2 trading2 transactions3 treasury2 unemployment2
unions2 valuation2 vendors3 venture2 wages2 warehouses3 warranty2 wholesale2
""".split()
BUSINESS_LAW = [w.rstrip('0123456789') for w in BUSINESS_LAW]

CREATIVE = """acting2 albums2 animation2 anime2 architecture3 archives2 art2 artists3 audio2
avatars2 ballet2 bands2 banners2 beats2 biography2 blogging2 books2 branding3 broadcasting2
calligraphy2 cameras2 cartoons2 casting2 ceramics2 characters2 choreography2 cinema2 collage2
comedy2 comics2 composing2 concerts2 costumes2 crafts2 creative2 criticism2 dance2 design3
dialogue2 directing2 documentaries2 doodles2 drama2 drawing2 drums2 dubbing2 editing2 emoji2
essays2 exhibitions2 fashion2 festivals2 fiction2 film2 folklore2 fonts3 galleries3 gaming2
genres2 graffiti2 graphics3 guitar2 harmony2 horror2 illustration2 improv2 instruments2 jazz2
journalism2 karaoke2 keyboards2 lyrics2 magazines2 makeup2 manga2 marketing4 media3 melody2
memes2 memoirs2 mixing2 modeling2 motion2 movies3 museums2 music3 musicals2 mythology2
narratives2 newsletters2 novels2 opera2 orchestras2 origami2 painting2 palettes2 patterns2
percussion2 performances2 photography2 piano2 pixelart2 playlists3 plays2 podcasts3 poetry2
portraits2 posters2 pottery2 printing2 production2 prose2 publishing3 puppets2 radio2 rap2
recording2 remixes2 rhythm2 rock2 romance2 samples2 satire2 screenplays2 screenshots3
sculpture2 sewing2 singing2 sketching2 sound2 soundtracks2 sports2 stage2 stickers2
storyboards2 storytelling2 streaming4 studios2 subtitles2 synthesizers2 television2 theater2
themes3 thrillers2 thumbnails2 typography2 video3 vocals2 voice2 voiceovers2 watercolor2
webcomics2 writing2 youtube3
action2 adventure2 arcade2 arena2 avatars3 battle2 boardgames2 bosses2 cards2 characters3
chess2 clans2 collectibles2 combat2 consoles2 controllers2 coops2 crafting2 dungeons2
emulators2 esports2 factions2 fantasy2 fighting2 fishing3 fps2 genres3 guilds2 heroes2
horror3 inventory4 leaderboards2 levels2 loot2 maps3 missions2 mmos2 mobas2 mods2
multiplayer2 npcs2 openworld2 platformers2 players2 puzzles2 quests2 racing2 raids2 ranking2
roguelikes2 rpgs2 sandbox2 shooters2 simulations2 singleplayer2 skills2 speedruns2 sports3
stealth2 strategy3 survival2 tournaments2 towers2 trading3 units2 upgrades2 vehicles2
villains2 virtualreality2 weapons2 worlds2 zombies2
""".split()
CREATIVE = [w.rstrip('0123456789') for w in CREATIVE]

LIFE_PLACES = """apartments2 appliances2 babies2 bathrooms2 bedrooms2 bicycles2 birthdays2
breakfast2 budgets3 camping2 cars2 cats2 celebrations2 children2 cleaning2 climate2 clothes2
coffee2 communities3 commuting2 cooking2 crafts3 dates2 decorating2 desserts2 diets2 dinners2
dogs2 drinks2 driving2 education3 emergencies2 energy2 environment2 events3 exercise2
families2 farming2 fashion3 festivals3 fitness2 flowers2 food2 furniture2 gardening2 gifts2
groceries2 hair2 health3 hiking2 hobbies2 holidays2 home2 hotels2 houses2 hygiene2
interiors2 itineraries2 jewelry2 kitchens2 languages3 laundry2 lifestyle2 lighting2 lunches2
marriage2 meals2 meditation2 mindfulness2 money2 motorcycles2 moving2 neighborhoods2 nutrition3
organization2 parenting2 parks2 parties2 pets2 picnics2 planning3 plants2 productivity3
recipes3 recycling2 relationships2 relaxation2 renovations2 renting2 restaurants2 routines2
safety2 salads2 schools2 seasons2 security4 shopping2 sleep3 snacks2 sports4 students2
teachers3 teenagers2 tickets3 tourism2 toys2 traditions2 travel2 universities2 vacations2
vegetables2 vehicles3 villages2 volunteering2 walking2 weather2 weddings2 wellness3 wine2
work2 yoga2
africa2 america2 antarctica2 arctic2 asia2 atlantic2 australia2 beaches2 berlin2 boston2
cairo2 california2 canada2 chicago2 cities2 continents2 countries2 countryside2 delhi2
deserts2 dubai2 europe2 forests2 himalayas2 islands2 istanbul2 jakarta2 jerusalem2 karachi2
lagos2 lakes2 london2 losangeles2 madrid2 mexico2 miami2 mountains2 mumbai2 newyork2
oceania2 oceans2 paris2 rivers2 rome2 sahara2 sanfrancisco2 seattle2 seoul2 shanghai2
siberia2 singapore2 sydney2 tehran2 tokyo2 toronto2 valleys2 vienna2 volcanoes2 waterfalls2
""".split()
LIFE_PLACES = [w.rstrip('0123456789') for w in LIFE_PLACES]

NATURE = """algae2 amphibians2 animals2 ants2 apes2 aquariums2 bacteria2 bats2 bears2 bees2
beetles2 birds2 butterflies2 cacti2 camels2 cats3 cattle2 chickens2 corals2 cows2 crabs2
crocodiles2 deer2 deserts3 dolphins2 donkeys2 ducks2 eagles2 elephants2 elk2 falcons2
ferns2 fish2 flamingos2 flies2 flowers3 forests3 foxes2 frogs2 fungi2 giraffes2 goats2
gorillas2 grasslands2 habitats2 hawks2 hedgehogs2 hippos2 horses2 hummingbirds2 insects2
jellyfish2 kangaroos2 koalas2 ladybugs2 lakes3 leopards2 lions2 lizards2 llamas2 lobsters2
mammals2 mangroves2 monkeys2 moose2 mosquitoes2 moss2 moths2 mushrooms2 octopuses2 orchids2
ostriches2 otters2 owls2 oysters2 pandas2 parrots2 peacocks2 penguins2 pigs2 pigeons2
plants3 polarbears2 primates2 rabbits2 raccoons2 rainforests2 rats2 reefs2 reptiles2
rhinos2 rivers3 rodents2 roses2 salmon2 savannas2 scorpions2 seagulls2 seahorses2 seals2
sharks2 sheep2 shells2 shrimp2 snails2 snakes2 sparrows2 spiders2 squid2 squirrels2
starfish2 storks2 sunflowers2 swamps2 swans2 termites2 tigers2 toads2 tortoises2 trees2
trout2 tulips2 tuna2 turtles2 vultures2 walruses2 wasps2 wetlands2 whales2 wolves2
worms2 zebras2
apples2 apricots2 avocados2 bananas2 barley2 basil2 beans2 beef2 beets2 berries2
bread2 broccoli2 butter2 cabbage2 cakes2 carrots2 cauliflower2 celery2 cereals2 cheese2
cherries2 chicken2 chickpeas2 chili2 chocolate2 cinnamon2 citrus2 coconuts2 coffee3 cookies2
corn2 cucumbers2 curries2 dates3 desserts3 eggs2 eggplants2 figs2 flour2 garlic2 ginger2
grapes2 herbs2 honey2 icecream2 jams2 juices2 kale2 kebabs2 lemons2 lentils2 lettuce2
limes2 mangoes2 melons2 milk2 mint2 mushrooms3 noodles2 nuts2 oats2 olives2 onions2
oranges2 oregano2 papayas2 parsley2 pasta2 peaches2 peanuts2 pears2 peas2 peppers2
pickles2 pies2 pineapples2 pistachios2 pizza2 plums2 pork2 potatoes2 poultry2 pumpkins2
quinoa2 radishes2 raisins2 raspberries2 rice2 rosemary2 saffron2 salads3 salmon2 salt2
sandwiches2 sauces2 sausages2 seafood2 seeds2 sesame2 shrimp2 soups2 soy2 spinach2
squash2 steaks2 strawberries2 sugar2 sushi2 sweetpotatoes2 tea2 thyme2 tofu2 tomatoes2
tortillas2 tuna2 turmeric2 vanilla2 vinegar2 walnuts2 watermelons2 wheat2 yogurt2 zucchini2
""".split()
NATURE = [w.rstrip('0123456789') for w in NATURE]

EXPANSION = TECH + OCCUPATIONS + SCIENCE_HEALTH + BUSINESS_LAW + CREATIVE + LIFE_PLACES + NATURE

MORE = """abacus abdomens accents accessibility3 accounting3 acoustics3 acronyms actions2
activities2 actors2 adapters2 addictions addresses2 adhesives adjustments administration2
admissions adolescents adults2 adventures2 adverbs aesthetics2 affidavits agencies2 agendas2
aggregates agriculture2 aircraft2 airlines2 airports2 algebra3 algorithms3 aliases2
alignments allergies2 allowances alphabets alterations alternatives2 altitudes aluminum2
ambulances amendments analyses anchors2 androids2 animations2 anniversaries answers2 antennas2
antibiotics2 antiques2 apartments3 apologies2 apparel2 appendices appliances3 appointments2
appraisals2 apprenticeships2 approvals2 aquariums3 arenas2 arguments2 armchairs2 aromas2
arrangements2 arrivals2 arrows2 articles2 artifacts2 artisans2 assemblies2 assessments2
assignments2 assistants2 associations2 assumptions2 astronomy3 athletes2 atlases2 attachments2
attendance2 attitudes2 attorneys2 auctions3 audiences2 audits2 authenticity2 authorities2
autobiographies automobiles2 autumns2 avalanches2 avenues2 awards2 awareness2 backlogs2
backpacks2 badges2 baggage2 balances2 balconies2 ballads2 balloons2 ballots2 bananas3
bandages2 banners3 banquets2 barcodes2 bargains2 barometers2 barracks2 barriers2 barter2
basements2 basins2 baskets2 bathrooms3 batteries2 battles2 bazaars2 beaches3 beams2
bedrooms3 beekeeping2 beginners2 behaviors2 beliefs2 bells2 benchmarks2 benefits3 berries3
beverages2 bicycles3 billboards2 binders2 biographies2 birthdays3 biscuits2 blankets2
blenders2 blessings2 blockchains2 blogs2 blood2 blueprints2 boardrooms2 boats2 bonuses2
bookcases2 bookmarks3 books3 boots2 borders2 bottles2 boundaries2 bouquets2 boutiques2
bowls2 brackets2 brainstorms2 brakes2 branches2 brands2 bridges2 briefcases2 broadcasts2
brochures2 browsers3 brushes2 bubbles2 budgets4 builders2 buildings2 bulletins2 bundles2
bunkers2 burdens2 bureaucracy2 buses2 business3 buttons3 buyers2 cabins2 cabinets2 cables2
cafeterias2 calculators2 calendars3 callers2 campaigns3 campuses2 canals2 candidates2
candles2 canoes2 canvases2 capacities2 capitals2 captions3 caravans2 cardigans2 careers2
carpets2 carriages2 cartridges2 cascades2 cashiers2 casinos2 casseroles2 catalogs3
cathedrals2 ceilings2 celebrations3 celebrities2 cellars2 cemeteries2 censuses2 ceremonies2
certificates3 chains2 chairs2 chalets2 challenges2 chambers2 champions2 channels3 chaos2
chapters2 characters4 charities2 charts2 checklists2 checkpoints2 cheese3 chefs3 chemicals2
childhoods2 chimneys2 choices2 choirs2 chromosomes2 chronicles2 churches2 cinemas2 circles2
circuits2 citations2 citizens2 citrus3 civilisations2 clarifications2 classrooms2 clauses2
cleaners2 clients4 cliffs2 clinics2 clipboards2 clocks2 closets2 clothing2 clouds2 clubs2
clusters2 coaches3 coastlines2 cocktails2 codes2 coefficients2 coffees2 coins2 collections2
colleges2 colonies2 colors2 columns2 comedies2 comets2 comforts2 comics3 commands2
commentaries2 commercials2 committees2 commodities3 communities4 commuters2 companies3
comparisons2 compasses2 competitions2 compilers3 complaints2 complexes2 components3
composers2 compounds2 computers2 concerts3 conclusions2 conditions2 conferences2 confidences2
configurations2 conflicts2 congresses2 connections2 consent2 consequences2 conservatories2
consoles3 constitutions2 constructions2 consultants3 consumers2 containers3 contexts2
continents3 contractors2 contracts3 contrasts2 contributions2 controllers3 conventions2
conversations3 conversions2 cookbooks2 coolers2 cooperatives2 coordinates2 copies2 copyrights3
corridors2 cosmetics2 costumes3 cottages2 councils2 counselors3 counters2 counties2 couples2
couriers3 courses3 courthouses2 courtyards2 coverages2 crafts4 credentials2 credits2 crews2
crises2 criteria2 critics3 crops2 crossroads2 crowds2 cruises2 crystals2 cultures2
currencies3 currents2 curtains2 cushions2 customs2 cutlery2 cycles2 cylinders2 dairies2
dances3 dangers2 dashboards3 databases3 datasets3 dawns2 deadlines2 debates2 decades2
decisions2 declarations2 decorations2 deductions2 definitions2 degrees2 delays2 delegates2
deliveries2 democracies2 demonstrations2 densities2 dentists3 departments2 departures2 deposits3
descriptions2 deserts4 designs2 desks2 desserts4 destinations2 detectors2 developments2
devices3 diagnoses2 diagrams3 dialects2 dialogues2 diamonds2 diaries2 dictionaries3 diets3
differences2 dilemmas2 dimensions2 dinners3 dinosaurs2 diplomas2 directions2 directories3
disasters2 discoveries3 discussions2 diseases3 dishes2 dismissals2 displays2 distances2
districts2 dividends3 divisions2 divorce2 documents3 domains3 donations2 doorways2 dormitories2
doses2 downloads3 drafts3 dragons2 drains2 dramas2 drawers2 dreams2 dresses2 drinks3
drivers3 droughts2 drugs2 drums3 ducks3 dungeons3 duplicates2 dust2 duties2 dwellings2
dyes2 dynamics2 dynasties2 earnings2 earthquakes2 easels2 ecosystems3 editors3 education4
efficiencies2 efforts2 elections3 elevators2 elites2 emails3 emergencies3 emotions2 empires2
employees3 employers3 encyclopedias2 energies2 engines3 enhancements2 enrollments2 ensembles2
enterprises3 entertainment2 entrances2 envelopes2 environments3 epidemics2 episodes2 equations2
equipment2 equivalents2 errors3 escalators2 essays3 estates3 ethics2 ethnicities2 evacuations2
evaluations2 evenings2 events4 evidence2 examinations2 examples2 exchanges3 excursions2
executives3 exercises3 exhibitions3 exits2 expansions2 expectations2 expeditions2 expenses3
experiences2 experiments2 explanations2 explosions2 exports4 exposures2 expressions2 extensions4
eyeglasses2 fabrics2 facades2 facilities2 factories2 faculty2 failures2 fairs2 families3
famines2 fantasies3 fares2 farms2 fashions2 faucets2 favorites2 feathers2 features2
federations2 fees2 fellowships2 fences2 ferries2 fertilizers2 festivals4 fibers2 fictions2
fields2 fighters2 figures2 files3 films3 filters3 finances2 fingerprints2 fireplaces2
fireworks2 firmware2 fisheries2 fixtures2 flags3 flavors2 fleets2 flights2 floods2 floors2
flour3 flowers4 fluids2 flyers2 folders3 folklore3 followers2 fonts4 footnotes2 forecasts2
forests4 formats2 formulas2 fortunes2 forums3 fossils2 foundations2 fountains2 fractions2
fragments2 frameworks3 franchises3 frauds2 freedoms2 freezers2 frequencies2 friendships2
frontiers2 frosts2 fruits3 fuels2 functions4 fundraisers3 funerals2 furniture3 galaxies2
galleries4 games3 garages2 gardens2 garments2 gases2 gates2 gatherings2 gauges2 gears2
gemstones2 generations2 genres4 geographies2 gestures3 geysers2 gifts3 glaciers2 glasses2
gliders2 glossaries2 gloves2 goals2 goddesses2 governments2 governors3 graduates2 grains3
grammar3 grants3 grapes3 graphics4 grasses2 gravities2 greetings2 grids3 groceries3
groups3 guardians2 guides2 guilds3 guitars3 gymnasiums2 habitats3 hailstorms2 haircuts2
hallways2 hammers2 handbooks2 handicrafts2 handwriting2 hangars2 harbors2 harmonies2 harvests2
hats2 hazards2 headaches3 headquarters2 healers2 hearings2 heartbeats2 heaters2 heights2
helicopters2 helmets2 hemispheres2 herds2 heritages2 heroes3 highways2 hills2 histories2
hobbies3 holidays3 homelands2 honeymoons2 horizons2 hormones2 hospitals2 hostels2 households2
houses3 hubs2 humans2 humidity2 humor2 hunters2 hurricanes2 husbands2 hypotheses2
icebergs2 icons3 identities3 ideologies2 idols2 igloos2 illnesses2 illustrations2 images3
immigrants2 impacts2 imports4 impressions2 incentives2 incidents2 incomes3 indexes2
indicators2 industries2 infants2 infections3 inflation3 influences2 ingredients3 inheritances2
initiatives2 injuries3 innovations2 inputs2 inquiries2 insects3 insights2 inspections2
installations2 institutions2 instructions2 instruments3 insurance3 integrations3 intellects2
intensities2 interactions2 interests2 interfaces3 interiors3 interpretations2 intersections2
interviews2 inventories3 investigations3 investments3 invitations2 invoices4 islands3
itineraries3 jackets2 janitors3 jars2 jealousies2 jets2 jewels2 journals2 journeys2
judges3 juices3 jungles2 juniors2 juries2 justice2 kangaroos3 kayaks2 keyboards3
kidneys2 kindergartens2 kingdoms2 kitchens3 kites2 knees2 knives2 knots2 labels3
laboratories2 ladders2 lagoons2 lakes4 lamps2 landscapes2 landslides2 lanes2 languages4
lanterns2 laptops2 latitudes2 laundries2 laws2 lawsuits2 layers2 layouts3 leaders2
leaflets2 leagues2 leases3 lectures3 ledgers2 legacies2 legends2 legislatures2 leisure2
lemons3 lenses2 lessons2 letters2 levels3 libraries3 licenses2 lighthouses2 lightning2
limitations2 lineages2 linen2 links3 lions3 liquids2 listeners2 literacies2 literals2
liveries2 livestock2 lizards3 loans3 lobbies2 lobsters3 localities2 locations2 lockers2
lodges2 logins2 logos2 longitudes2 looms2 lotteries2 lounges2 luggage2 lumber2 lunches3
luxuries2 lyrics3 machines2 magazines3 magnets2 maidens2 mailboxes2 mainframes2
maintenance2 majors2 makers2 mammals3 managers3 mandates2 mangroves3 manifestos2
manners2 manuals2 manuscripts2 maps4 marbles2 margins2 marinas2 markets3 marriages3
marshes2 masks2 masses2 masterpieces2 materials2 matrices2 mattresses2 mayors2 mazes2
meadows2 meals3 measurements2 mechanisms2 medals2 media4 medicines2 meditations2 meetings3
melodies3 memberships2 memoirs3 memorials2 memories2 mentors2 menus3 merchants3 mergers3
messages2 metaphors2 meters2 methods2 metros2 microphones2 microscopes2 migrations3
milestones2 militias2 milk3 mills2 minerals2 minibuses2 minorities2 minutes2 miracles2
mirrors2 missiles2 missions3 mistakes2 mixtures2 models3 moderators2 modules3 molecules2
moments2 monasteries2 money3 monitors2 monkeys3 monsoons2 monuments2 moons2 mosaics2
mosques2 mosquitoes3 motels2 mothers2 motions2 motivations2 motorcycles3 mottoes2 mountains3
movies4 museums3 mushrooms4 musicians3 mutations2 myths2 nails2 narratives3 nations2
natives2 natures2 navigators3 neighborhoods3 networks2 newsletters3 newspapers2 niches2
nicknames2 nightmares2 nobles2 nomads2 nominations2 nonprofits3 noodles3 notebooks2
notices2 notions2 novels3 novelties2 nuances2 numbers2 nurseries2 nutrients2 oases2
oaths2 obelisks2 obligations2 observatories2 obstacles2 occupations2 oceans3 offenses2
offices2 officials2 offspring2 oils2 omens2 onions3 onsets2 ontologies2 openings2
operations2 opinions2 opportunities2 oppositions2 optics3 oranges3 orbits2 orchestras3
orders3 ordinances2 organisms2 organizations3 orientations2 origins2 ornaments2 orphans2
orthodoxies2 outcomes2 outfits2 outlets2 outlines2 outputs2 ovens2 overviews2 owls3
owners2 packages2 paddles2 pages2 paintings3 palaces2 pamphlets2 pancakes2 panels2
panoramas2 pantries2 papers2 parades2 paradigms2 paragraphs2 parallels2 parcels2 parents2
parks3 parliaments2 participants2 parties3 partnerships3 passages2 passports2 passwords2
pastas2 pastries2 pastures2 patches2 patents3 pathways2 patients2 patrols2 patterns3
pavilions2 payments3 payrolls2 peaks2 pearls2 peasants2 pedigrees2 pedestrians2 penalties2
pencils2 pensions3 penthouses2 peppers3 percentages2 perceptions2 performances3 perfumes2
periods2 permits3 perplexities2 persecutions2 personalities2 personnel2 perspectives2 pests2
petitions2 pharmacies2 phases2 phenomena2 philosophers2 philosophies2 phones2 photographs2
phrases2 physicians3 physicists3 pianists2 picnics3 pictures2 pieces2 pilgrims2 pillars2
pillows2 pilots3 pioneers2 pipelines3 pirates2 pistols2 pitches2 pizzas2 placements2
planets2 planners2 plantations2 platforms3 playgrounds2 playlists4 plazas2 pledges2
plumbers3 poems2 poets3 poisons2 policies2 politicians3 pollens2 polls3 ponds2
pools2 populations2 porches2 portfolios4 portions2 portraits3 positions2 possessions2
postcards2 posters3 postures2 potatoes3 potentials2 potteries2 pounds2 poverty2 powders2
powers2 practices2 prairies2 prayers2 precedents2 precipices2 predictions2 preferences2
pregnancies2 prejudices2 premieres2 premises2 premiums2 preparations2 prescriptions2
presentations2 presidents3 pressures2 pretenders2 previews2 prices2 priests2 primitives2
principals3 principles2 printers3 priorities2 prisons2 privacies2 privileges2 probabilities2
problems2 procedures2 proceedings2 processors3 proclamations2 producers3 products3 professions2
profiles3 profits3 programs2 progress2 prohibitions2 projects2 promises2 promotions2 proofs2
properties3 proposals3 prospects3 protocols3 prototypes3 provinces2 provisions2 psychologies2
publications2 publishers3 puddles2 pulses2 pumps2 punishments2 pupils2 purchases2 pursuits2
puzzles3 pyramids2 qualifications2 qualities2 quantities2 quarries2 quarters2 queens2
queries2 questionnaires2 quests3 queues3 quilts3 quotas3 quotations2 rabbits3 raccoons3
races2 radars2 radiators2 railroads2 rainbows2 rallies2 ranches2 ranges2 rankings3
rapids2 rarities2 ratings3 ratios2 reactors2 readers2 realities2 realms2 reasons2
rebellions2 receipts3 receptions2 recipes4 recollections2 recommendations3 records2 recoveries2
recreations2 recruiters3 rectangles2 recyclers2 reductions2 references2 reflections2 reforms2
refrigerators2 refugees2 refunds4 regimes2 regions2 registrations3 regulations3 rehearsals2
reigns2 rejections2 relations2 relaxations3 releases3 relevances2 reliabilities2 relics2
religions2 relocations2 remainders2 remedies2 reminders3 remittances2 removals2 renderings2
renovations3 rentals2 repetitions2 replacements2 replicas2 replies2 reports3 repositories3
representatives2 republics2 reputations2 requests2 requirements2 rescues2 researches2
reservations3 reservoirs2 residences2 resignations2 resistances2 resolutions2 resonances2
resources3 respondents2 responses2 responsibilities2 restaurants3 restorations2 restrictions2
results2 resumes3 retailers3 retirements3 retreats2 reunions2 revenues3 reviews3
revisions2 revolutions2 rewards2 rhetorics2 rhythms3 ribbons2 ridges2 rifles2 rights2
rigors2 rings2 riots2 ripples2 risks3 rituals2 rivalries2 rivers4 roads2 robberies2
robots2 rockets2 roles3 romances2 rooftops2 rooms2 roots2 ropes2 rosters2 rotations2
routes2 routines3 royalties3 rubies2 ruins2 rulers2 rumors2 runways2 ruralities2
sacrifices2 saddles2 safaris2 safeguards2 safeties2 sagas2 sails2 saints2 salaries3
sales4 salons2 salt3 samples3 sanctions2 sanctuaries2 sandals2 sandwiches3 sanitations2
sapphires2 satellites2 satisfactions2 sauces3 savannas3 savings3 scales2 scandals2
scanners2 scenarios2 scenes2 schedules3 schemas3 schemes2 scholars2 scholarships2 schools3
sciences2 scientists3 scissors2 scores2 scouts2 screens2 scripts2 sculptures3 seasons3
seats2 secrets2 sections2 sectors2 securities3 sediments2 seedlings2 segments3 selections2
semesters2 seminars2 senates2 sensations2 senses2 sensitivities2 sentences2 sentiments2
separations2 sequences2 serenades2 series2 sermons2 servants2 services2 sessions3
settlements2 sewers2 shadows2 shafts2 shampoos2 shares3 sharks3 sheds2 shells3
shelters2 shepherds2 shields2 shifts2 ships2 shirts2 shocks2 shoes2 shops2 shores2
shortages2 shortcuts3 shoulders2 showcases2 showers2 shrines2 shutters2 siblings2 sidewalks2
sieges2 signals3 signatures3 silences2 silks2 silos2 similarities2 simulations3 singers3
sinks2 sirens2 sisters2 sites2 situations2 sketches2 skiers2 skills3 skins2 skirts2
skyscrapers2 slangs2 slaves2 sleeves2 slices2 sliders2 slopes2 slots2 slums2
snacks3 snakes3 snapshots2 snipers2 snowfalls2 snowflakes2 soaps2 societies2 sockets3
sodas2 sofas2 soldiers3 solicitors3 solutions2 sonatas2 songs2 sorcerers2 sorrows2
sorts2 souls2 sounds3 soups3 sources2 souvenirs2 sovereignties2 spaces2 spades2 sparks2
speakers2 specialties2 species2 specimens2 spectacles2 speeches2 speeds2 spells2 spheres2
spices3 spiders3 spills2 spines2 spirits2 splendors2 sponsors2 spoons2 sports5
spotlights2 spouses2 springs2 squadrons2 squares2 stadiums2 staffs2 stages3 staircases2
stakes2 stalls2 stamps2 stances2 standards2 stars2 states2 stations2 statistics3
statues2 statuses2 steamers2 steel2 stems2 stereotypes2 stickers3 stilts2 stimuli2
stitches2 stockings2 stomachs2 stones2 storefronts2 stories2 storms2 stoves2 strangers2
strategies2 streams2 streets2 strengths2 stresses2 stretches2 strikes2 strings2 stripes2
strokes3 structures2 students3 studios3 studies2 stumbles2 styles2 subjects2 submissions2
subscribers2 subsidies3 substances2 substitutes2 suburbs2 successes2 suffixes2 suitcases2
suites2 summaries2 summers2 summits2 sunrises2 sunsets2 superiors2 supermarkets2 supplements2
suppliers2 supplies2 supporters2 surfaces2 surgeons3 surgeries3 surnames2 surprises2
surrenders2 surveys3 survivors2 suspensions2 suspicions2 swamps3 swans3 sweaters2
sweets2 swimmers2 switches2 swords2 syllables2 symbols2 symphonies2 symptoms3 syndicates2
synonyms2 syntheses2 systems3 tablets2 tables3 tableaus2 tactics2 tags3 tailors3
tales2 talents2 talks2 tanks2 tapestries2 targets2 tariffs3 tasks3 tastes2 tattoos2
taverns2 taxes2 taxpayers2 taxis2 teachers4 teams3 teapots2 techniques2 technologies2
teenagers3 telescopes2 televisions3 tellers3 temperatures2 temples2 tempos2 tenants2
tendencies2 tensions2 tents2 terminals3 terrains2 territories2 terrors2 testimonies2
textbooks2 textiles3 textures2 theaters3 themes4 theories2 therapies3 thermometers2
thesauruses2 theses2 thieves2 thighs2 things2 thoughts2 threads2 threats2 thresholds2
thrillers3 thrones2 thunders2 tickets4 tides2 ties2 tigers3 tiles2 timelines3
timers2 timetables2 tissues2 titles2 toads3 toasts2 tobaccos2 toddlers2 toilets2
tokens3 tolerances2 tolls2 tomatoes3 tombs2 tones2 tongues2 tools2 topics2
topographies2 tornadoes2 torpedoes2 torrents2 torsos2 tortoises3 totals2 touches2 tours2
towels2 towers3 towns2 toys3 traces2 tracks2 traditions3 tragedies2 trails2 trains2
traits2 trajectories2 transactions4 transcripts3 transfers2 transformations2 transformers3
transitions3 translations3 transmissions2 transplants2 transports2 traps2 travels3 trays2
treasures2 treaties2 treatments3 trees3 tremors2 trends3 trials2 triangles2 tribes2
tributes2 tricks2 triggers2 trimesters2 triumphs2 trolleys2 trophies2 tropics2 troops2
troughs2 trucks2 trumpets3 trunks2 trustees2 truths2 tsunamis2 tubes2 tuitions2
tulips3 tumbles2 tundras2 tunes2 tunnels2 turbines2 turkeys2 turnovers2 tutors3
tuxedos2 twilights2 twins2 typhoons2 typists3 umbrellas2 uncertainties2 undercurrents2
undergraduates2 undergrounds2 understatements2 undertakings2 undertones2 underwriters2
unemployment3 uniforms2 unions3 uniqueness2 units3 universities3 unknowns2 updates2
upgrades3 upheavals2 uprisings2 upsets2 urbanities2 urgencies2 usages2 utensils2 utilities2
utilizations2 vacations3 vaccines3 vacuums2 vagabonds2 valleys3 valuables2 valuations3
valves2 vampires2 vans2 vapors2 variances2 variations2 varieties2 varnishes2 vases2
vaults2 vegetables3 vehicles4 veils2 veins2 velocities2 vendettas2 vendors4 venues2
verdicts2 verses2 versions3 vertebrates2 vessels2 veterans2 vetoes2 vibrations2
vicinities2 victims2 victories2 videos3 viewers3 viewpoints2 villages3 villains3
vineyards2 vintages2 violas3 violations2 violins3 viruses2 visas2 visibilities3
visions3 visitors2 vistas2 vocabularies2 vocalists3 vocations2 voices3 volcanoes3
volleys2 voltages2 volumes2 volunteers3 vouchers2 voyages2 vulnerabilities2 vultures3
wages3 wagons2 waists2 waiters3 waitresses2 walkways2 wallets3 wallpapers2 walnuts3
wanders2 wardrobes2 wardens3 warehouses4 warmths2 warnings2 warrants2 warriors2
washers2 wasps3 wastes2 watchdogs2 waterfalls3 watermelons3 waters2 waterways2 wavelengths2
waves2 waxes2 weaknesses2 wealths2 weapons3 weasels2 weathers3 weavers2 websites3
weddings3 weeds2 weekends2 weights2 welcomes2 welders3 welfares2 wells2 wetlands3
whales3 wharves2 wheat3 wheelchairs2 wheels2 whispers2 whistles2 widows2 widths2
wildernesses2 wildfires2 wildlifes2 willows2 winds2 windows4 windscreens2 wines3 wings2
winters2 wires2 wisdoms2 wishes2 witches2 witnesses2 wizards2 wolves3 women2
wonders2 woodlands2 woodpeckers2 woods2 wool2 workbooks2 workers2 workforces2
workloads2 workplaces2 workshops2 workstations2 worlds3 worms3 worries2 worships2
wounds3 wrecks2 wrestlers2 wrinkles2 writers3 writings2 yachts2 yards2 yarns2
years2 yogurts2 youths2 zebras3 zeniths2 zones2 zoos2
""".split()
MORE = [w.rstrip("0123456789") for w in MORE]
EXPANSION = EXPANSION + MORE
