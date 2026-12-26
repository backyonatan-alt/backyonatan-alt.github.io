# LA 2028 hub prototype (judo)

Draft only, not on the site. `python3 hub_data.py` (about a minute) reads the judo engine in `../judo` and writes `hub.json`:
Israel's expected judo medals now and at the start of every month since Paris (3,000 runs a month; today's figure is the 40,000-run one from `odds.json`),
and for every Israeli in a world top 40: rating after every fight, the world no. 8 line, placings, latest fights, the 12 top rivals with head to head.
`python3 build.py` writes `draft.html` (Hebrew) and `draft-en.html`. One page, `#<IJF person id>` opens a judoka.
Not decided yet (Yonatan): where it lives, its name, and whether it may update itself daily.
