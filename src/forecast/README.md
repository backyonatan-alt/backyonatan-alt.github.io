# forecast (working files, no page yet)

Idea: almost every weather app sits on the same few global models. Which one got the rain right
in Israel, how many days ahead, and does the AI model (ECMWF AIFS) beat the physics ones?
Main measure: rain. Yonatan picked it, 2 Dec 2026.

## Status, 2 Dec 2026

- `fetch.py` ran on Yonatan's Mac (the host is blocked from the Claude workspace). 48 raw files,
  about 10 MB, in `~/forecast_raw` on his Mac. Not in the repo.
- All four model ids work. AIFS starts mid-winter 2024-25, so the first full winter with all four is 2025-26.
  ICON has no 7-day-ahead values.
- `check.py` compares models to each other. No measured rain yet, so no accuracy finding yet.
- GFS and ICON beyond 4 days ahead are not usable as downloaded: GFS season totals fall to about a third
  at 5-7 days, ICON rises by half or more at 5-6. Cause not confirmed (looks like the "seamless" mix changing
  time step or model). Until explained, compare the four models at 1-4 days only. IFS and AIFS look steady to 7.
- Measured daily rain: NOAA GHCN-Daily has no Israeli station with rain after Aug 2025 (`fetch_obs.py` output). Out.
  Real source is the IMS station API, which needs a token. Yonatan has an email draft asking for one.
- `data/ims_monthly_rain.csv`: IMS monthly rain for Oct 2025-Apr 2026, read from the monthly summary PDFs
  (source per row). Monthly sums match the IMS season table within 1-3 mm.
- `monthly.py`: model monthly totals vs those figures. One winter, three points, monthly only:
  all four models give Jerusalem far too little rain (21% to 64% of measured, 1 day ahead);
  AIFS has the closest season total in all three cities at 1 day ahead; IFS gives Tel Aviv 67% too much.
  Not yet a finding for the article: needs daily measured rain and a look at grid cell vs station.

- `data/ims_event_rain.csv` + `events.py`: IMS event totals for the two big Dec 2025 storms (Byron 7-12 Dec,
  26-29 Dec) vs what each model forecast for those days, 1 to 7 days ahead. Two storms, three stations:
  AIFS had both storms a week ahead at roughly the final size and barely moved after; IFS a week ahead had
  a fraction of it. GFS and ICON at 5-7 days are not usable (artifact above). Days are UTC days.

- Five storms now (13-16 Nov, 24-25 Nov, Byron, 26-29 Dec, 12-13 Jan), 15 storm-by-city cases, 683 mm measured.
  `events.py` writes `events_summary.json`. AIFS total is flat from 7 days to 1 day (411 to 422 mm, about 60%).
  IFS climbs from 155 (23%) to 521 (76%). Average miss per case: AIFS 21-25 mm at every lead, IFS 29-39.
  IFS ends closer on the total because it overshoots Tel Aviv and undershoots Jerusalem and the two cancel.
  Left out: 6 Dec 2025 (no rain at these stations) and 18-19 Mar 2026 (table could not be read reliably).
- `draft_chart.js` renders `draft_chart.png`, a first draft of the opening chart at 390 px. Yonatan has not approved it.

- `draft_chart_b.js` renders `draft_chart_b.png`: average miss per storm case by days ahead. Yonatan asked for
  this version over the share-of-rain one (2 Dec 2026). Not approved as final.
- No IMS token: Yonatan decided not to request it (too much work). The article stands on the IMS storm summaries
  and monthly tables. So no day-by-day test and no "search your town".

- Page draft: `page.html` + `prep.py` (writes `data.json` from the raw files) + `build.py`.
  `python3 src/forecast/build.py` writes a local `draft.html`. `build.py site` writes `/forecast/` with analytics
  and share tags, and needs Yonatan's go. No `preview.png`, home row or reel yet. Every number in the text is
  filled by the page from `data.json`. Headline "מי ידע שיירד גשם?" is Claude's pick, not yet Yonatan's.
- Yonatan asked for the method note to be short (three bullets). Keep it that way.
- Left out of the page on purpose: "ten times faster, a thousandth of the energy" (source is about another AIFS version).

- Playable map (2 Dec 2026): Yonatan found the line charts not interesting enough and asked for something to play,
  a map with the rain. Now the opening figure: two maps (AI, physics), forecast storm rain per 0.25 degree square,
  playing from 7 days ahead to 1, with measured storm totals at IMS stations as dots and a live average miss per map.
  Squares are drawn as they are, not smoothed. `fetch_grid.py` (run on his Mac, output in `~/forecast_raw/grid`)
  -> `prep_grid.py` -> `grid.json`. Outline comes from `src/settlements/map.json`.
- Station tables: `data/ims_event_stations.csv` (289 rows, three storms), read from the PDFs by a model.
  Spot-check before publishing. Stations sit at the locality of the same name; about 30 names had no match and are dropped.
- A week ahead, share of the rain measured at the placed stations: 26-29 Dec AI 58%, physics 9%; Byron 76% and 30%;
  12-13 Jan 74% and 37%.
- Known gap: 8 coastal squares are empty because the first download snapped them to the nearest land square.
  `fetch_grid.py` now asks for the nearest square. Needs a rerun into a new folder (`~/forecast_raw/grid2`).

- Yonatan found the squares "too mosaic" and asked for better graphics (2 Dec 2026). The map is now a smooth field
  on a canvas (bilinear between square centres, display only, say so in the method note), clipped to the land and
  faint over the sea, with continuous playback. Two looks to pick from: light, and dark with `?look=dark`. Not picked yet.
  The 8 squares missing from the first download are filled from their neighbours for display until the rerun (`grid2`).
- He wants time to run left to right, like numbers, not right to left like Hebrew: the play slider goes week before
  (left) to day before (right), same as the line charts.

- Yonatan asked for the changes on the map to be clearer (3 Dec 2026). Now: rain in eight stepped classes, not a
  continuous ramp, so a change of class shows when it plays; under each map a big live share of the rain measured at
  the stations with a bar (this replaced the average miss); playback moves and then holds on each day; days 7 to 1
  numbered under the slider, left to right. He has not confirmed it or picked light or dark yet.

- Yonatan's pick (3 Dec 2026): he liked the smooth continuous flow better than the stepped classes with holds,
  but with the stronger colours of the stepped version. So: continuous ramp through the same anchors
  (light blue to deep blue to purple), continuous playback, no holds. Do not bring back steps or holds.
  The share number and bar under each map and the numbered days stayed.

- Yonatan picked the dark map (3 Dec 2026). `LOOK` is fixed to dark in `page.html`. On the dark ramp more rain is
  brighter, so the legend says a dot brighter than its background means more fell than forecast.
- `grid.json` is now built from the second download (`~/forecast_raw/grid2`, nearest-cell selection). It still has
  104 squares: the same 8 coastal points come back as a neighbouring square either way. They stay filled from
  neighbours for display, and stations inside them are left out of the share number. Shares moved by a point or two.

- Station numbers checked (3 Dec 2026): a second read of the three tables, asked for in a different order,
  matched all 289 saved rows (`data/check_station_csv.py`). The reports' own prose agrees where it names a station:
  Atlit 212 and Nahal Me'arot 209 in Byron, Timorim 148 and Ma'ale Adumim 74 on 12-13 Jan. Limit: both reads used the
  same tool on the same PDFs, so this is not a check by eye. Four Dec 26-29 rows the reads marked unsure stay out
  (Rosh Haniqra, Merom Golan Picman, Afula Nir HaEmek, Zefat Har Kenaan), and so does Qevuzat Yavne.
  Not checked: where each station sits. They are drawn at the town centre of the same name.

- Hook (Yonatan's, 3 Dec 2026): the page opens with "הידעתם שכמעט כל תחזית מזג אוויר בעולם נשענת על אותו קומץ מודלים?"
  then "בדקתי ארבעה מהם מול הגשם שירד כאן בחורף שעבר. אחד מהם הוא AI." He first wrote "the same four models";
  that is not accurate (there are more global models, four were tested), so it says "קומץ". The map follows, then Byron.

- Bilingual (3 Dec 2026): Yonatan asked for a full English version too, and to follow the site's new language setup.
  The home page became bilingual the same day (English at `/`, Hebrew at `/he/`), so this article follows it:
  Addresses follow the Languages section of CLAUDE.md (added the same day, settlements is the model): the original
  language at `/forecast/` (Hebrew), the other at `/forecast/en/` (English), a language link at the top of each,
  hreflang links, "All stories" going to `/he/` from the Hebrew page and `/` from the English one. An earlier draft
  of this build had it the other way round (English at `/forecast/`); that was wrong and is fixed.
  The chart texts are read as `T.key` here, not `S.key`, because `S` is already the summary data in this page.
  `page.html` is now a template with `{{key}}` tokens and no text; all text is in `strings.json` (Hebrew and English,
  `js` for chart texts). `build.py` writes `draft.html` (Hebrew) and `draft-en.html` (English), or with `site` both
  site pages. The CSS uses logical properties so one sheet serves both directions. Stations carry an English name.
- To do at go-live for the bilingual part: in `STORIES` in `src/home/build.py` add the story with `langs=['he','en']` and
  `paths={'en': 'forecast/en/'}`, and add forecast to the "In both languages" list in CLAUDE.md. Share images in both languages
  (`forecast/preview.png` Hebrew, `forecast/card.png` English, as the Languages section says). Not done, needs Yonatan's go.
- Bug found and fixed while doing this: the storm-by-storm chart had lost its startup lines in the map rework and
  was empty. The page check now fails on any empty chart title or number.

- Share images: `og.js` renders `preview.png` (Hebrew) and `card.png` (English) from the built drafts, dark, with
  the two maps a week before the 26-29 December storm and the two percentages read from the page. Shown to Yonatan
  3 Dec 2026, not yet approved, not yet in `/forecast/`.
- Home row: the proposed `STORIES` entry is in `home_row.txt` (both languages). Tried in a scratch copy of the site,
  both home pages build and link to the right version. Not added to `src/home/build.py` yet, needs his go.
- Yonatan approved the Hebrew and English text (3 Dec 2026). Open: which of the four charts under the map stay.

- Yonatan's pick (3 Dec 2026): under the map keep chart A (average miss) and chart D (the whole winter, Jerusalem);
  drop B (share of rain by day, it repeated the map) and C (storm by storm picker). B's finding stays as a sentence.
  So the page has three figures: the map, A, D. Do not bring B or C back.
- `check_page.js` checks both drafts (overflow, errors, empty texts, the charts actually drawn). Run it after any change.

- LIVE (3 Dec 2026): Yonatan gave the go. Published at `/forecast/` (Hebrew) and `/forecast/en/` (English), with both
  share images, the home row in both languages and re-rendered home share images. No reel yet.

## Open

- Measured rain to compare against: station data (IMS, or NOAA GHCN-Daily for Bet Dagan,
  Jerusalem, Beer Sheva). Not checked yet. Do not use a reanalysis as "what really fell" without saying so.
- Open-Meteo carries the open 0.25 degree ECMWF IFS, not the full 9 km one. Goes in the method note.
