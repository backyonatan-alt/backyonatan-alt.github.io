# "יום שלם בגוש דן" reel, 3D to 2D Glow (asked 30 Dec 2026). Script approved by him 30 Dec 11:07 ("מצוין"). His voice came 30 Dec 11:24. Cut: base.py, g.js, audio.sh. Date still open.
Replaces bengurion-day-*.mp4. No hexagon towers. Proposed Tue 5 Jan 2027, 10:00, Instagram + Facebook + X. He has not answered on the date.

Counts: buses reporting in each 5-minute window, Tue 15 Dec 2026, day runs 04:00 to 04:00 (count_day.py, day.json; trains and shared taxis out).
04:00 5 | 06:15 1,565 | 08:15 2,891 (peak) | quietest midday 11:50 2,173 (75% of the peak) | afternoon peak 16:25 2,801 | 00:00 669 | 01:00 186 | 03:00 9

His brief, 30 Dec 11:05: say you can run a whole day, and focus on chosen areas and times. Only the day replay. Nothing about the map rotating.

Final timing with his voice, 26.9 s: 0-3.7 04:00, 3.7-8.5 waking up, 8.5-12.7 switch to Glow, 12.7-19.7 07:00 to 04:00 (one second of quiet added after "almost 2,900"), 19.7-23.2 pick a time and an area, 23.2 end card.

| Sec | Picture | On screen | Voice (draft) |
|---|---|---|---|
| 0-3 | 3D, 04:00, almost empty | 4 לפנות בוקר. בכל גוש דן: **5 אוטובוסים** | ארבע לפנות בוקר. בכל גוש דן נוסעים חמישה אוטובוסים. |
| 3-6.5 | 3D, 05:30 to 06:45, streets fill | עכשיו אפשר **להריץ יום שלם** | עכשיו אפשר להריץ במפה יום שלם, ולראות את העיר מתעוררת. |
| 6.5-9.5 | the switch to 2D Glow | כל אור הוא אוטובוס או רכבת | ככה זה נראה מלמעלה. כל אור הוא אוטובוס או רכבת. |
| 9.5-14 | Glow 07:00 to 03:00, counter runs, peaks at 2,891, lights go out | שיא הבוקר, 8:15: **2,891** | בשמונה ורבע בבוקר יש כבר כמעט 2,900. ובלילה הכול נכבה. |
| 14-17 | timeline: go to a chosen time | בוחרים **שעה** | אפשר לבחור שעה, |
| 17-20.5 | zoom into one area | ובוחרים **אזור** | ולהתקרב לאזור שלכם. |
| 20.5-23 | end card | ומה קורה ברחוב שלכם ב-8 בבוקר? + address | מה קורה ברחוב שלכם בשמונה בבוקר? |

Clock and counter on screen all the time. Small footnote: נספרו אוטובוסים ששידרו מיקום בכל 5 דקות, 15.12. Data credit: משרד התחבורה, Open Bus (הסדנא), OpenStreetMap. Harel Kleiner credit for the 3D towers.

## Texts (draft)
Instagram and Facebook:
```
4 לפנות בוקר. בכל גוש דן נוסעים 5 אוטובוסים. ארבע שעות אחרי זה כבר כמעט 2,900.

עכשיו אפשר להריץ במפה יום שלם ולראות את זה קורה. כל אור קטן הוא אוטובוס או רכבת אמיתיים.

אפשר לקפוץ לכל שעה ולהתקרב לכל אזור. למשל בצהריים: חשבתם שאז נרגע? גם בשעה הכי שקטה באמצע היום נוסעים 3 מכל 4 אוטובוסים של שיא הבוקר.

ומה קורה ברחוב שלכם ב-8 בבוקר? הלינק בביו.

מגדלים בתלת ממד: Harel Kleiner, architecture-atlas.com
```
Facebook: last line "ומה קורה ברחוב שלכם ב-8 בבוקר? לינק בתגובה הראשונה."
First comment (Facebook) and reply (X), utm_source=facebook or x:
```
הנה המפה ב-8 בבוקר. מתקרבים לרחוב שלכם ורואים מה נוסע:
https://bengurion.yonatanback.com/?day=2026-12-15&at=08:00&look=glow&spot=32.0733,34.7915,1500&side=4&utm_source=facebook&utm_medium=social&utm_campaign=dayreplay
```
X (under 80 words):
```
4 לפנות בוקר. בכל גוש דן נוסעים 5 אוטובוסים. ארבע שעות אחרי זה כבר כמעט 2,900.

עכשיו אפשר להריץ במפה יום שלם ולראות את זה קורה, לקפוץ לכל שעה ולהתקרב לכל אזור.

מה קורה ברחוב שלכם ב-8 בבוקר?
```

## Checked
- 30 Dec 11:48: the 2D button now shows on phones in the replay for first-time visitors too (live, both languages), so texts may say "tap 2D". Street search in the replay is still computers only.
- 2D and Glow are public, timed links work on phone and computer (filming thread, 30 Dec). Street search inside the replay works on a computer only, so never promise it: say zoom in.
- Before the kit: open the timed link with the utm part once on a phone size.

## Version 2, 1 Jan 2027: day2-v2-9x16.mp4 and day2-v2-4x5.mp4 (use these, not day2-voice-*)
He said the fusions and transitions between the parts were too coarse. Now: every clip has an eased time curve, 1 s dissolve from day map to Glow, slower turn and zooms with in-between frames from optical flow, night melts into 5:30, the dark band behind titles no longer blinks, titles and end card ease in. Same voice, words, numbers and length. Sharpest frame-to-frame jump fell from 8.1 to 2.7. Approved by him 1 Jan 14:43 ("מצוין").
