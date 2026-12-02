# Geddes blocks (in progress, no page on the site yet)

Hebrew data story: Geddes promised every Tel Aviv block a garden in its heart. Which blocks got one, and what that garden means for the people who live around it.
The personal angle is Yonatan's: becoming a father changed how he looks at the block, the garden and the neighbours who share it.

## Build

`python3 src/geddes/build.py` writes `draft.html` (local preview, ignored by git) from `page.html` + `map_data.json`.
There is no `/geddes/` page yet. Publishing needs Yonatan's go, plus GA, OG tags, a preview image and a home row.

## Data

- `data/blocks.csv`: one row per urban block, transcribed 30 Nov 2026 from the block contents table (p. 107) of
  "עיר גינות: גינות הבלוק בתכנית גדס בתל אביב", booklet א, Ruth Liberty-Shalev and Adi Har-Noy, Dec 2022
  (Tel Aviv-Yafo Municipality and the White City Center). Proofread against the page at high resolution.
  The table prints "A 1-4" twice; the second one (Brenner garden, under the Yirmiyahu band) is the B row and is stored as `B 1-3`.
- `data/gardens.csv`: the survey's 30 gardens (29 are used, see below) with the founding year printed in the survey (p. 135). `year` is mid-decade for "שנות ה-50/90".
  The asterisk the survey puts on some years is kept in `flag`; its meaning was not found.
- Counts: 64 blocks, 27 with a garden (29 gardens; the survey lists 30), 23 with a public building, 10 with both, 24 with neither.
  The survey states 42% with a garden (27 of 64, matches) and 39% with a public building (we count 23, 36%).
  North of Gordon 19 of 32 blocks have a garden, south of it 8 of 32.
- The survey PDFs are rights-reserved and are not in the repo. Use its facts with credit, never its maps or images.

## Map pipeline (`scripts/`)

OSM source: four exports of `https://www.openstreetmap.org/api/0.6/map?bbox=...` covering 34.764,32.068 to 34.792,32.102,
downloaded 30 Nov 2026 by Yonatan. The raw files (23 MB) are not in the repo. To rebuild, put them in `osm/` and run from a
working folder that has `osm/` and `work/`:

1. `load.py` merges the tiles into `work/osm.pkl`.
2. `faces2.py` cuts the area into blocks along the streets listed in `blocks_cfg.json` (main streets, plus named side streets,
   some clipped or extended to close gaps at Dizengoff Square). With a window and a file name it also draws a check image.
3. `assign.py` gives each survey block code its cut-out piece, using one point inside each block (`blocks_points.json`).
4. `build_data.py <data dir> <out.json>` writes `map_data.json`: base map, blocks with their table row, bounding streets,
   building count and garden area, the 29 gardens, per-building distance to the nearest garden, street labels and the page numbers.

Block outlines follow the survey's block map (booklet א p. 58). Approximate ones: J 4 / K 3-4 / L 3-4 (split along Bar Kokhva,
Tel Hai and Bar Giora) and the four "0" blocks east of Ibn Gabirol (taken as Ibn Gabirol to Dubnov, between David HaMelech,
Zeitlin, HaShoftim, Shaul HaMelech and Kaplan). `C 4` is on the survey map but not in its table: drawn dashed, not counted.

Gardens: 28 have a shape from OSM (ids in `GARD` in `build_data.py`). השופטים is a pin only (the community garden on 668 St,
coordinate from Yonatan). ז'ן ז'ורס is in the survey's list of 30 but is not counted here: the survey's own card (booklet ב p. 287-290) says the boulevard was planned
with a green core and became a street with trees and parking ("a typical street section, not a boulevard or a garden"), and Yonatan checked:
the only garden in block G 6-7 is דבורה אופמן. It is not drawn, not counted and not used for distances (`NOT_GARDENS` in `build_data.py`);
its story is in the block's notes. So the page says 29 gardens, and the method notes explain the gap from the survey's 30.
דבורה אופמן, פינצ'וק, ערן and לטריס were confirmed by
Yonatan with coordinates. Garden areas are computed from the OSM shapes.

Distance layer: straight line from each building's centre to the nearest Geddes garden. 3,256 buildings inside the blocks;
71% are within 150 m (77% north of Gordon, 63% south).

## Block cards

Every block gets a full card, with or without a garden (Yonatan asked for this: a block with no garden must not be a dead end).
The card shows what is in the heart of the block today, the share of the block the plan gave to the garden where the survey states it
(`PLAN_PCT` in `build_data.py`, booklet א section 2.4, 19 blocks), the nearest Geddes garden and how far the block's buildings are from it,
other green in the block from OSM, the footpath, and a short dated history from `data/block_notes.csv` (one row per event, with its source).
So far only `J 2` has history rows. Add rows only with a source.

## Yonatan's picks so far

- A real live map, never a schematic grid (he rejected the grid outright). Zoom in to the houses, zoom out to the block layer.
- Apple Maps as the look: cream land, white streets, grey houses, pale parks, blue sea, sand.
- Green belongs to the gardens only: each garden is a green area with a small green map-pin marker and its name (a pin alone where OSM has no shape). Keep the pins small: big ones hid the garden behind them. Once the green area is big enough on screen the pin is dropped and only the name stays. The blocks use one other hue: strong = has a garden, pale = a public building took the plot, grey = nothing. Never yellow with blue: he rejected that pair as Maccabi Tel Aviv's colors. He picked orange (over purple) on 30 Nov 2026.
- Base map: cool grey like a phone map (the reference he sent: grey houses, white streets, green parks, blue water). He picked grey over the earlier cream look on 30 Nov 2026.
- The point of the article is community: the people of one block sharing one garden. Personal, first-person angle (fatherhood).
- He wants a GIF of the map moving in and out. `window.geddesMap` (`tour`, `fly`, `setMode`) is there for scripted camera moves.
- Page order: the map must show up fast. Top of the page is the headline, the personal hook and one short line on Geddes, then the live map. The fuller explainer (who Geddes was, what a block is, with a small real-map figure of one block) comes after the map. He tried the explainer above the map and it pushed the map too far down on a phone.
- Ruth garden's block is presented as "the perfect block", with an invitation to visit, let the kids play and have coffee at the small kiosk (בוטקה) in the garden. The kiosk is from Yonatan; the survey also mentions "the historic kiosk building in Ruth garden" (booklet א, conclusions).
- He wants the article to say that every block is a little different, and that this is what gives the plan character: the benefits of a block without Manhattan's repetition. The page shows all 64 blocks at one scale for this. The Manhattan line is sourced: every block is 200 ft (61 m) north to south and only the east-west length varies (The Greatest Grid, Museum of the City of New York).
- He asked to name the streets everyone knows and to say that the north-south ones carry the commerce. The explainer has a paragraph and a figure (`grid` in `map_data.json`): north-south main roads הירקון, בן יהודה, דיזנגוף, אבן גבירול as thick orange routes; east-west streets בוגרשוב, פרישמן, גורדון, בן גוריון, ארלוזורוב, ז'בוטינסקי, נורדאו as thinner slate routes; names in white callout bubbles on the real map. He rejected a first version (bare lines on flat grey blocks, names as plain text) as not pretty enough; the look to follow is the map-ad reference he sent (routes with white casing, white bubbles with a pointer). Source for the roles: the survey's summary of the Geddes report (main roads south to north for business without disturbing homes; secondary east-west streets linking the sea and the city, some of them boulevards).
- Approved by him on 30 Nov 2026: the opening line about becoming a father, and the "150 metres is as far as a three-year-old agrees to walk" line. The headline is still open: he wants one built on the fatherhood angle.
- His own block is the Shimshon HaGibor block, `J 2`: no garden, the Zamenhof clinic stood on the public plot.

## Price test

See `PRICES.md`: similar apartments within 50 m of a Geddes garden sold for 5.5% more per m2, and beyond 50 m the gap is gone (12,179 deals, 2003-2024). It is a section in the draft with one chart. `python3 src/geddes/scripts/prices/model.py` rewrites `prices.json`; run it before `build.py` if `data/deals.csv` changes. 19% of the buildings in the plan are within 50 m of a garden (computed on the page from the map data).

- Blocks with nothing are very pale orange, not grey (grey read as "outside the plan"). One hue in three strengths. Yonatan picked it, 2 Dec 2026.
- דבורה אופמן is dated "שנות ה-70" (1975 on the timeline), not the survey table's 1946: the survey's own card says 1946 is the basketball court (מגרש עמירם) and the garden was planted in the mid-1970s. Yonatan picked it, 2 Dec 2026.

- The all-blocks figure is a set of mini maps: every block at one scale with its houses, orange for houses up to 50 m from the block garden, name, area and "N houses on the garden" under each. Yonatan picked it over a plain colored version and a grouped version, 2 Dec 2026 (`shapes_options.js` drew the options).

- Phones get four blocks per row in the all-blocks figure, with a smaller caption. Share image: layout A, the +5.5% number leads with the map on the side (he picked it from four, `og_options.js`).
