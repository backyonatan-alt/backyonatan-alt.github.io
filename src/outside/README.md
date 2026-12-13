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

## Open
- City: real Tel Aviv vs stylized.
- Design: proposal is a dark map stage that brightens with the sun (like streams and forecast),
  article on white. That keeps the site's light-mode rule.
