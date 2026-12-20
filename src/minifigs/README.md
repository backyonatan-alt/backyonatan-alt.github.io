# The minifigure bin

Hebrew page at `/minifigs/`, English at `/minifigs/en/`. Started 6 Dec 2026, built 8 Dec 2026.

## Sources
- 146 photos of one bin of LEGO minifigures, one per figure, shot from above on 6 Dec 2026 between 18:16 and 18:25 (IMG_6676 to IMG_6822, one duplicate left out). 21 close-ups (IMG_6823 to 6843) and 8 photos of finished swaps (WhatsApp, 6 Dec 22:35). Originals are on Yonatan's Mac, not in the repo. `make_images.py` holds the conversion and crop steps.
- `data/inventory.csv`: one row per photo, copied from the "Minifigure Inventory" sheet (claude.ai artifact NL2s69YyQHf2JoR86jUQDy). `cond0`/`bald0` as photographed (the sheet at revision 3, 6 Dec), `cond1`/`bald1` after the swaps (revision 27, 8 Dec). R ready as is, M mixed parts, L loose parts, S special, D duplicate. Identification came from an AI reading the photos; only 11 are high confidence.
- `data/prices.csv`: price bands from the sheet's Prices tab (6 Dec lookups). Dooku and Jack Sparrow re-checked on BrickRanker on 8 Dec.
- Source notes PDF "The Minifigure Bin: source notes for a data story" (8 Dec) has the timeline, the mistakes table and the angles.

## Counts
The page computes every number from `data.json`. The sheet-based counts (54 of 127 ready, 100 of 127 bald) differ by one or two from the source notes PDF (56 of 128, 102), which was counted at another moment. Era is not on the page on purpose: eras were guessed from print style and 44 photos have none.

## Build
`python3 src/minifigs/prep.py && python3 src/minifigs/build.py` (drafts) or `build.py site`. Share images: start `python3 -m http.server 8765` at the repo root, then `NODE_PATH=$(npm root -g) node src/minifigs/og.js`.
