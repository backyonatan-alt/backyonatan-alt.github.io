# Name shapes (idea, Yonatan, 1 Jan 2027)

What kinds of popularity curve do names have, and what does each say about the name? First look only, not a page.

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

## Draft page (Hebrew only for now, Yonatan 1 Jan 2027)

`prep.py` writes `data.json`, `build.py` writes `draft.html` from `page.html` and `strings.json`. Review in `REVIEW.md`. Not on the site. Before it can be: his go, English text, `head()`, share images, home row. Figures typed in `strings.json` (37%, 18%, 20%, 41%, 63%, 16%, 4%, 11 and 44 years) must be rechecked if the data changes.

## Opening chart (1 Jan 2027)

Yonatan asked for a big chart of the name types at the top, instead of the counts under each panel. Round one (stacked share of births by type, a circle per name, six lines with a shape picker) he called all bad: do not bring them back. Round two in the draft: `?o=a` solid hills, one name per type; `?o=b` the name printed once per decade, sized by popularity; `?o=c` 24 names growing and shrinking as the years play (`&y=1977` freezes a year). Delete what he does not pick, with the option buttons (`#ot`). He also rejected every wording of "the name gives away the age" (מסגיר את הגיל).
