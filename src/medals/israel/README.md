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
