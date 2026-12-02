# Streams (working title: לאן הולך הגשם שלכם?)

Live at https://yonatanback.com/streams/ since 2026-12-02 (`python3 src/streams/build.py site`, then `node src/streams/og.js` for the share images). Hebrew, RTL: tap the map or search a locality and a drop runs downstream to the Mediterranean, the Dead Sea or the Red Sea.

## Method

Flow is computed from elevation, not surveyed. It shows where water would run by slope. The page must say so. The animation shows direction only, never amounts of water.

1. `dem.py <tiles dir> <work dir>`: ten SRTM 1 arc-second tiles (N29 to N33, E034 and E035) averaged to a 3 arc-second grid (about 90 m).
2. `flow.py <work dir> <osm_waterways.json>`: priority-flood fill and D8 flow directions. Outlets are the Mediterranean, the Gulf of Eilat, the Dead Sea surface and the grid edge. OSM rivers and streams are cut 10 m into the surface first, so flat country follows the mapped channel. Canals and drains are not used.
3. `export.py <work dir> <src/settlements/data/bycode2023.xlsx> <osm_waterways.json>`: streams are cells with 4 km2 or more upstream. Writes `data.json`: segments, a 0.01 degree lookup grid for taps, lake outlines, area shares, stream names, all CBS localities.
4. `python3 build.py`: writes a local `draft.html` (not committed). `python3 build.py site` writes `streams/index.html`.
5. `check_hydrorivers.py <work dir> <HydroRIVERS .shp>`: independent check. 94 to 96% of HydroRIVERS points are within 500 m of a computed stream.

Run the scripts with `python3 -I`. Needs numpy, scipy, numba, scikit-image, pillow, pyshp, openpyxl, pyproj. `outline.json` in the work dir is Israel and the West Bank/Gaza polygons from world-atlas 10m.

## Raw data (not in the repo)

```
mkdir -p ~/streams-data && cd ~/streams-data
for la in 29 30 31 32 33; do for lo in 034 035; do curl -fsSO "https://s3.amazonaws.com/elevation-tiles-prod/skadi/N$la/N${la}E$lo.hgt.gz"; done; done
curl -fS -A "data-stories-streams/1.0 (yonatanback.com)" -o osm_waterways.json --data-urlencode 'data=[out:json][timeout:300];way["waterway"~"^(river|stream|canal|drain)$"](29.3,34.1,33.5,36.0);out tags geom;' https://overpass-api.de/api/interpreter
curl -fsSLO https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_eu_shp.zip
```

Downloaded 2026-11-30. Credit OpenStreetMap and SRTM on the page.

## Numbers (model output, 2026-11-30)

Share of land area by where the water ends, Israel with the West Bank and Gaza: Dead Sea 46%, Mediterranean directly 45%, exits west into Sinai 7%, Red Sea 2%. Israel alone: 46, 42, 9, 3. The Golan is outside the outline used for the shares.

## Known limits

- The western Negev leaves the map into Sinai, where the data ends. Published studies of Wadi El-Arish (Sinai's largest drainage system, about 21,700 km2, outlet on the Mediterranean near El-Arish) put those streams in its basin, so the page labels them "לים התיכון, דרך סיני" in their own gray colour and the method note says this leg was not computed. Counted that way the Mediterranean gets about 52% (45% directly plus 7% through Sinai) against 46% for the Dead Sea, so no title may say the Dead Sea gets more than the Mediterranean (Yonatan approved this fix on 2026-12-02).
- Closed basins are forced to spill. The Yotvata salt flat runs to Eilat in the model.
- Lake outlines (Kinneret, Dead Sea and its ponds) are the flat water surfaces in the 2000 elevation survey.
- A name shows only if a segment lies along an OSM way of that name for half its length, and the drop follows that name for 2 km or more. Names cover about a quarter of the computed stream length.
- Yonatan's picks (2026-11-30): streams drawn at equal weight on both sides of every border, thin border lines. Fixed dark stage that opens the page full width with the headline on it (layout B), neon colours (blue Mediterranean, pink Dead Sea, green Red Sea, gray for what leaves the map), no glow, medium density (streams with 12 km2 or more upstream are drawn; taps still use the full 4 km2 network). The first light design is gone. Animation: the map draws itself from the sources down to the sea, never from the sea inland (Yonatan rejected that direction).

## Article sections (draft, 2026-11-30)

Below the map stage, in this order: the watershed line (map with the divide and city dots), the area shares (four small maps), area against localities (two bars), the long and short journeys (a clickable list that runs the drop on the main map), and how it was made. Every number in the text and charts is filled in by the page from `data.json`, nothing is typed by hand. Headline kept: לאן הולך הגשם שלכם?

- Localities: 1,319 CBS 2023 localities with coordinates inside the map. The CBS "area" pseudo-records are dropped. 76% drain to the Mediterranean, 23% to the Dead Sea.
- The area shares cover Israel, the West Bank and Gaza without the Golan, while the locality list is the CBS file (it includes Golan and West Bank Israeli localities and no Palestinian ones). The two bars do not share a denominator. The page says what each one counts.
- A locality is one point (the CBS coordinate). Jerusalem sits on the divide and its point falls on the Dead Sea side.
- Stream name labels on the main map: automatic (about 14 inside the country by mid-course catchment, plus up to 3 beyond the border), Yonatan picked automatic over a hand list.
- Opening animation: 4.5 seconds, sources to sea (7.5 was too long, 2.5 too fast). Outline: Green Line, Golan outside, strong white border. Yonatan's picks, not to be changed.
