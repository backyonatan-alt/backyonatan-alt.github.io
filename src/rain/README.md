# Rain story (London's Rain in a Third of the Hours / אותו גשם כמו בלונדון, בשליש מהשעות)

Hebrew at /rain/, English at /rain/en/ (not published yet). Started 6 Dec 2026, during the 2-6 Dec storm.

## Data
- `fetch_isd.py`: hourly "was it raining" at Ben Gurion (LLBG) and Heathrow (EGLL) from NOAA ISD on S3, 1973 to Aug 2025 -> `data/hours_<ICAO>.csv`. Runs in the cloud workspace.
- Sep 2025 on: Iowa Environmental Mesonet METAR archive. The host is blocked in the cloud workspace, so it is read in the built-in browser on Yonatan's Mac (fetch asos.py with data=metar from the mesonet page, same wet rule), copied as a compact day list and decoded by `decode_recent.py <ICAO> <txt>` -> `data/hours_<ICAO>_recent.csv`. Re-do this once the rain stops, then `prep.py` and `build.py`.
- `fetch_daily.py`: daily mm from GHCN-Daily (Bet Dagan ISE00105694, Heathrow UKE00107650, Tel Aviv Reading IS000002011).
- `prep.py` -> `data.json` and prints every number the text uses. Check the text in `strings.json` against it after each refresh.

## Rules of the wet hour
An hour is wet if any report in it shows RA, DZ, SN, GR, GS, PL, SG or UP in the present-weather group (SH/TS/FZ prefixes allowed, VC and trend groups ignored), or, without METAR text (before ~2011), ISD MW1 code 50-99 except 98.
Before 2011 the coding differs and 1973-1998 have many missing hours (mostly night): the 5-day streak is a record both since 1973 and since 2000, when the record is almost complete.

## Open
- This week's mm: not in open data yet. IMS publishes a storm summary PDF (סיכום פרק הגשם) a few days after; add a line from it.

## Build
`python3 src/rain/build.py` (drafts) / `python3 src/rain/build.py site`; `NODE_PATH=$(npm root -g) node src/rain/og.js` for `rain/preview.png` and `rain/card.png` (needs @fontsource/heebo and rubik).
