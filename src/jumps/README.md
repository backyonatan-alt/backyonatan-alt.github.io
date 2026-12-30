# What Happened That Year? (draft, not on the site)

Guessing game: eight names that jumped in one year. Not published: waits for Yonatan's go.

- `page.html` layout and code, `strings.json` shared text, `game.json` the questions, `grids.json` the charts under the game. Counts come from `../nehorai/names.json`, events and sources from `../nehorai/jumps/`.
- `python3 src/jumps/build.py` writes `draft.html` and `draft-en.html`. `node src/jumps/shot.js <dir>` plays the whole game in both languages and saves screens.
- Out of the game on purpose: fallen soldiers, murdered or kidnapped people, Be'eri, the submarine Dakar.
- Only Sivan, Eliran and Noam have a source that links the name to the event. The others say "timing only" on the page.
- Before going live: `site` build with `head()` from `i18n.py`, share images, home row, `TOPICS`.
