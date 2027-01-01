# X facts from the Gush Dan bus day (Tue 15 Dec 2026)
Data: data/day/*.json, bus_types.json, streets.json, sea.png, camera.json from the Ben Gurion map project. Paths and the scratch folder names (pair/, night/, pic/, moon/) are the ones used when made.
- Two buses video: load.py, route.py, base.py, mk.py, then rend.sh (v.html draws, fr.js films 1080x1350 and 1080x1920). picture.py is the still.
- Real case: line 25 (Dan, line id 2369). Five buses pass Tel Aviv University 15:09 to 15:42, about 8 minutes apart. At one point in Bat Yam: 16:38, 16:40, 16:40, then 17:11, 17:11. Positions are the buses' own reports, about one a minute, straight interpolation along the route. The other line 25 buses are drawn in grey.
- "About 1 in 5": 20 line directions with a median gap of 6 minutes or less, 06:00 to 22:00, one busy point each, 19% of buses pass within 2 minutes of the one before. The timetable was not checked, and why they bunch is not claimed.
- night.py: buses that reported in 03:00-03:05 (9) and 08:15-08:20 (2,891). moon.py: 623,325 km. bus_age.py: model years.
