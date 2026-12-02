# Geddes: do apartments cost more in a block with a garden?

Run 2 Dec 2026. Yonatan's read of it: "this is the real story, either you are on it or it doesn't count". It is a section in the draft ("גינה שווה כסף, אבל רק למי שגר ממש עליה") with one chart, price gap by distance from a garden. `scripts/prices/model.py` writes `prices.json`, which `build.py` adds to the page data as `D.prices`.

## Bottom line

- Apartments in a block that kept its Geddes garden sold for about 4% more per square metre than similar apartments in blocks without one (range 3% to 5% across checks).
- Being close matters most: within 50 m of a garden the gap is about 5%. From 50 m on it fades to nothing.
- A public building on the garden plot does not make up for it: blocks with a school or synagogue instead of a garden are 3.8% below garden blocks, blocks with nothing 4.2% below.
- This is a gap between similar blocks today. It is not proof the garden causes it, and it says nothing about what losing a garden did to prices at the time.

## Data

- Sales: "מאגר עסקאות הנדל"ן", the open copy of the Tax Authority deals on odata.org.il (published by התמנון, CC-BY), three CSV parts read through the site's SQL API. It is a partial copy: about 122,000 Tel Aviv deals for 1998 to 2024. No house numbers, only the street and the parcel (גוש-חלקה).
- Location: each deal is placed by its parcel. Parcel outlines come from the Tel Aviv municipality GIS (IView2 MapServer, layer 524 "חלקות"); the parcel centre gives the block and the straight-line distance to the nearest of the 29 gardens.
- Kept: apartments only (דירה בבית קומות, דירה, דירת גן, דירת גג, פנטהאוז), inside the 64 survey blocks (plus C 4), 20 to 250 m2, sold 2003 to 2024, price per m2 between 0.4 and 2.5 times that year's median. Duplicates across the three parts dropped by deal key.
- Result: 12,179 deals on 2,679 parcels. 27 garden blocks (6,245 deals), 12 blocks with a public building and no garden (2,225), 25 with neither (3,709, C 4 included). G-H 1 (city hall) has no apartment deals.
- The deal file is `data/deals.csv` (12,650 apartment deals in the blocks before cleaning, one row per deal: block, position, distance to the nearest garden, date, price, area, floor, building year, street, parcel). It was built in the browser pane and saved from there. `data/prices_by_block.csv` is the per-block summary: deals, median price per m2 relative to the plan-wide median of the same year (`median_rel`), the same for 2015 on, median distance to the sea, north-south position and distance to the nearest garden.

## Model

Linear regression of log(price per m2), standard errors clustered by block (64 clusters). Controls: year of sale, log area, floor group (ground / 1-2 / 3-4 / 5+ / unknown), roof flag, built 2000 or later, distance to the sea (a straight coast line, x = -1048 + 0.322 (y + 300) in the map's metres), north-south position, on a main street (Dizengoff, Ben Yehuda, Ibn Gabirol, HaYarkon, Arlozorov, King George).

| Model | Variable | Coefficient | SE |
|---|---|---|---|
| No controls but year | garden block | +0.030 | 0.018 |
| Full controls | garden block | +0.040 | 0.012 |
| Full controls | public building, no garden (vs garden block) | -0.038 | 0.013 |
| Full controls | nothing (vs garden block) | -0.042 | 0.016 |
| Full controls | 0-50 m from a garden (vs 150 m+) | +0.053 | 0.016 |
| Full controls | 50-100 m | +0.017 | 0.013 |
| Full controls | 100-150 m | +0.006 | 0.014 |
| 2015-2024 only | garden block | +0.036 | 0.011 |
| 2015-2024 only | 0-50 m | +0.054 | 0.015 |
| Fixed effect per block row (A to L) | garden block | +0.047 | 0.014 |
| Inner streets only (no main streets) | garden block | +0.046 | 0.014 |
| Buildings from before 2000 only | garden block | +0.045 | 0.013 |
| North half / south half | garden block | +0.032 / +0.037 | 0.014 / 0.021 |
| Dropping one block at a time | garden block | +0.036 to +0.045 | |

Other coefficients, for scale: each 100 m from the sea -1.0%, main street -11%, built 2000 or later +20%, roof +20%, north-south position no effect.

Raw medians of `median_rel` by deal: garden blocks 1.017, public building 0.987, nothing 0.977. By distance to a garden: 0-50 m 1.036, 50-100 m 1.002, 100-150 m 0.988, 150-250 m 0.989, 250 m+ 0.989.

For scale: the median apartment sold in the blocks in 2022-2024 was 63 m2 for 4.0 million shekels (65,700 per m2). 4% of that is about 160,000 shekels.

Block J 2 (Shimshon): 203 deals, median 4.7% below the plan-wide median of the same year, 73 deals since 2015 at 0.3% below. It is 1,250 m from the sea, which explains much of it.

## Caveats

- 64 blocks, 27 with a garden. Garden blocks may differ in ways the controls miss (quieter inner streets, bigger plots).
- The sales copy is partial and has no house numbers. The parcel centre stands in for the building.
- Building year in the data is rounded and often a guess. Renovation (TAMA 38) is only caught by "built 2000 or later".
- Sea distance uses a straight coast line.
- The survey says 9 garden plots were rezoned to housing but gives them only as a count and a map image. Which blocks they are is still unknown.

## Is it statistically significant?

Yes, once like is compared with like. `python3 src/geddes/scripts/prices/model.py` prints all of this.

| Test | Result | p |
|---|---|---|
| Garden block, full controls | +4.1% (95% CI +1.6% to +6.7%) | 0.002 |
| Within 50 m of a garden, full controls | +5.5% (+2.1% to +8.9%) | 0.0015 |
| 50-100 m | +1.7% (-0.8% to +4.3%) | 0.18 |
| 100-150 m | +0.6% (-2.2% to +3.4%) | 0.67 |
| Finer bands: 0-25 m / 25-50 m | +6.2% / +5.0% | 0.001 / 0.008 |
| Finer bands: 50-75 m / 75-100 m | +1.3% / +2.2% | 0.33 / 0.15 |
| Public building, no garden (vs garden block) | -3.7% (-6.2% to -1.2%) | 0.005 |
| Nothing (vs garden block) | -4.1% (-7.2% to -0.9%) | 0.012 |
| Garden block, 2015 on | +3.7% (+1.5% to +5.9%) | 0.001 |
| Shuffle test: 27 random blocks named "garden", 2,000 times, full controls | real gap beaten in 0.6% of shuffles | 0.006 |
| Garden block, year of sale only, no other controls | +3.0% (-0.6% to +6.8%) | 0.10 |
| Block medians, garden (27) vs the rest (37), no model | 1.023 vs 0.990 | 0.07 to 0.09 |

So the raw gap alone is suggestive but not significant. It becomes clear when size, floor, building age, sea distance and main street are held equal. p-values use a t distribution with 63 degrees of freedom (64 block clusters).

## Scripts

`scripts/prices/model.py` is the analysis: cleaning, regressions, p-values, shuffle test. It reads `data/deals.csv`. `scripts/prices/locate_deals.js` is the code that was run in the browser pane on the odata.org.il tab (parcels and deals already fetched into `PARC` and `DEALS`) to place each deal in a block and measure the distance to a garden; `scripts/prices/model.js` is the first, in-browser version of the model and gives the same numbers.
