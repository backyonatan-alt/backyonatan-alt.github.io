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
- Suspect: `gfs_seamless` totals drop to about a third at 5-7 days ahead, and `icon_seamless` jumps at 5-6.
  Probably the "seamless" mix switching models or time steps. Explain or replace before using those leads.

## Open

- Measured rain to compare against: station data (IMS, or NOAA GHCN-Daily for Bet Dagan,
  Jerusalem, Beer Sheva). Not checked yet. Do not use a reanalysis as "what really fell" without saying so.
- Open-Meteo carries the open 0.25 degree ECMWF IFS, not the full 9 km one. Goes in the method note.
