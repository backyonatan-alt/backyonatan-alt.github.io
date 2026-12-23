# The rise and fall of the name נהוראי (idea, started 23 Dec 2026)

## Source

CBS media release 391/2025, published 8 Dec 2025.
- `data/cbs_391_2025_t1.xlsx`: table 1, every first name given to 5+ people, by sex, population group and year of birth 1949-2024.
  https://www.cbs.gov.il/he/mediarelease/DocLib/2025/391/11_25_391t1.xlsx
- `data/cbs_391_2025_t4_boys_towns.xlsx`: chart 3, the most common Jewish boys' name in selected towns, 2024 births only.
- `prep.py` writes `data/series_<name>.csv` for any name.

Caveat to put on the page: the table counts the **current** names of people born in each year, not the name given at birth. Someone born in 1960 who changed their name to נהוראי counts under 1960. '..' means fewer than 5.

The R package babynamesIL (aviezerl, CRAN) is built from the same CBS file and gave identical numbers.

## Checked 23 Dec 2026

The name-site figures hold up exactly against CBS:
- Jewish boys, all years: 12,236. Jewish girls: 17 (all years suppressed or under 5 each). No other group.
- Peak 2010: 765 (rank 17 that year among Jewish boys). 2024: 309 (rank 56).
- First years with 5+: 1980 (10), 1983 (14). Single digits or suppressed before that.
- Rise: 20 in 1990, 176 in 2000, 765 in 2010.
- Spelling variants are tiny: נהורה (girls) 297 in total, נהור 5, נהורי 5.

## What it means so far

- The fall is not special. Many boys' names that peaked 2000-2016 fell further: יואב 652 to 107 (-84%), אופק 544 to 99, עמית 752 to 287. נהוראי is down 60%, about the same as נועם, איתי, עידו.
- The rise is the unusual part: from about 10 a year in 1980 to 765 in 2010.
- Names that rose most since 2010 (300+ in 2024): אימרי 25 to 742, ארי 66 to 1,264, לביא 193 to 1,518, רפאל 300 to 1,352.
- No breakdown of נהוראי by town in the CBS release: chart 3 lists only each town's top boys' name in 2024. A town angle would need a data request to CBS.

## Angle (Yonatan, 23 Dec): the rise, then the fashion cycle

Cycle facts (Jewish boys, share of all boys born that year; names that reached 0.5%+ and peaked 1985-2012, 50 names):
- Median 16 years from 10% of peak to the peak, then 10 years to fall to half. נהוראי: 14 up, 9 to half. A textbook case.
- Of the top 20 boys' names of 2010, 13 are still top 20 in 2024. The ones that stay are classics (דוד 1st, אריאל, אורי, יוסף, משה). The ones that fell are the fashion names: עידו 40th, נהוראי 56th, עמית 60th.

Draft outline (not approved yet):
1. Hook: in 2010 one in 80 Jewish boys born in Israel was named נהוראי. In 1980 it was about 10 a year.
2. Chart: נהוראי 1980-2024, one line, peak marked.
3. Chart: the cycle. About 50 fashion names lined up on their peak year, each as a share of its own peak; נהוראי highlighted. Finding in the title: up for about 16 years, half gone 10 years later.
4. Chart: the top 20 of 2010, where each stands in 2024. Classics stay, fashion names drop.
5. Chart: rising now (אימרי, ארי, לביא, רפאל), placed on the same cycle. Where they might be in ten years is not a forecast, only the past pattern.
6. Method: CBS table, current names by birth year, Jewish boys, '..' under 5.
