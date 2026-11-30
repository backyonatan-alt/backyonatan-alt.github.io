# Geddes blocks (working files, no page yet)

Hebrew data story on the Geddes plan block gardens of Tel Aviv: which blocks got the garden the plan promised.

- `data/gardens.csv`: the 30 gardens with founding year as printed in the survey table (p. 135); `year` is the mid-decade for "שנות ה-50/90".
- `data/blocks.csv`: one row per urban block, transcribed 30 Nov 2026 from the block contents table (p. 107) of
  "עיר גינות: גינות הבלוק בתכנית גדס בתל אביב", booklet א, Ruth Liberty-Shalev and Adi Har-Noy, Dec 2022
  (Tel Aviv-Yafo Municipality and the White City Center). Columns: block code, the main street on its south side (the table groups blocks between main streets),
  Geddes garden(s), footpath(s), public building(s). Several names in one cell are split with `;`.
- Check: 63 blocks, 26 with a garden (30 gardens), 23 with a public building, 10 with both, 24 with neither.
  The survey states 30 gardens, 42%, 39% and 61%; the public building count (37% here) still needs a proofreading pass.
- The survey PDFs are rights-reserved and are not in the repo. Use its facts with credit, never its maps or images.

## Map (in progress)
- OSM source: four exports of https://www.openstreetmap.org/api/0.6/map?bbox=... covering 34.764,32.068 to 34.792,32.102
  (downloaded 30 Nov 2026 by Yonatan). The raw .osm files (23 MB) are not in the repo; put them in `osm/` next to `scripts/`.
- `scripts/load.py` merges the tiles, `scripts/faces.py` cuts blocks along the main streets (check image),
  `scripts/map.py` draws the base map (Apple Maps-like look: cream land, white streets, grey houses, pale parks, blue sea)
  with the survey gardens matched so far in dark green. All 30 gardens located. דבורה אופמן confirmed by Yonatan (coordinate). Pins only, no shape in OSM: השופטים (the community garden on 668 St, coordinate from Yonatan) and ז׳ן ז׳ורס (placed at the middle of the street, not yet confirmed); the block outlines are not on the map yet.
- A schematic grid version of the page was tried and rejected by Yonatan: he wants a real map like /block/. Do not go back to the grid.
- Yonatan's picks so far: a real map, never the grid; Apple Maps as the look; gardens as soft light green with a small green tree pin and the name under it (he hated flat dark green fills).
- His own block is the Shimshon HaGibor block, J 2 in the survey: no garden, the Zamenhof clinic stood on the public plot.
