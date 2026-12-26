# Israel: do World Championship medals predict Olympic medals?

Started 20 Dec 2026 from Yonatan's `medals_table_v12.pdf` (75 Israeli Worlds medals in Olympic events, 1983-2026;
no taekwondo, no open weight, no single apparatus in rhythmic, no short course). The PDF text layer is broken,
so `worlds_isr.csv` was typed from the rendered pages. `olympics_isr.csv` is Israel's Olympic medals in the same
sports (Semberg, taekwondo 2021, left out like the table).

- Unit is a slot: one Games x one event where Israel had a Worlds medal in the cycle before. Avoids the one-per-nation problem.
- Cycle = Worlds after the previous Games up to the Games. Olympic-year Worlds count as before the Games, except the 2024 track Worlds (Oct), which go to 2028.
- Checked: Ze'evi's only Worlds medal (2001 silver) was open weight, Sasson has none. So both are real "no Worlds medal" cases under the table's rules.
- `python3 analyze.py` prints everything; `report.txt` is the last run.
- Draft charts (Hebrew): `charts.html` + `chart_data.json` (from `python3 chart_data.py`). Render: `node render.js <fontsource dir with heebo and ibm-plex-sans-hebrew packages> <outdir>`; PNGs in `charts/` (640 and 390 wide).
- LA 2028 options page: `la2028.html` (template, `/*ODDS*/` slot) + `odds.json` from `python3 odds.py`; `build/la2028.html` is the filled preview, published as a private artifact (https://claude.ai/artifact/JjFw8UjhxVrYx5M9e6YnYq). Options: A simulator (1000 Games), B what-if 2027 Worlds, C road-to-LA lanes. Gold odds = medal odds x 0.21 (4 of 19 past medals were gold).
- 20 Dec, Yonatan picked option B's look for an Olympic forecast (no 2027 buttons). World base rates: `world/judo_raw.txt` (judo Worlds 2009-2024 and Games 2012-2024, from Wikipedia pages), `world/other_raw.txt` (men's floor, men's keirin), windsurf from `../data/`. `python3 world/world.py` -> `world/world.json` (full cycle and "early" = same point of the cycle as now). `python3 la_cards.py` -> `la_cards.json`; `forecast.html` is the page (`/*DATA*/` slot), `build/forecast.html` the filled preview (same private artifact).
- Groups: same sport if 15+ athletes, else all four pooled (floor, keirin). From nowhere: Israeli Olympic medals not foreseen after two Worlds of the cycle, 8 in 9 Games 1992-2024, 1 gold.

## Article draft (src/la2028)
The forecast now lives as a two-language article in `src/la2028/`: `prep.py` makes `data.json` from `la_cards.json`, `world/world.json` and `olympics_isr.csv`; `build.py` writes local drafts, `build.py site` writes `/la2028/` and `/la2028/en/` (needs Yonatan's go). Title and address are not picked yet.
