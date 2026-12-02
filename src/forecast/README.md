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

## Open

- Measured rain to compare against: station data (IMS, or NOAA GHCN-Daily for Bet Dagan,
  Jerusalem, Beer Sheva). Not checked yet. Do not use a reanalysis as "what really fell" without saying so.
- Open-Meteo carries the open 0.25 degree ECMWF IFS, not the full 9 km one. Goes in the method note.
