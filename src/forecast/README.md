# forecast (working files, no page yet)

Idea: almost every weather app sits on the same few global models. Which one got the rain right
in Israel, how many days ahead, and does the AI model (ECMWF AIFS) beat the physics ones?
Main measure: rain. Yonatan picked it, 2 Dec 2026.

## Status, 2 Dec 2026

- `fetch.py` is written but has NOT run. The Open-Meteo host is blocked from the Claude workspace.
  Model ids in it are unchecked; its coverage table shows which came back with numbers.
- No data pulled, no finding yet. Do not write any conclusion before the numbers exist.

## Open

- Measured rain to compare against: station data (IMS, or NOAA GHCN-Daily for Bet Dagan,
  Jerusalem, Beer Sheva). Not checked yet. Do not use a reanalysis as "what really fell" without saying so.
- Open-Meteo carries the open 0.25 degree ECMWF IFS, not the full 9 km one. Goes in the method note.
