# Skyline (working notes)

Story idea (Yonatan, 2026-12-04): the tower skyline of Gush Dan and its explosive growth in height.
Status: data collection. Nothing built, nothing published.

## Sources collected

- `data/wiki_israel_2026-12-04.csv`: English Wikipedia "List of tallest buildings in Israel", read 2026-12-04.
  Completed buildings 120 m and up (sections Main, Additional) with city, height, floors, year, use,
  plus under construction 150 m and up (UC). Years for UC rows are expected years, many blank.
- English Wikipedia "List of tallest buildings in Ramat Gan" (100 m and up, Ramat Gan only) and
  "List of tallest buildings in Tel Aviv" (older, stale under-construction table). Not saved yet.
- Skyscraperpage city lists (Ramat Gan cityID=886): floors and year, many years blank, status stale.
- CTBUH Skyscraper Center: only the top 10 per city is free, the rest needs CVU membership.

## Decisions

- Threshold: 120 m and up (Yonatan, 2026-12-05). One source covers every city the same way.
- Cities: Tel Aviv, Ramat Gan, Givatayim, Bnei Brak, Petah Tikva, Holon, Bat Yam (Ramat HaSharon's Glilot tower flagged, not decided).

## Cross-checks done

- Shalom Meir Tower: CTBUH 142 m, 36 floors, 1965. SKYDB the same (32.064224, 34.769728).
- Beyond Office Tower: CTBUH 307.5 m, 70 floors, completed 2026.
- Heights should come from one source for the record line. CTBUH per-building pages are free, the city lists are not.
- SKYDB (skydb.net) has per-building pages with years and map links; search pages are blocked to bots, exports need an account.

## Known conflicts

- Shalom Meir Tower: 120 m, 129 m and 142 m in different Wikipedia tables.
- Moshe Aviv Tower: 235 m (Wikipedia) vs 244 m (CTBUH).
- Tallest-building record: Wikipedia Israel list says Shalom Meir 1965-1987, Marganit 1987-1999
  (138 m with its mast, 17 floors), Azrieli Circular 1999-2001, Moshe Aviv 2001-2017, Sarona 2017-2024, Beyond 2024 on.

## Tower table (data/towers.csv)

`build_table.py` joins the Wikipedia list with OpenStreetMap positions (`data/osm_towers_2026-12-05.psv`,
buildings 110 m+ or 32+ floors in the Gush Dan box, pulled 2026-12-05 from the Overpass mirror maps.mail.ru
through the browser on Yonatan's Mac; overpass-api.de answered 406). Data (c) OpenStreetMap contributors, ODbL.
Matches are by hand; `match=hf` means matched by height, floors and place, not by name.
130 towers: Wikipedia (Gush Dan cities, duplicates dropped) plus `data/additions.csv` (5 towers missing from Wikipedia,
a source per row), with `data/overrides.csv` for status/year fixes from CTBUH. 113 located; not located: Aviv Rothschild
(completed) and 16 under construction. Completed, without Ramat HaSharon: 100 towers, 64 of them from 2015 on.
Outside Tel Aviv: 10 before 2015, 33 from 2015. `preview.py` draws a rough check chart (not the design).

The Wikipedia list is not complete. Towers 120 m+ in OSM or the Ramat Gan list but not in it:
Sky Tower (OSM 135, but CTBUH 105 m: left out), Hadar Al HaYam, Bat Yam (135, no source yet), Beyond Residential (200, under construction?), and unnamed OSM buildings of
150, 194, 165 (x4) m. Each needs a year from a source before it goes in.

## Not reachable from the cloud workspace

Tel Aviv GIS (gisn.tel-aviv.gov.il), the Tel Aviv open data portal, OpenStreetMap Overpass, Wikipedia API.
Pull these from Yonatan's Mac when it is connected.

## First count (Gush Dan cities, completed, 120 m and up, Wikipedia)

94 towers. By completion year: 1 in 1965-69, 1 in 1985-89, 2 in 1995-99, 19 in 2000-09,
11 in 2010-14, 23 in 2015-19, 31 in 2020-24, 6 in 2025-26.
Outside Tel Aviv: 9 before 2015, 31 from 2015.

- Neve Nof Tower: 158.5 m (Wikipedia) vs 168.3 m and 2014 (CTBUH).
- Beyond Residential: Wikipedia under construction, CTBUH completed (year not given).
