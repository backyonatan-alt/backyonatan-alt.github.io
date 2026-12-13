# Passes (idea stage)

Story idea: the same passes in Israel were held by forts and cities in every era. Pitch in the project files (`passes/pitch.md`).

3D look test, 8 Dec 2026:
1. SRTM tiles N31-N33, E034-E035 (download as in `src/streams/README.md`).
2. `python3 -I dem.py <tiles> <work>` writes `dem.bin`, `dem.json`, `tex.png`.
3. Copy `draft3d.html`, `sites.json` and three.js r128 `three.min.js` into the work folder.
4. `NODE_PATH=$(npm root -g) node shot.js <work> <out>` renders the views.

`sites.json` positions are typed from memory for the look test. Not sourced yet. No roads are drawn: there is no road data yet.

Roads and streams, 8 Dec 2026:
- `python3 -I streams.py ../streams/data.json <work>` writes `streams.json` (the streams story's computed network, 100 km2 and up drawn).
- `python3 -I roads.py <work>` writes `roads.json` from `data/roads_part*.txt`: Roman roads from Itiner-e (static version 2024, zenodo.org/records/17122148, CC BY 4.0). The cloud cannot reach Zenodo, so the extract was made in the browser on Yonatan's Mac and carried over as text; every row has a hash checked by `roads_check.py`. Thinned to about 600 m, fine for a country view, re-extract at full detail for the real page.
- Run these before `dem.py`, which paints both onto the texture. Solid = certain route, dashed = conjectured or hypothetical (the dataset's own labels).
- Colours: green lowlands, tan and brown heights, teal sea, from a reference image Yonatan sent.

Design options, 8 Dec 2026 (Yonatan asked for three dramatically better looks):
- `python3 -I relief.py <tiles> <work>` writes a finer grid and three textures (cast shadows, valley shading): `tex_a.png` vivid atlas, `tex_b.png` night, `tex_c.png` white model.
- `options.html?style=a|b|c&view=carmel|all|yarkon|latrun`: roads and streams are smooth ribbons draped on the terrain (main roads wide, secondary thin, conjectured dashed), tags are placed so they never overlap.
- `NODE_PATH=$(npm root -g) node shot_options.js <work> <out> a,b,c carmel,all` renders them. Fonts come from Google Fonts.
- Yonatan's pick (8 Dec): style d = A made realistic (natural terrain colours, less glow) with B's light beams on the forts and A's white tags on top of the beams. `options.html?style=d`, texture `tex_d.png`.

## Fort table (9 Dec 2026)
- Yonatan's list: 8 passes (Gaza and Ma'ale Akrabim dropped). Timeline runs to the British forts and 1948.
- `data/forts.py` holds the table (one row per pass per era, what the source says, a source per row) and writes `data/forts.csv`. Kinds: F fort, walls or garrison / B battle or camp only / S station or capital only / X found, not counted.
- First pass is from English Wikipedia site pages only. Open: better sources, Castel on the Jerusalem road, Rosh Pinna police fort near the bridge, positions for Atlit, Beit She'an, Beth Horon (`POS` in forts.py has the sourced ones; `sites.json` still has the typed ones).
- `python3 grid.py out.html` draws the draft pass by era grid.

## Step-through (9 Dec 2026, Yonatan's pick: option C)
- No pass by era table on the page (he found it boring). Spine: the terrain picks the spot, and people rebuild on it after every ruin.
- `options.html?style=d&view=ara&road=5&step=1`: one era at a time for Wadi Ara, big year and one line at the bottom, a strip of 13 steps, the beam goes dark at a ruin and comes back. Text is in `STEPS` in the page for now (draft, English only).
- `rec.js <work> <outdir>` saves frames (`window.frame(t)` is deterministic); join with ffmpeg.

## Tour of all eight passes (9 Dec 2026)
- `tour.json` holds the tour: per pass a name, one line on why the terrain forces the road there, a camera, the sources, and the steps (`[label, site name, title, text, f, lat, lon]`, f 1 = built or held, 0 = ruined or empty). Draft English text from the Wikipedia pass. Positions are the page coordinates, except Atlit and Beit She'an (typed, to check).
- `options.html?style=d&view=ara&road=5&step=1` plays it: steps per pass, then a 3 second flight to the next pass. `&only=ara,milek` limits the passes, `&dur=` sets seconds per step. One beam moves to each step's site; labels are rebuilt per pass (`LABELS(view)`).
- `rec.js <work> <outdir> [fps] [dur]` saves frames (env `FROM`/`TO` seconds to split the job, `SHOTS=t1,t2` for stills).
- Tour settings after Yonatan's notes (9 Dec): five key moments per pass, about 3 s a step (`&dur=3`), camera turns 200 degrees around the pass (`&turn=`). In the tour, main roads with a conjectured course are gold dashes and secondary certain roads thin gold, so the road inside a pass shows (Wadi Ara is "conjectured" in Itiner-e). Itiner-e has no road through Wadi Milek at all: nothing is drawn there.
- Today's road (Yonatan asked, 9 Dec): `data/roads_today.py <work>` writes `roads_today.json`, drawn white in the tour. So far Wadi Milek only: Route 67 from the coast to the Highway 6 interchange, then Highway 6 to Yokneam (that is how OpenStreetMap tags it today, not "Route 70"). Fetched from the OSM API map calls in the browser on his Mac; overpass-api.de refuses our queries, do not use it.
- Hebrew (10 Dec, Yonatan: Hebrew matters more): `tour_he.json` has the Hebrew for every pass and step, same order as `tour.json`, plus UI strings and region names. `&lang=he` plays it: panel right to left, IBM Plex Sans Hebrew + Heebo, city names from `cities.json` `he`. The strip of steps keeps time left to right. `LANG_=he node rec.js ...` records it. When the real page is built this becomes `strings.json`.
- Style f (10 Dec, from Yonatan's reference of a terrain model on a dark table): `tex_f.png` from `relief.py` (dry grass plains with soft mottling, moss hills, red rock on steep slopes, slate sea), dark stage, side walls with rock layers. `options.html?style=f&...`, `rec.js` uses it by default since he said "switch" (`STYLE=d` for the old look).
- Lakes (10 Dec, Yonatan saw the Kinneret half empty): the 2000 survey is noisy over water, so `relief.py` takes everything up to 5 m above the most common level in a box around the Kinneret (-216 m) and the Dead Sea (-415 m), fills holes and flattens the surface. `options.html` cuts stream lines that fall on a lake. The water line is the February 2000 one.
- The pass on the map (10 Dec, his ask: "a clear indication of the current passage and its name from all the roads"): each pass in `tour.json` has `mark` (road names from Itiner-e or the today road, plus a hand-typed corridor that says where the pass starts and ends). The tour draws that stretch as a flat red line with a thin white edge (no halo: he found the first glowing version "too much glowing"), dims every other road to 45%, and puts the pass name in a pill under it. The corridor ends are my marking, not a source. Jacob's Daughters Bridge has no road across the river in the data, so it gets the name pill only.

## The page (draft, 10 Dec)

- One source, two languages: `page.html` (`{{key}}`, `L_` strings object), `strings.json` (UI and article text), `tour.json` (English step texts, positions, `mark`) and `tour_he.json` (Hebrew step texts). `python3 src/passes/build.py` writes local `draft.html` and `draft-en.html`; `build.py preview <dir>` writes a self-contained folder (used for the private preview artifact); `build.py site` writes `/passes/` and `/passes/en/` and needs Yonatan's go. Not in `STORIES` yet, no share images yet.
- `python3 -I web_assets.py <work>` makes the web-size files from the work folder: `assets/dem.png` (elevation, 16 bits in red and green), `assets/tex.jpg` (style f texture, 2048 px), `data.json` (roads, today's road, streams, cities).
- The page: dark map stage on top (fixed design), light article below. The reader picks a pass (chips on desktop, arrows on phones), the five key moments play at 3 s each while the view turns 200 degrees, then it stops and offers the next pass. Nothing plays all eight on its own. Drag sideways turns the view. Below: opening text, legend, one block per pass with every step and its sources, data notes.
- `NODE_PATH=$(npm root -g) node src/passes/check_page.js <out>` screenshots both languages at 1440 and 390 px and prints sideways overflow (three.js is served from a local copy, cdnjs is blocked in the cloud).
- Working title, not picked by Yonatan: אותם מעברים, כל אימפריה מחדש / Same Passes, Every Empire.
- Flat map (10 Dec, his ask for "a real 2d map"): `#flat` in the article, the same relief texture seen from above with the main Roman roads, today's roads, the eight pass stretches in red, a dot per site and a few cities. Pass names are buttons that open the pass in 3D. Label sides are in `SIDE` in `page.html`.
- His point to carry in the text (10 Dec): the roads we drive today are the same ones all along, and the towns and forts on the way have been there a long time. It is paragraph `p3` in `strings.json`.
- Today's road (10 Dec): six more passes came through the OSM API in the browser on his Mac and are in `data/roads_today_raw.txt` (hash per line), read by `data/roads_today.py`: Route 65 Wadi Ara, 444 at the Yarkon gap, 4 on the Carmel coast and the Ladder of Tyre, 71 to Beit She'an, 91 at the bridge. Method: every way with that ref inside a corridor, averaged in 300 m steps along a hand-typed guide line. Highway 1 came on a later try and was refetched cleanly on 13 Dec (smaller tiles, every tile answered); on any retry copy the result out at once. On the page today's roads stay white while the Roman roads step back; the bridge's red stretch now follows Route 91.
- Look (10 Dec): out of three ultra modern options (glass, mono, topo) Yonatan picked topo: dark map with contour lines every 50 m and a 0.1 degree grid drawn in the terrain shader, JetBrains Mono for meta and numbers with Heebo and Inter for text, cyan UI accent, red pass, a coordinate and SRTM height readout for each site.

## Map labels (10 Dec, Yonatan's notes)

- Each place has one fixed name on the map tag (`site` in tour.json and tour_he.json, keyed by "lat,lon"), with the name of the time small under it when it differs (Tel Yokneam / Caymont). `same` lists spellings that count as the same name.
- The Yarkon is a river only from its springs at Tel Afek. `dry.py` follows the flow-model segments that reach Nahal Yarkon and marks the parts east of the springs (and north of 32.0, so the Ayalon branch is left alone) as dry; the page draws them thin and dashed. "מקורות הירקון" is a pinned water label with a dot.
- Pinned labels (`pin`): Haifa, Jerusalem, Zikhron Yaakov, Afula, the Yarkon springs. They are looked for up to 50 km away, go first, and may sit in the sky area if they don't touch the headline.
- Water labels: Kishon, Jordan River (twice), snapped to points on the named streams in streams.json.
- The Ladder of Tyre pass is called Rosh HaNikra; the why line says the old name.
- Flight between passes: 3.2 s, low arc, smootherstep (the 1.8 s high arc made him dizzy).

## Sources check (13 Dec)

- Every key step was read against its source page. Fixed: Legio is about 1 km south of the mound (not "a mile", and no "500 empty years"); the post road runs from Egypt, not Cairo; Megiddo prison is not said to be the old police fort, so that line is gone; Yokneam's double wall is a late 800s BC rebuild; Aphek's walls are up to 3.5 m wide; Beth Shean's end of Egyptian rule is a 12th century ash layer, no exact 1150 date; Rosh HaNikra tunnels were cut by Allied army engineers (the source credits South African sappers); the 1918 bridge arch fell in the battle, the source does not say who blew it.
- Added sources beyond Wikipedia: UNESCO Biblical Tels (Megiddo, also confirms its position), Harvard Yoqne'am III report (Middle Bronze walls), levantineceramics.org (Aphek position and role), Tel Dor Excavation Project (Persian walls), Jewish Virtual Library / Encyclopaedia Judaica (Beth Shean).
- Positions: Beth Shean moved to Mazar's map reference 1977.2124 (Palestine grid, converted with pyproj EPSG:28191): 32.5054, 35.5050. Atlit castle stays at 32.705, 34.934, on the headland in the elevation grid and within about 1 km of the Wikipedia grid reference 144/233; Le Destroit is drawn at the castle, it stood on the ridge just east of it.
