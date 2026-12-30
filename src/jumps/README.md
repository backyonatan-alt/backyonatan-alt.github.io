# What Happened That Year? (draft, not on the site)

76 names that moved in one year, as a game (rounds of 8 out of 63) or as a plain list (`#names`). Not published: waits for Yonatan's go.

- `page.html` layout and code, `strings.json` shared text, `stories.py` every name with its story, source and question. Counts come from `../nehorai/names.json`, events and sources from `../nehorai/jumps/`.
- `python3 src/jumps/build.py` writes `draft.html` and `draft-en.html`. `node src/jumps/shot.js <dir>` plays the whole game in both languages and saves screens.
- Out of the game on purpose: fallen soldiers, murdered or kidnapped people, Be'eri, the submarine Dakar.
- `src` in `stories.py` is filled only when a source links babies to the event. Everything else shows "Timing only". Never write "because of" for those.
- A round: 2 songs, 3 TV, 2 state, 1 rabbi, unseen names first; the first question ever is Sivan.
- Before going live: `site` build with `head()` from `i18n.py`, share images, home row, `TOPICS`.
- Left out on purpose, ask Yonatan first: Uday (Muslim boys, 21 to 127 in 1991), Jihad (1967, 1988), Ahed (2018), Oron, Tair. Big jumps with no event found: Nisreen 1976, Wissam 1975, Mahran 1982.
