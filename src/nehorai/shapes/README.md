# Name shapes (idea, Yonatan, 1 Jan 2027)

What kinds of popularity curve do names have, and what does each say about the name? Page: `/nametypes/`.

- `feat.py` curve per name: share of Jewish births of that sex, 5-year average, divided by the name's own peak. 659 names with 2,000+ people, from `../names.json`.
- `name_types.py` the rules for six types, the lists, and how many names move when a threshold moves (1% to 6%).
- `figure.py <node_modules with @fontsource/frank-ruhl-libre and assistant> <out.html>` the picture.

| Type | Names | People | Typical span holding the middle half of births |
|---|---|---|---|
| always (never under 25% of peak) | 51 | 24% | 44 years |
| back (fell to half or less, returned) | 36 | 7% | 37 |
| old (peak by 1960, no return) | 105 | 9% | 23 |
| flash (15 years or less above half of peak) | 95 | 10% | 11 |
| hill (one wider wave) | 281 | 42% | 18 |
| now (2024 at 80%+ of peak) | 91 | 9% | 14 |

Limits: clustering (k-means on the curves, silhouette about 0.3 for 2 to 10 groups) finds no natural number of groups. The shapes are a continuum and the types are our cut. Data starts in 1949, so a rise before that is not seen. Immigrants are in, by birth year and current name: Boris and Irina in `old` are mostly people born abroad. `now` names are unfinished.

## Research (1 Jan 2027)

Write-up with sources: https://claude.ai/artifact/U1QRsZVAwC65tEY4QVZF1q. `tests.py` holds the checks behind it.
- Fast rise goes with fast fall (284 names, rank correlation 0.45), as Berger and Le Mens 2009 found in France and the US.
- "Always" names were 37% of Jewish births in 1950, 18% in 1975 and 20% in 2024.
- Landman (Hagira 8, 2018): in the 1960s parents stopped handing names down and started choosing them.

## Page

`prep.py` writes `data.json`, `build.py` the drafts, `build.py site` `/nametypes/` and `/nametypes/en/`. Review in `REVIEW.md`. Figures typed in `strings.json` (37%, 18%, 20%, 41%, 63%, 16%, 4%, 8%, 11 and 44 years) must be rechecked in both languages if the data changes.

## Opening chart (1 Jan 2027)

A small bar list at the top: what share of the 659 names (not of people) is of each type, 43 / 16 / 14 / 14 / 8 / 5 percent. Yonatan found every large version too big (stacked areas, circles, hills, 100 names, rectangles): keep it small. He also rejected every wording of "the name gives away the age" (מסגיר את הגיל). All bars black, his pick: no red on "תמיד כאן".

## Search
Same search as the Nehorai page, on the same files (`src/nehorai/names.py`, published at `/nehorai/names/`): suggestions from two letters, biggest first, all 8,813 names, a button per group. The site page loads one file per first letter; the drafts carry all the files inside. Names under 1,000 people and the Muslim, Christian and Druze groups get a yearly chart and no shape. The English page also suggests the English spellings in `names_en.py`. Each typed search sends the GA event `name_search` with `from_story: nametypes` and `name_type`.
