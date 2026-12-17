# Who's out of home, hour by hour (working title)

Hebrew: מי מחוץ לבית, שעה אחר שעה. Idea from Yonatan, 13 Dec 2026 (a Motzei Shabbat drive).
Prototype: https://claude.ai/artifact/7GVWQtrKMpkdMAbLYqSq7n (stylized city, ~1,900 simulated people,
weekday / Friday / Saturday, day and night light). Not in the repo yet.

## Decided
- Israel only, and it is a model. Every number on the map is a model output and says so on the map.
  Real figures appear only in the text, each with its source.

## Real figures so far (sources)
- ATUS 2025 (US, ages 15+): 87% asleep at midnight, 94% at 2 AM. https://www.bls.gov/tus/tables/a3-2025.htm
- ATUS 2025: 81% of employed work on a weekday, 30% on a weekend day. https://www.bls.gov/news.release/atus.htm
- BGU 2019, phone data in 9 Tel Aviv-area cities: office areas ~7x busier on weekdays, industrial ~4x.
  https://tzin.bgu.ac.il/~boaz/PUC%20ZinmanLerner%202019.pdf
- Israel's only time-use survey in MTUS is 1991-92. https://www.timeuse.org/mtus/surveys/ISR
- Prior work: FlowingData, A Day in the Life: Work and Home (2017).

## Candidate real inputs for a real Tel Aviv
- Residents by neighborhood and age, 2024 (Tel Aviv municipality statistical yearbook, Transparency/DocLib13):
  "אוכלוסייה, לפי שכונה וגיל 2024".
- Schools and gans: Tel Aviv GIS open data. Office and industry zones, nightlife: OpenStreetMap.
- School and gan end times, Friday schedule: Ministry of Education rules. Shabbat times: published tables.
- Commuters into Tel Aviv by day: CBS 2022 census place of work (to check).

## Decided 13 Dec
- Real Tel Aviv (Yonatan picked it on the card).

## Real Tel Aviv inputs (all in data/, pulled 13 Dec through the browser on Yonatan's Mac;
## tel-aviv.gov.il and meyda.education.gov.il are blocked from the cloud shell)
- ta_neighborhood_age_2023.csv: yearbook table 2.14 "אוכלוסייה, לפי שכונה וגיל" (2024 yearbook, data XII.2023),
  59 rows, 468,745 residents, shares 0-14/15-24/25-34/35-44/45-64/65-74/75+.
- ta_neighborhoods_gis.txt: GIS layer 511 (71 neighborhoods). Rows "1-3", "10-11", "20-21", "60-61" in the table
  cover several GIS neighborhoods. 7 have no residents row (parks, port, fairgrounds, Atidim, Holon junction jobs zone).
- ta_schools_gans_gis.txt: layers 461/460, school year תשפ"ז: 108 primary + 70 secondary sites, 551 gan classes
  at 212 sites, 331 with a named afternoon (tzaharon) provider. Staff names/phones in the layer were not copied.
- ta_landuse_night_gis.txt: layer 514 job/commerce/mixed land use summed on a 250 m grid (planned use, not jobs),
  layer 575 night policy zones with closing hour (201 zones, 41 until 05:00).
- ta_streets_gis.txt: layer 508 main streets.
- Commuters (real): "תל-אביב-יפו בראי המספרים", July 2026, data 2025 from CBS LFS: 466,200 jobs in the city,
  279,600 held by non-residents, 186,700 by residents; 282,000 employed residents, 95,300 work outside.
  Population 2025: 467,160 (+24,770 foreign).

## Model (hand-set, labeled on the page)
- 1 dot = 250 people. Ages per neighborhood are real; everything about the day is a model: employment by age
  (scaled to the real 282,000), gan/school end times (14:00, 13:30, 14:30; tzaharon odds = the gan's real share),
  Friday/Saturday rhythms, night out to the real night zones, Friday dinner at 65+ homes.
- Still need a source for school and gan clock hours (Ministry/city pages were down or only list weekly hours).

## Files
- prep.py -> data.json. engine.js is the model. page.html + strings.json (Hebrew and English) -> build.py writes draft.html and draft-en.html (local, not in git); build.py site writes /outside/ and /outside/en/ (only after Yonatan's go).
- School and kindergarten hours are Yonatan's (17 Dec 2026): 8 to 16, and from age 9 school ends at 14. Daycare (0-2) 7:30 to 16:15. High school 8 to 14.
- Draft artifact: https://claude.ai/artifact/CeDEJVvxazRRGa7rJ1Urjr

## Open
- Design: dark map stage that brightens with the sun on a light page (proposed, he hasn't answered).
- Hebrew version and strings.json once the shape is approved.
