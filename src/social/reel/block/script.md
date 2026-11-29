# Block reel: script and subtitles

`block-reel-9x16.mp4` (1080x1920, Instagram and stories) and `block-reel-4x5.mp4` (1080x1350, LinkedIn, Facebook, X). 26.5 seconds, silent, Hebrew subtitles burnt in.
The map and the cars are the page's own simulation, filmed at three simulated seconds per video second. The label on the map says which state is showing.

| Time | State on the map | Subtitle (on screen) | Narration, if a voice is added |
|---|---|---|---|
| 0.0-3.2 | before the works | הפכו כיוון של חצי רחוב. זה עזר? (title) | הפכו כיוון של חצי רחוב. זה עזר? |
| 3.2-7.6 | before the works | קינג ג'ורג' בתל אביב היה דו-סטרי | קינג ג'ורג' בתל אביב היה רחוב דו-סטרי. |
| 7.6-12.6 | if Shimshon had not been flipped | אחרי העבודות: רק דרומה. שלושה קטעי רחוב היו נשארים כמעט מנותקים | אחרי העבודות נוסעים בו רק דרומה. שלושה קטעי רחוב קטנים היו נשארים כמעט מנותקים. |
| 12.6-17.4 | today | אז הפכו כיוון של חצי רחוב: שמשון הגיבור | אז הפכו כיוון של חצי רחוב אחד, שמשון הגיבור. |
| 17.4-22.4 | today | נשאר רק קטע אחד כזה. והסיבוב לחניה קצר ב-24% | נשאר רק קטע אחד כזה, והסיבוב לחניה התקצר בעשרים וארבעה אחוזים. |
| 22.6-26.5 | end card | הפכו כיוון של חצי רחוב. זה עזר? סימולציה של בלוק תל אביבי אחד. yonatanback.com/block | הקישור בתגובה. |

Numbers: three stretches with one way in without the flip, one today; the loop back to Shimshon's north half is about 650 m today against about 850 m before the works, 24% shorter. `reel.js` prints these from `src/block/core.js` on every run. If they change, change the captions in `reel.js` and this table together.

`block-card-4x5.png` is a 1080x1350 still for LinkedIn: title, today's map and the three bottom-line numbers. `cover.jpg` is a frame from the reel for the video cover.
