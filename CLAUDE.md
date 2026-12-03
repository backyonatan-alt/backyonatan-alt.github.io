# Data Stories site

Yonatan's personal site of interactive data articles, served by GitHub Pages from the `main` branch.
Live at https://yonatanback.com/

## Pages

| Address | What | Edit this | Then run |
|---|---|---|---|
| `/`, `/he/` | Home page in English and Hebrew, one row per article, language switch at the top | `src/home/build.py` (`STORIES`, newest first, with English and Hebrew title and blurb) | `python3 src/home/build.py` |
| `/cousins/` | A Nation of Cousins (animated Jewish population map) | `src/cousins/` (`page.html`, `app.js`, `data.js`) | `node src/cousins/build.js` |
| `/moneyball/`, `/moreyball/`, `/expected-goals/` | Three sports analytics articles | `src/sports/sports-analytics-by-the-numbers.html` (one combined source) | `python3 src/sports/split.py` |
| `/dogfight/` | Dogfight Ground School (beginner's air combat guide for any flight sim, with 3D clips) | `src/dogfight/` (`page.html`, `app.js`) | `python3 src/dogfight/build.py` |
| `/flyers/` | Frequent Flyers (NBA travel: animated route map, miles by team, does travel cost wins) | `src/flyers/` (`page.html`, `data.json`, `cost.json`, `map.json`) | `python3 src/flyers/build.py` |
| `/windsurf/` | The Best Team Ever? Half of It. (Hebrew page, title הנבחרת הכי טובה שהייתה לנו? חצי ממנה., RTL: Israel's Olympic windsurfing team 1992-2026, women vs men, depth not just medals) | `src/windsurf/` (`page.html`, `data.json`; `data/*.csv` + `prep.py` make `data.json`) | `python3 src/windsurf/build.py` |
| `/winter/` | One Day in Five (Hebrew page, title יום אחד מכל חמישה, RTL: how often a toddler in daycare gets sick in winter, a simulated gan of 16, Israeli RSV/flu weeks, US ages 0-4, study figures) | `src/winter/` (`page.html`, `data.json`; `data/*.csv` + `prep.py` make `data.json`) | `python3 src/winter/build.py` |
| `/ships/`, `/ships/en/` | Every Kid Thought the Ship Was Theirs (Hebrew page, title כל ילד היה בטוח שרק לו יש ספינה, RTL, plus an English version: the wooden pirate ship playgrounds of 1988, map of 29 ships, the maker, fates, 3D ship tour) | `src/ships/` (`page.html`, `strings.json`, `ship3d.html`, `map.json`; `prep.py` makes `data.json`; `names_en.py` makes `names_en.json`) | `python3 src/ships/build.py site` |
| `/settlements/`, `/settlements/en/` | When Was Your Town Founded? (Hebrew page, title מתי קם היישוב שלכם?, RTL, plus an English version: every Jewish locality by founding year 1870-2023, playable map, eight period maps, north-south scatter) | `src/settlements/` (`page.html`, `strings.json`; `data/` + `prep.py` make `data.json`, `map.json`; `names_en.py` makes `names_en.json`) | `python3 src/settlements/build.py site` |
| `/block/`, `/block/en/` | They Flipped Half a Street. Did It Help? (Hebrew page, title הפכו כיוון של חצי רחוב. זה עזר?, RTL, plus an English version: King George St in Tel Aviv went one-way and half of Shimshon St was flipped; a running car and parking simulation of one block in three states) | `src/block/` (`page.html`, `strings.json`, `engine.js`, `core.js`; `osm_build.py` makes the geometry block in `core.js` and `basemap.js`) | `python3 src/block/build.py site` |
| `/streams/`, `/streams/en/` | Where Does Your Rain Go? (Hebrew page, title לאן הולך הגשם שלכם?, RTL, plus an English version: a dark map of every stream in Israel colored by the sea it ends in; tap or search a locality and a drop runs downstream; watershed line, area shares, localities, longest journeys) | `src/streams/` (`page.html`, `strings.json`, `data.json`; `names_en.py` makes `names_en.json`; `dem.py`, `flow.py`, `export.py` make `data.json` from raw data that is not in the repo) | `python3 src/streams/build.py site` |
| `/geddes/` | I Looked for a Garden for My Daughter. I Found What It Is Worth (Hebrew page, title חיפשתי גינה ללכת אליה עם הילדה. מצאתי כמה היא שווה, RTL: the block gardens of the 1925 Geddes plan for Tel Aviv, a live pan-and-zoom map of 64 blocks and 29 gardens, apartment prices by distance from a garden) | `src/geddes/` (`page.html`, `map_data.json`, `prices.json`; `scripts/` make the two data files) | `python3 src/geddes/build.py site` |
| `/forecast/`, `/forecast/en/` | Who Knew It Would Rain? (Hebrew page, title מי ידע שיירד גשם?, RTL, plus an English version: four global weather models, one an AI, against the rain measured in Israel in winter 2025-26; a playable dark map of forecast rain from 7 days ahead to 1, average miss by days ahead, the whole winter in three cities) | `src/forecast/` (`page.html`, `strings.json`, `data.json`, `grid.json`; `prep.py` and `prep_grid.py` make the data from raw forecast files that are not in the repo) | `python3 src/forecast/build.py site` |

Never hand-edit `cousins/index.html`, `settlements/en/index.html`, `streams/en/index.html`, `ships/en/index.html`, `dogfight/index.html`, `flyers/index.html`, `windsurf/index.html`, `winter/index.html`, `ships/index.html`, `settlements/index.html`, `block/index.html`, `block/en/index.html`, `streams/index.html`, `geddes/index.html`, `forecast/index.html`, `forecast/en/index.html` or the three sports `index.html` files. They are build output and get overwritten.

## Rules for this site

- Every article has a "← All stories" link back to `/`. Articles do not link to each other.
- Every article opens with an abstract and a hook: a question or surprising fact, two or three short paragraphs of background for a reader who knows nothing about the subject, and what the page covers. The sports pages use the `.brief` block for this. New pages need one too.
- Home page: one full-width row per article, all equal, no sections. Newest story first: add a new entry at the top of `STORIES` in `src/home/build.py` with both languages. Never hand-edit `index.html` or `he/index.html`. Rows in the other language get a small tag (In Hebrew / באנגלית). Stacks image over text on phones.
- Every page carries Google Analytics (`G-ZHETPL7EV5`). The build scripts add it. New pages need it too.
- Every page needs Open Graph tags and a 1200x630 preview image (`preview.png` or `cousins-preview.png`) for link previews.
- The home page has its own share images, `/preview.png` (English) and `/he/preview.png` (Hebrew), each a 3x3 grid of the first nine row images on that page, so the newest nine. Re-render both whenever a story row is added, after `build.py`: `NODE_PATH=$(npm root -g) node src/home/og.js`.
- Light mode only. No dark-mode rules (`prefers-color-scheme`) in any article, so every reader sees the same colors. The dark map stage and dark home page are fixed designs, not a dark mode.
- Phones matter. Check every change at about 390px wide for sideways overflow before pushing.
- Copy style: short plain sentences, no em dashes.

## Languages

Every article ships in Hebrew and English. New articles do it from day one. Older ones get translated one at a time, with settlements as the model.

- Addresses: the original language at `/name/`, the other one at `/name/en/` or `/name/he/`. Home is `/` (English) and `/he/` (Hebrew).
- One source per article: `page.html` holds `{{key}}` placeholders and `S.key` lookups, `strings.json` holds the text for `he` and `en`, and one `build.py` writes both pages. Never keep two copies of the page. Any text change goes into both languages in `strings.json`.
- Each version has a language link at the top (`עברית` / `English`) and `hreflang` tags pointing at the other one. The Hebrew page's "All stories" link goes to `/he/`, the English one to `/`.
- SVG labels and anchors: use `DIR` and `A()` (swaps start/end) from the settlements page so labels sit right in both directions. Check both versions at 390px.
- Share images: one per language (`preview.png` Hebrew, `card.png` English).
- Home page: in `STORIES` set `langs=['he','en']` and `paths={'en': 'name/en/'}` (or `'he'`) so each home links to its own language and drops the language tag.
- Translations are full translations, not summaries. Hebrew rules still apply (never שדה for field size, no chapter numbers). In English, add a short line where a Hebrew term needs explaining (kibbutz, moshav), and use everyday English spelling for place names.

In both languages: settlements, streams, forecast, block, ships. Hebrew only: windsurf, winter, geddes. English only: cousins, moneyball, moreyball, expected-goals, dogfight, flyers.

## Cousins map notes

- `data.js` holds the dataset: 36 regions and 9 color families (`GROUPS`), each region with a population series per family in thousands at anchor years, plus chapters, events and migration arcs. `node src/cousins/check.js` prints world totals by year to compare against published figures.
- The 29 communities (`COMMUNITIES`: Polish, Litvak, Moroccan, Iraqi and so on) sit under the families. `SPLIT` says which community each family's people in a region belong to, as one name or as shares over time. The shares inside immigrant countries (USA, Israel, France and others) are rough estimates. `node src/cousins/check2.js` checks every series has a split and prints totals per community.
- Tapping a community in the legend opens its journey: the map shows only that group, the camera follows it, its past routes stay drawn, and the timeline shows only that group. No river or Sankey chart: Yonatan tried one and disliked it.
- Migration arcs are drawn with width by volume. `FLOW_VOL` in `data.js` holds rough figures for the big known waves (thousands, keyed `from>to>startYear`); other arcs are estimated in `app.js` from destination growth.
- No inner scrolling anywhere in the map stage: the side panel, the timeline and the chapter chips must never get their own scrollbar. No "largest right now" list. The chapter buttons under the timeline are always exactly one row (equal columns), never wrapped to two; they are hidden below 900px.
- `map.json` is generated by `gen_map.js` from the `world-atlas` npm package. It rarely needs regenerating.
- Regional figures before 1800 are a reconstruction and have not been reviewed by a specialist. World totals from 1880 match DellaPergola / AJYB.

## Dogfight notes

- The 3D clips use three.js r128 from cdnjs. Jets, paths and cameras are all in `app.js` (`MV` holds each maneuver: path functions, camera, steps, illustrative readouts). Each stage creates its WebGL context only while on screen, so the page stays under the browser's context limit.
- Blue is always you, red is always the bandit. Speed, altitude and G in the readouts are illustrative numbers that follow the text, not a flight model.
- No game names. The page is written for anyone who has tried a flight simulator.

## Flyers notes

- Data comes from ESPN schedules via sportsdataverse (GitHub release `espn_nba_schedules`, files `nba_schedule_<year>.csv`, year = season end). `src/flyers/travel.py <csv>` computes each team's arena-to-arena route, miles, time zone changes and per-game rest; `pool.py` pools four seasons and fits the logistic model behind chapter 3. `data.json` holds the 2024-25 routes, `cost.json` the pooled road-game splits.
- Map: `map.json` is US states (us-atlas 10m, simplified) plus Canada and Mexico outlines (world-atlas 110m). Paris and Mexico City games sit off the map as edge labels. d3 v7 from cdnjs does the projection.
- Hero animation shows each flight for about six days then fades it; the full-season hairball is a static figure in chapter 1. One color for all teams, amber for the picked team. East/West colors are used only in the bar chart.

## Windsurf notes

- Hebrew page, `dir="rtl"`; charts are `direction:ltr` inside. The home row is in English (title, text and `windsurf/card.png`), the share preview `preview.png` is in Hebrew; both are rendered from `og.html` / `og-en.html` in the windsurf working folder with Playwright. Fixed dark design (same sea palette as the home page), not a dark mode. Women are coral (`--w`), men teal (`--m`), everywhere.
- Data: `src/windsurf/data/*.csv` per `SCHEMA.md` (one row per Israeli per event, plus coverage rows: full / partial / none / not_held). `prep.py` merges name spellings (`ALIAS`), adds Hebrew names (`HEB`) and writes `data.json`; it prints any athlete without a Hebrew name. `analyze.py` prints the per-cycle tables.
- Seven chapters, no chapter numbers. Coverage and caveats (entries vs finishers in 2022-2025, Eilat 2016 silver fleet, 2012, Reuveny 41st) live as two bullets in the methodology section; the full results table is collapsed behind a `<details>`. Youth chapter shows counts, plus the youth-to-senior conversion finding (7 of 33 women medalists reached a senior top 10, 4 of 40 men).
- Charts explain themselves with legends (`.key`), not captions under the chart. Yonatan removed every caption; do not add them back. Never use the word שדה for field size, say מתחרים or תחרות.
- Hero chart: every senior result by year and position (log scale). Uniform dots, Europeans hollow, Olympics a diamond, a medal is a thin gold ring around the marker (gender color stays visible, no medal colors, no glow), no best-result line, six one-line annotations (`ANN`, desktop only: the five Olympic medals, Korzits, 2026) and a depth strip (Israelis in the top 10 per year). Hovering a dot highlights that person's career and shows a summary in the tooltip; the caption text never changes.

## Winter notes

- Hebrew page, `dir="rtl"`, light design (paper `#f6f3ec`, one highlight red `#e0482b`). Headline font Rubik 800, body Heebo. Charts are `direction:ltr` inside; Hebrew SVG labels go through `txt()`, which sets rtl and swaps start/end anchors.
- Data: `data/cohort_figures.csv` (study figures, one row per number, source per row), `data/israel_hosp_weekly.csv` (MoH weekly new RSV/flu inpatients, all ages, gaps left empty, 13 hospitals from Oct 2024), `data/cdc_ilinet_age.csv` (CDC ILINet ages 0-4, 2019-20 on). `prep.py` writes `data.json`.
- Hero: a simulated gan of 16 (`simGan`). Model, not data: 7.7 episodes a year, median 9.7 days, season shape from US 0-4. Contagion buttons are an illustration; `KB` factors keep the winter average equal across levels (calibrated over 1,500 winters). Say so on the page, never present it as measured.
- Israeli weekly data by age exists only as chart images in the MoH PDFs, so it is not used. Missing weeks show as a short gray dash, never filled.
- Share images: `node src/winter/og.js` renders `winter/preview.png` (Hebrew) and `winter/card.png` (English home row). Reel: `src/social/reel/winter/reel.js`.

## Ships notes

- Hebrew page, `dir="rtl"`, light design: aged paper `#f1e8d4`, brick `#a8472e`, mustard `#d6a43a`, faded teal `#4f7a78`, dark album `#33291f`. Fonts Frank Ruhl Libre 900 (headlines), Miriam Libre (labels), Amatic SC (handwriting). The map opens the page; Yonatan asked for that.
- Data: `ships.csv` is the research table (English, with sources). `prep.py` holds the text per ship, the Hebrew row with the English line under it, and writes `data.json` with both; keep all three in step and add no fact to the English that is not in `ships.csv`. Photo captions, credits and alt text are in `PH` in both languages. No certainty levels on the page. Dots mark the town, not the exact spot. The map is drawn as a treasure map (a dot per town, never an X: Yonatan disliked the X marks; the picked town shows a small red ship, compass, sea doodles, labels for the main towns); Yonatan asked for the pirate framing.
- Photos: ten photos in `src/ships/photos/` (keys in `PH` in `prep.py`), shown in the town card when a town is picked (towns with a photo get a ring on the map and in the town list), plus the old Migdal HaEmek photo taped under the headline (Yonatan wants a real ship visible when the page opens) and two atmosphere photos beside the story (Dimona, Kiryat Shmona). No full gallery: Yonatan asked to drop it. Each photo is credited to its source. Yonatan checked the rights himself. The Eilat and Afula images may be AI-reworked; Yonatan saw them and chose to include them. The Ariel photo was sent by a reader, Mor Blau (מור בלו), who agreed to its use; credit her by name. The Ra'anana composite stays out. See `PHOTOS.md`.
- The story section is running prose (the man, the company, the launch), not a clipping or a fact list. Yonatan asked for that.
- 3D ship: `ship3d.html` runs on its own and is also the source of the 3D code (between `SHIP-START` and `SHIP-END`), which `build.py` copies into the page. three.js r128 from cdnjs. It is an illustration from photos: size and the spots of the wheel, telescope and belly doorway are guesses. Say so on the page. Hull panels are thin two-faced slabs; do not go back to DoubleSide materials, that caused blocky shadows.
- `map.json` comes from `gen_map.js` (world-atlas 50m). Share images: `python3 src/ships/og.py <node_modules>` renders `ships/preview.png` (Hebrew) and `ships/card.png` (English page and English home row) from the 3D model, with the titles from `strings.json`.
- Two languages from one source, like settlements: `page.html` with `{{key}}` and `S.key`, `strings.json`, and `build.py site` writes `/ships/` and `/ships/en/` (`build.py` with no argument writes local `draft.html` and `draft-en.html`). `build.py` gives each page one language of `data.json`: the Hebrew page gets exactly the old data, the English page gets `name` per town and the English ship and photo text. Map label sides (`LAB`, `SIDE`) are keyed by the Hebrew town name; labels use `DIR` and `A()`. The 3D tour text lives in `strings.json` under `ship` and reaches the 3D code as `window.SHIP_TX`; `ship3d.html` keeps a Hebrew default so it still runs alone. English town names: `names_en.py` (CBS names through the settlements cleanup, `EXTRA` for neighborhoods and everyday spellings like Kokhav Yair, Emanuel). The English headline is smaller (`html[lang=en] h1`).
- Facts from Maariv and Koteret Rashit were read from screenshots. Paraphrase only, no direct quotes, in both languages, until the full pages are in hand.

## Settlements notes

- Hebrew page, `dir="rtl"`, light clean design: white page, cool gray map, headline font IBM Plex Sans Hebrew 700, body Heebo. The play button and timeline come right under the headline so they are on the first screen, then the map; the opening text comes after it. No search box at the top: the search lives in the map's side panel. Yonatan asked for all of that.
- Data: CBS localities file 2023 (`data/bycode2023.xlsx`) for everything that exists today, the 2004 file (`data/bycode2004.xls`) for the 20 localities evacuated in 2005 and 7 merged since, and `data/gone_research.csv` (hand-made, a source per row) for four Sinai localities. `prep.py` writes `data.json`. Founding years are the CBS years, odd ones included (Lod 1948, Kfar Etzion 1967). Type of locality is today's type.
- Never draw a locality without a sourced founding year and position. The other Sinai localities and the 1948 losses are named in the page notes, not drawn. If rows are added, recheck every number in the prose and `DESC` in `build.py`, and re-render the share images.
- Eight periods, one color each (`THEMES` in `page.html`), on the big map, the two wave maps and the eight period maps. The north-south scatter has its own earth ramp (`EARTH`). All palettes were checked with the dataviz validator.
- Yonatan's picks, do not undo: no black outline on new dots (soft halo instead), a thin line with a knob as the timeline marker (not a box), three play speeds, the eight period maps stay, areas beyond the Green Line get a hatch and a name (the Golan a name only, there is no outline for it in the map data), evacuated localities stay as hollow rings. For the last chart he tried and rejected a line chart, a district grid, other scatter variants, four maps, one annotated map and a faint background map. See `src/settlements/README.md`.
- Two languages from one source: `page.html` has `{{key}}` placeholders and `S.key` lookups, `strings.json` holds the Hebrew and English text, `build.py` writes `/settlements/` (Hebrew) and `/settlements/en/` (English), each with a language link at the top. Any text change goes into `strings.json` in both languages. The Hebrew page's "All stories" link goes to `/he/`.
- English locality names come from the CBS English name column (`names_en.py` writes `names_en.json`). A light cleanup turns the CBS academic spelling into everyday spelling (Kiryat, Kfar, Neve, k for q, v for w), and `COMMON` in `names_en.py` holds the usual spelling for well-known places (Safed, Herzliya, Beersheba). Fix a name there, not in the json.
- Share images: `NODE_PATH=$(npm root -g) node src/settlements/og.js` renders `settlements/preview.png` (Hebrew) and `settlements/card.png` (English page and English home row). `python3 src/settlements/build.py` with no argument writes a local `draft.html` preview.

## Block notes

- Hebrew page, `dir="rtl"`, light design. Title הפכו כיוון של חצי רחוב. זה עזר? Yonatan loves the title, keep it. No personal references in the text.
- Three states: before the works (King George two-way), "if Shimshon had not been flipped" (never happened, shown as a what-if), and today. The flip came together with the works.
- `core.js` is the street network and routing. The `GEO` block in it (junctions, bends, scale) and `basemap.js` (houses, parks, all streets) are generated by `python3 -I src/block/osm_build.py <map.osm>` from an OpenStreetMap export of bbox `34.7712,32.0712,34.7828,32.0792`. The export itself is not in the repo. Credit OpenStreetMap on the page.
- Directions and turn bans come from OpenStreetMap, with two things from Yonatan, who lives there: Shimshon's north half is flipped (OSM still shows the old direction), and there is no left turn from Sderot Chen northbound into Netsach Israel (1 Dec 2026, not in OSM). With that ban Sderot Chen from the south is not an entrance, so the model has six entrances, not seven. Turn bans are listed above `BANS` in `core.js`. The short Zamenhof dead end east of Gidon is drawn but not used: nobody parks there.
- `engine.js` draws the map and runs the cars. Parking model: curb spaces in proportion to street length, all taken at the start, freeing at random; a car takes the first free space it passes, cruises where it legally can, gives up after nine minutes. Traffic level and scarcity are pickers on the page. It is a model, not a traffic count, and the page says so. `node src/block/analyze.js` prints reachability and loop lengths.
- Yonatan's picks, do not undo: map style like a phone map with houses, the block in focus and the rest faded; green means open or the fix, red means closed; streets with one way in are solid light red with a "the only entrance" arrow (no dashes, no "7 of 7" tags, no road signs on the street); direction marks are thin still chevrons (moving triangles looked like cars); a free space is a small green bay, never a dot (dots are cars); few cars, scarce parking; live counters under the maps; a short bottom-line box after the running map; no trip picker and no traffic-width map.
- The geometry numbers in the text are computed on the page from `core.js`. The "3% to 9% more cars park" line in the bottom-line box is typed in from long model runs (see the comment in `page.html`); re-run if the model changes and update both languages in `strings.json`.
- Two languages from one source, like settlements: `page.html` with `{{key}}` and `S.key`, `strings.json`, and `build.py` writes `/block/` and `/block/en/`. The text inside the maps (street labels, callouts, "the only entrance", segment and entrance names) is `S.map` in `strings.json`, read by `engine.js`, which uses `DIR` and `A()` like settlements. The English King George label sits a little higher up the street (`EN?412:394` in `engine.js`) to clear Zamenhof. English street names use the common spelling (King George, Shimshon HaGibor, Sderot Chen, Netsach Israel, Gidon, Zamenhof); HaNevi'im, HaShoftim and Masaryk Square are transliterations, since the OSM export with `name:en` is not in the repo. The 3% to 9% parking line is typed into `sumnote` in both languages.
- Share images: `NODE_PATH=$(npm root -g) node src/block/og.js` renders `block/preview.png` (Hebrew) and `block/card.png` (English page and English home row), each with map labels in its own language. `python3 src/block/build.py` with no argument writes local `draft.html` and `draft-en.html`.

## Streams notes

- Hebrew page, `dir="rtl"`. The dark map stage opens the page full width with the headline on it; the article below is on white. Headline font IBM Plex Sans Hebrew 700, body Heebo. Every number in the text and charts is filled in by the page from `data.json`.
- Flow is computed from elevation (SRTM, about 90 m) with OpenStreetMap rivers and streams cut into it. It is a model of where water would run, not a survey, most of these streams are dry most of the year, and the animation shows direction only. The page says so. Method, raw data commands and known limits are in `src/streams/README.md`.
- Colors: blue Mediterranean, pink Dead Sea, green Red Sea, gray for the western Negev, which leaves the map into Sinai. That gray is labelled "לים התיכון, דרך סיני": the Sinai leg is from published work on Wadi El-Arish, not computed. No title may say the Dead Sea gets more than the Mediterranean (46% against 45% direct plus 7% through Sinai).
- Yonatan's picks, do not undo: map opens the page (layout B), neon colors, no glow, medium density, streams at equal weight on both sides of every border, a strong white Green Line border with the Golan outside it, automatic stream name labels (about 14), the opening animation runs from the sources to the sea in 4.5 seconds (he rejected sea-to-source outright, 7.5 s was too long and 2.5 s too fast), the replay button stays, short method note.
- Two languages from one source, like settlements: `page.html` with `{{key}}` and `L_.key` (the strings object is `L_` because `S` is the area stats), `strings.json`, and `build.py` writes `/streams/` and `/streams/en/`. English town names come from the CBS English column through the settlements cleanup (`names_en.py`, with `EXTRA` for the 57 entries the CBS file has no English for). English stream names are a transliteration in `streams_en.txt` (one per line, same order as `names` in `data.json`), not from a source; the page's method note says so. If `export.py` is re-run and the names list changes, `streams_en.txt` must be redone. Better source when the raw OSM file is at hand: its `name:en` tags.
- Share images: `NODE_PATH=$(npm root -g) node src/streams/og.js` renders `streams/preview.png` (Hebrew) and `streams/card.png` (English page and English home row) from the built page, so run `build.py site` first. `python3 src/streams/build.py` with no argument writes a local `draft.html`.

## Geddes notes

- Hebrew page, `dir="rtl"`, light design, headline font IBM Plex Sans Hebrew 700, body Heebo. Title חיפשתי גינה ללכת אליה עם הילדה. מצאתי כמה היא שווה, Yonatan's own. Personal first-person angle (becoming a father); this article is the exception to "no personal references".
- Source: the 2022 municipal survey "עיר גינות" (Liberty-Shalev and Har-Noy). Facts with credit only, never its maps or images. Map from OpenStreetMap exports that are not in the repo. Everything is in `src/geddes/README.md`; the price test is in `src/geddes/PRICES.md`.
- Counts: 64 blocks, 27 with a garden, 29 gardens. The survey lists 30: Jean Jaures is a street with trees and is not counted (Yonatan checked). Dvora Ofman is dated to the 1970s, not the survey table's 1946.
- Prices: 12,179 apartment deals (odata.org.il copy of the Tax Authority deals), placed by parcel. Similar apartments within 50 m of a garden sold for 5.5% more per m2; beyond 50 m no gap. Always say "similar apartments" and never present it as proof of cause. The 220 thousand shekel figure is 5.5% of the median flat, an illustration. `python3 src/geddes/scripts/prices/model.py` rewrites `prices.json`.
- Yonatan's picks, do not undo: a real live map (he rejected a schematic grid outright), phone-map look (grey houses, white streets), green only for the gardens (green area plus a small green pin and the name), one orange hue for the blocks in three strengths (garden, public building, nothing; never grey, never yellow with blue), the map on the first screen, the price section first under the map ("either you are on the garden or it does not count"), community as the point of the article.
- Share images: `NODE_PATH=$(npm root -g) node src/geddes/og.js` renders `geddes/preview.png` (Hebrew) and `geddes/card.png` (English home row) from the built page, so run `build.py site` first. `python3 src/geddes/build.py` with no argument writes a local `draft.html`.

## Forecast notes

- Two languages from one source, Hebrew at `/forecast/` and English at `/forecast/en/`. `page.html` is the template, all text is in `strings.json` (chart texts under `js`, read in the page as `T.key` because `S` is the summary data there). Yonatan approved both texts. The hook is his: "הידעתם שכמעט כל תחזית מזג אוויר בעולם נשענת על אותו קומץ מודלים?" Say "handful" (קומץ), never "four models": there are more global models, four were tested.
- Data: forecasts from the Open-Meteo Previous Runs archive (ECMWF IFS and AIFS, GFS, ICON), downloaded on Yonatan's Mac because the host is blocked in the cloud workspace (`fetch.py`, `fetch_grid.py`; raw files in `~/forecast_raw` there, not in the repo). Measured rain from the Israel Meteorological Service: monthly tables and storm summaries (`data/*.csv`, a source per row). There is no daily measured rain: he decided not to request the IMS API token.
- Three figures only: the playable map, average miss by days ahead, the whole winter in three cities. He dropped the share-by-day chart and the storm picker. Do not bring them back.
- Map, Yonatan's picks, do not undo: dark look, smooth continuous rain field (he found the raw squares "too mosaic", and rejected stepped colour bands with a pause on each day), strong colour ramp, time runs left to right (week before on the left) in both languages, a big share of measured rain with a bar under each map, days 7 to 1 numbered under the slider.
- Honesty limits to keep on the page: one winter, five storms, three cities; the models have one value per 25 km square and the map only blends between them; GFS and ICON are used up to 4 days ahead only (their longer leads were unusable as downloaded); 8 coastal squares are filled from neighbours for display and their stations are left out of the share; stations sit at the town centre of the same name. The Jerusalem mountain explanation is a guess and the page says so.
- Not on the page on purpose: "ten times faster, a thousandth of the energy" (the source is about another version of the AI model).
- After any change: `python3 src/forecast/build.py && NODE_PATH=$(npm root -g) node src/forecast/check_page.js`. Share images: `NODE_PATH=$(npm root -g) node src/forecast/og.js` renders `forecast/preview.png` (Hebrew) and `forecast/card.png` (English) from the built drafts. Full history in `src/forecast/README.md`.

## Adding a new article

1. Make a folder at the root (`/name/`) with `index.html` and a `preview.png`, plus the other language at `/name/en/` or `/name/he/` (see Languages).
2. Add the GA tag, OG tags, and the "← All stories" link.
3. Add an entry at the top of `STORIES` in `src/home/build.py` (newest first, English and Hebrew, with `langs` and `paths`), run it, and a line to `README.md`. Re-render the home share images.

## Launch material

`launch/posts.md` has draft posts (LinkedIn, Reddit, Hebrew). `launch/cousins-map.mp4` is a 33-second playback video to attach to posts.
