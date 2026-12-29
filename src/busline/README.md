# Your bus line: how often it comes in pairs (first look, 28 Dec 2026)
Not on the site. A reader types a line number and gets their own answer. Idea: Yonatan, 28 Dec 2026.

## Data
- Ministry of Transport bus positions through Hasadna's Open Bus Stride API. No key. Reachable from the cloud workspace (28 Dec; another thread got a 403 the same day). Whole country. Past days can be fetched: tested back to 10 June 2026.
- Each report carries the bus's own distance from the start of the route, about one report a minute. Terminal waiting shows as distance 0.
- Ask by line and scheduled start time: 5 to 15 s per line direction and day. Asking by report time is about 20 times slower. 15,000 rows a call at most. 3 calls at a time; some 500 errors, a retry fixes them.
- Test set (`lines.json`): 66 line directions. The 11 frequent Dan lines plus a random draw by how often lines run, all over Israel. Days: Sunday to Thursday, 22-23 Nov, 13-17 and 20-21 Dec 2026, no Hanukkah (4-12 Dec) or storm days. 8 or 9 days for the frequent lines, 4 for the rest.
- Raw files are not in the repo. `fetch.py` gets them again.

## Method
Pair = 2 minutes or less after the previous bus of the same line and direction, 06:00 to 22:00. Main number = average over nine points, 10% to 90% of the route. Trip time = 2% to 98% of the route, medians, 16:30-18:00 against after 20:30, shown only with 15 trips or more in each.
Check: line 4 on 15 Dec gives 18 to 27% near the end, by direction, the earlier separate count (other method) gave 23%.

A day counts only if most of the timetable is seen. Dropped for that: shuttles 813, 814, 862 to 864 (they report nothing between the two ends), Extra Jerusalem 55 and a few small lines.

## How much data is enough (from the test set)
- One day can be off by 4 points either way for a typical frequent line, 7 for the worst. Ten days: about 1, 2 for the worst. So: ten regular weekdays.
- A bus every 15 minutes or more often: a real number. Every 15 to 30 minutes: mostly "almost never", which is still an answer. Rarer than that: leave out.
- Tue 15 Dec 2026 timetable, busiest direction: 248 lines with 65+ trips a day (about every 15 min), 834 with 32+ (about every 30), of 2,592.

## The article (started 29 Dec 2026, Yonatan's pick: a Data Stories article)
- `lines.json`: 1,626 directions of 873 lines with 30+ trips on Tue 15 Dec, the most common variant of each direction. 523 directions with 60+ trips get ten weekdays, the rest four.
- The download runs as a one-off GitHub workflow, `.github/workflows/busline-fetch.yml`, started 29 Dec (run 52469243920). Ten parts, raw files as run artifacts `raw-0` to `raw-9`, kept 30 days. The workflow file was removed before the merge; it is in the history of PR 31. The page went live 29 Dec at Yonatan's go, first with 313 lines, then all: 854 lines, 1,580 directions, 473,929 buses. The other 46 directions send too few reports to count (park and ride shuttles 811-815 and 861-864, and a few others such as 292, 166, 242, Extra 55).
- Then: unpack all parts into one folder, `python3 prep.py <raw>`, `python3 build.py` (draft/) or `build.py site`.
- `names.py` makes `stops.json` (4 MB, not in the repo, copy in the project files under bus-line/) and `cities.json` from the timetable file.
- Texts in `strings.json`, both languages. Check every title in the general section against the full data: they were written on the test set.

- Several routes under one line number: only the most common one is counted. `variants.py` finds the directions where it is under 80% of the trips (92 on the page, such as Jerusalem 19 towards Mount Scopus, 59%), and the page says so on the result (`v` in `index.json`, `variant` in `strings.json`).

## Files
fetch.py, prep.py (writes busline/data), page.html, strings.json, build.py, og.js (share images), design-review.md, stops.json (stop names from the timetable).


## Bus lanes check (29 Dec 2026, Yonatan's question, not on the page)
Do lines with more of their route in bus lanes come in pairs less often? Ordinary lanes: no difference found. Haifa's Metronit: about half the pairs on average, but not on line 3.
- Lanes: Ministry of Transport layer "נתיבי העדפה קיימים" (data.gov.il, updated 7 Dec 2026). The file download is blocked from the cloud, the table API works: `datastore_search?resource_id=a853e465-b435-445c-b38b-26fadd795df5`. Start, end, length, hours and type per segment, not the full shape. Cancelled segments, junction priority, carpool lanes and lanes opening after Nov 2026 are out. 964 segments, 601 km. A segment counts for a line if its start and end sit within 25 m of the route in the right order and the distance between them fits. Lane streets in Tel Aviv's own city layer (78 km) are in the Ministry list for 93% of the length, by street name.
- `lanes/`: `shapes.py` (routes from the timetable), `lanes.py` (match), `cells.py` (500 m stretches), `stretches.py` and `lines.py` (results). Paths point at a scratch folder (`/tmp/w`), change them to re-run.
- Lines: at a bus every 15 minutes or better, without the Metronit, 10 points more of the route in a lane goes with -0.04 points of pairs (-0.26 to 0.19), same frequency, length and stop density. 24 lines with 30%+ of the route in a lane: 5.7% pairs, against 5.4% on lines of like frequency and length with almost none.
- Same line, stretch with a lane against stretch without: no difference in new pairs, median time or spread of times (10th to 90th percentile within the hour), also 15:00 to 19:00. Same road, lane one way only (275 places): no difference either.
- Metronit, corrected 29 Dec (the first count missed lines 3 and 5): five lines, 52% to 94% in lanes. Pairs by line: 1 9.0%, 2 2.8%, 3 13.7%, 4 4.6%, 5 0.6%, average 6.1% against 10.9% expected from the 44 other lines with a bus every 11 minutes or better (linear on log frequency; 10.0% from the six nearest lines). Line 3 is like an ordinary line. Line 1 reaches 17 to 20% near the end of its route. English Wikipedia: 40 of 60 km dedicated, long buses on some routes; priority at lights not confirmed, so not claimed.
- Chart: `metronit()` in `page.html`, strings `mt_*`. Live since 29 Dec at Yonatan's go.
- Limits: lanes are put where traffic is worst, so a comparison can hide a real gain. The fair test is the same street before and after a lane opened.

## One minute instead of two (29 Dec 2026, two readers on X, check only)
`lanes/one_minute.py`. Pairs at the start (3% of the route), one third, two thirds, and 90%:
- Hours with 10+ departures (20 directions, as the reader suggested): 2 min 2.7, 8.7, 18.1, 21.3%. 1 min 1.2, 3.9, 9.6, 11.6%.
- Line 4 in Tel Aviv, both directions, all day: 2 min 5.8, 13.5, 19.0, 23.7%. 1 min 3.0, 6.7, 10.1, 13.6%. No line averages 10 an hour over the whole day; line 4 has 10+ departures in four hours one way (6, 7, 8, 14) and one the other (12).
- Trust: reports are about a minute apart (line 4 median 73 s). Dropping a report and guessing it from its neighbours misses by 11 to 12 s at the median, 32 to 36 s for one in ten. Adding that error again moves the one-minute shares by 0.3 points at most, so the shares hold; a single pair near 60 s can fall on either side.
