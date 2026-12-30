# What Happened That Year? (draft, not on the site)

48 names that moved in one year, as a game (rounds of 8 out of 30) or as a plain list (`#names`). Not published: waits for Yonatan's go.

- `page.html` layout and code, `strings.json` shared text, `stories.py` every name with its story, source and question. Counts come from `../nehorai/names.json`, events and sources from `../nehorai/jumps/`.
- `python3 src/jumps/build.py` writes `draft.html` and `draft-en.html`. `node src/jumps/shot.js <dir>` plays the whole game in both languages and saves screens.
- Out of the game on purpose: fallen soldiers, murdered or kidnapped people, Be'eri, the submarine Dakar.
- `src` in `stories.py` is filled only when a source links babies to the event. Everything else shows "Timing only". Never write "because of" for those.
- A round: 3 songs, 2 TV, 2 state, 1 rabbi, unseen names first; the first question ever is Sivan.
- Before going live: `site` build with `head()` from `i18n.py`, share images, home row, `TOPICS`.
