# python3 names_en.py -> names_en.json: Hebrew -> English for every Hebrew string in map_data.json
# (street labels, garden names, public buildings, footpaths, block timeline notes).
# Street names follow the English on Tel Aviv street signs where known, otherwise a plain transliteration.
# build.py swaps these into the data for the English page. It fails if a Hebrew string has no English.
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
EN = {
# gardens (also block garden names)
'אמסטרדם':'Amsterdam','ברנדר':'Brenner','גורן גולדשטיין':'Goren Goldstein','גימפל':'Gimpel','גימפל (הנביאים)':'Gimpel (HaNevi\'im)','גן האם (לטריס)':'Gan HaEm (Latris)',
'דבורה אופמן':'Dvora Ofman','דבורה ברון':'Dvora Baron','הלן':'Helen','השופטים':'HaShoftim','וינר':'Weiner','טאו':'Tau','טורונטו':'Toronto','כיכר היל':'Hill Square',
'כיכר מסריק':'Masaryk Square','מלץ':'Meltz','מרקוביץ':'Markovitz','נצר':'Netzer','סמטת עמוס':'Amos Lane','עמנואל הרומי':'Immanuel HaRomi','ערן':'Eran','פורסט היל':'Forest Hill',
"פינצ'וק":'Pinchuk','פקיעין':"Peki'in",'פרוג / הוד':'Frug / Hod','צמח (חיסין)':'Tzemah (Chissin)','קרוון':'Karavan','קרמסקי':'Kremski','רות':'Rut',
# public buildings
'בי"ס מצדה':'Masada school','בית אבות':'Old age home','בית חנה/בי"ס גרץ ובית המהנדס':'Beit Hana / Graetz school and Engineers House','בית כנסת':'Synagogue',
'בית כנסת וגן ילדים':'Synagogue and kindergarten','בית כנסת עטרת צבי':'Ateret Tzvi synagogue','בית ספר':'School','בניין העירייה וכיכר רבין':'City Hall and Rabin Square',
'בתי כנסת':'Synagogues','גני ילדים':'Kindergartens','מחנות עולים':'Mahanot HaOlim','מנהל ההנדסה':'City engineering department','מרכז גורן גולדשטיין':'Goren Goldstein centre',
'מרכז לחינוך מדעי':'Science education centre','מרכז קהילתי דב הוז':'Dov Hoz community centre','מרכז קהילתי המגיד':'HaMaggid community centre','מרכז קשישים':'Senior centre',
'מתחם המעביר':'HaMa\'avir compound','קופ"ח זמנהוף ויד שרה':'Zamenhof clinic and Yad Sarah',"תיכון עירוני ה'":'Ironi Heh high school',
# other green spaces
'גן יעקב':'Gan Yaakov','מגרש משחקים':'Playground',
# decades
'שנות ה-30':'1930s','שנות ה-50':'1950s','שנות ה-70':'1970s','שנות ה-90':'1990s',
# footpaths
'אשתורי הפרחי; ארבע ארצות':'Eshtori HaParhi; Arba Aratzot','באר טוביה':"Be'er Tuvia",'ביירון-קורולנקו':'Byron-Korolenko','בן יהודה והחובבים':'Ben Yehuda and HaHovevim',
"ג\"ס; מלץ פסאז'; אמסטרדם":"Gas; Meltz Passage; Amsterdam",'גוטליב':'Gottlieb','גן האם':'Gan HaEm','התרסי ואגריפס':'HaTarsi and Agripas','וייס אייזק הירש; מבוא יוסט':'Weiss Isaac Hirsch; Mevo Yost',
'זמנהוף':'Zamenhof','לב אברהם':'Lev Avraham','מיכה':'Micha','מעבר בית קק"ל':'Beit KKL passage','מעבר וינר':'Weiner passage','מעברי גן ערן':'Gan Eran passages',
'סמטת 1112':'Lane 1112','סמטת 668':'Lane 668','עמוס ונורדאו':'Amos and Nordau','פקיעין/בזל':"Peki'in/Basel",'פרוג':'Frug','צפניה':'Tzfanya',
# block timeline notes
'בתוכנית מסומנות כאן גינה אחת ושדרה עם לב ירוק: שדרות ז\'ן ז\'ורס.':'The plan marks one garden here and a boulevard with a green heart: Jean Jaures Boulevard.',
'גינת רות נפתחת.':'Rut Garden opens.',
'הגינה משוקמת ונקראת על שם דבורה אופמן. היא במקום ובגודל שסומנו בתוכנית.':'The garden is restored and named after Dvora Ofman. It is in the place and the size marked in the plan.',
'העירייה קונה את המגרש של הגינה.':'The city buys the garden plot.',
'התוכנית מאושרת רשמית (תב"ע 58). שני המגרשים מסומנים "מגרש ציבורי" ולא גינה.':'The plan is formally approved (zoning plan 58). Both plots are marked "public plot", not garden.',
'כיכר דיזנגוף נבנית כ-80 מטר דרומה מהמקום שסומן בתוכנית. הבלוקים סביבה משתנים והבלוק הזה נולד. בתוכנית של גדס הוא לא הופיע.':'Dizengoff Square is built about 80 metres south of where the plan marked it. The blocks around it change and this block is born. It was not in Geddes\'s plan.',
'מעל המקלט שנבנה במגרש ניטע גן קטן.':'A small garden is planted over the shelter built on the plot.',
"ניטעים 32 עצים משני צידי ז'ן ז'ורס. הלב הירוק לא קם: היום זה רחוב עם עצים וחניה משני הצדדים.":'32 trees are planted on both sides of Jean Jaures. The green heart never happened: today it is a street with trees and parking on both sides.',
'על המגרש הציבורי השני נבנית מרפאת זמנהוף של קופת חולים.':'The Zamenhof health fund clinic is built on the second public plot.',
'על המגרש נחנך מגרש כדורסל: מגרש עמירם.':'A basketball court opens on the plot: the Amiram court.',
'קופת חולים מוכרת את מתחם המרפאה. הבניין הופך בהמשך לדירות.':'The health fund sells the clinic compound. The building later becomes apartments.',
"תוכנית שכונת שכנים ב' מסמנת כאן מגרש למבנה ציבור. עליו קם בית כנסת ישורון.":'The Shkhunat Shekhenim B plan marks a plot for a public building here. The Yeshurun synagogue is built on it.',
# streets and map labels
'אבן גבירול':'Ibn Gabirol','אדוארד ברנשטיין':'Eduard Bernstein','אדם הכהן':'Adam HaCohen','אהרון דוד גורדון':'Aharon David Gordon',"אהרונוביץ'":'Aharonovitch','אוסישקין':'Ussishkin',
'אידלסון':'Idelson','אייבשיץ':'Eibeschitz','איתמר בן אב"י':'Itamar Ben Avi','אלחריזי':'Alharizi','אליהו ספיר':'Eliyahu Sapir','אליעזר פרי':'Eliezer Peri','אליעזר קפלן':'Eliezer Kaplan',
'אלכסנדר ינאי':'Alexander Yanai','אלנבי':'Allenby','אלקלעי':'Alkalai','אמיל זולא':'Emile Zola','אנטוקולסקי':'Antokolsky','אנטיגונוס':'Antigonus','אסתר המלכה':'Esther HaMalka',
'אפשטיין':'Epstein','ארבע ארצות':'Arba Aratzot','ארלוזורוב':'Arlozorov','ארנון':'Arnon','אשתורי הפרחי':'Eshtori HaParhi','בוגרשוב':'Bograshov','בוקי בן יגלי':'Buki Ben Yogli',
'בזל':'Basel','ביילינסון':'Beilinson','ביירון':'Byron','ביל"ו':'Bilu','בן יהודה':'Ben Yehuda','בן סרוק':'Ben Saruk','בן עמי':'Ben Ami','בן שפרוט':'Ben Shaprut','בצלאל':'Bezalel',
'בר גיורא':'Bar Giora','בר כוכבא':'Bar Kochva','ברנשטיין כהן':'Bernstein Cohen','גבעת המורה':'Givat HaMore','גדעון':'Gideon','גוש חלב':'Gush Halav','גזר':'Gezer',
'גליצנשטיין':'Glitzenstein','גליקסון':'Glickson','גנסין':'Gnessin','גרץ':'Graetz','דב הוז':'Dov Hoz','דובנוב':'Dubnov','דוד בלוך':'David Bloch','דוד ילין':'David Yellin',
'דוליצקי':'Dolitzky','דיזנגוף':'Dizengoff','דניאל פריש':'Daniel Frisch','דרויאנוב':'Druyanov','הבשן':'HaBashan','הגלעד':'HaGilad','הדסה':'Hadassa','הוברמן':'Huberman',
'הושע':'Hoshea','הירקון':'HaYarkon','הירשנברג':'Hirschenberg','הלפרין':'Halperin','המליץ':'HaMelitz',"המלך ג'ורג'":'King George','המלך ג׳ורג׳':'King George','הפטמן':'Hauptmann',
'הפרדס':'HaPardes','הקליר':'HaKalir','הר נבו':'Har Nevo','הרב לוי יצחק':'HaRav Levi Yitzhak','הרברט סמואל':'Herbert Samuel','הרמן כהן':'Hermann Cohen','השל"ה':'HaShla',
'התערוכה':"HaTa'arucha",'וורמייזה':'Vermayza','ויזל':'Weisel','וילנה':'Vilna','ויתקין':'Vitkin','ורבורג':'Warburg',"ז'אן ז'ורס":'Jean Jaures',"ז'בוטינסקי":'Jabotinsky',
'זהרירה חריפאי':'Zaharira Harifai','זכריה':'Zecharia','זלטופולסקי':'Zlatopolsky','זנגביל':'Zangvil','חבקוק הנביא':'Havakuk HaNavi','חברון':'Hevron','חובבי ציון':'Hovevei Tzion',
'חוני המעגל':'Honi HaMe\'agel','חיסין':'Chissin','חת"ם סופר':'Hatam Sofer','טבריה':'Tveria','טהון':'Tahon','טרומפלדור':'Trumpeldor','טשרניחובסקי':'Tchernichovsky',
'י. ל. גורדון':'Y. L. Gordon','יהואש':'Yehoash','יהודה המכבי':'Yehuda HaMaccabi','יהושע בן נון':'Yehoshua Bin Nun','יהל״ל':'Yahalal','יוחנן הורקנוס':'Yohanan Hyrcanus',
'יונה הנביא':'Yona HaNavi','יונתן הופסי':'Yonatan Hafsi','יוסף אליהו':'Yosef Eliyahu','יחזקאל':'Yehezkel','יעל':'Yael','יריחו':'Yeriho','ירמיהו':'Yirmiyahu','ישעיהו':'Yeshayahu',
"ישראל'ס":"Israels",'כ"ג יורדי הסירה':'Kaf Gimel Yordei HaSira','כיכר דיזנגוף (צינה)':'Dizengoff Square (Tzina)','כיכר פלומר':'Plumer Square',"לאונרדו דה וינצ'י":'Leonardo da Vinci',
'לוריא':'Luria','ליברמן':'Lieberman','ליליאן':'Lilian','ליפקין-שחק':'Lipkin-Shahak','לכיש':'Lachish','לסל':'Lassalle','מאנגר':'Manger','מאנה':'Mane','מאפו':'Mapu','מגידו':'Megiddo',
'מהר"ל':'Maharal','מודיליאני':'Modigliani','מוסינזון':'Mossinsohn','מיכ"ל':'Michal','מלאכי':'Malachi','מלכי ישראל':'Malchei Israel','מנדלי מוכר ספרים':'Mendele Mocher Sforim',
'מנדלסון':'Mendelssohn','מנדלשטם':'Mandelstam','מצדה':'Masada','מצפה':'Mitzpe','מרים החשמונאית':'Miriam HaHashmonait','משה הס':'Moshe Hess','משעול יעקב':'Mishol Yaakov',
'נחום הנביא':'Nahum HaNavi','נחום סוקולוב':'Nahum Sokolov','נחשון':'Nahshon','נמל תל אביב':'Tel Aviv Port','נס ציונה':'Ness Tziona','נצח ישראל':'Netzah Israel','נתן החכם':'Natan HeHacham',
'סוטין':'Soutine','סירקין':'Syrkin','סמולנסקין':'Smolenskin','עובדיה מברטנורה':'Ovadia MiBartenura','עזריה':'Azarya','עין גדי':'Ein Gedi','עין חרוד':'Ein Harod','עמדן':'Emden',
'עמוס':'Amos','פילון':'Philon','פינסקר':'Pinsker','פנקס':'Pinkas','פראג':'Prague','פרופ שור':'Prof. Shor','פרישמן':'Frishman','פרנקפורט':'Frankfurt','צבי ברוק':'Tzvi Bruck',
'צבי הרמן שפירא':'Tzvi Hermann Shapira','צידון':'Tzidon','צייטלין':'Zeitlin','צפת':'Tzfat','קלונימוס':'Kalonymus','קצנלסון יצחק':'Yitzhak Katznelson','רבי משה בן עזרא':'Rabbi Moshe Ben Ezra',
'רבנו תם':'Rabenu Tam','רוזנבאום':'Rosenbaum','רופין':'Ruppin','רחל':'Rahel','רייך':'Reich','ריינס':'Reines','רמברנדט':'Rembrandt','רנ"ק':'Ranak','ש"ץ':'Schatz','שאול המלך':'Shaul HaMelech',
'שד׳ בן ציון':'Ben Tzion Blvd','שד׳ דוד בן גוריון':'David Ben Gurion Blvd','שד׳ דוד המלך':'David HaMelech Blvd',"שד׳ היוצ''ר":'HaYotzer Blvd','שד׳ הנביאים':"HaNevi'im Blvd",'שד׳ ח"ן':'Hen Blvd',
'שד׳ מוצקין':'Motzkin Blvd','שד׳ מסריק':'Masaryk Blvd','שד׳ נורדאו':'Nordau Blvd','שד׳ עמנואל הרומי':'Immanuel HaRomi Blvd','שד׳ תרס"ט':'Tarsat Blvd','שולמית':'Shulamit','שטנד':'Stand',
'שטרוק':'Struck','שי"ר':'Shir','שילה':'Shilo','של"ג':'Shlag','שלום עליכם':'Shalom Aleichem','שלמה המלך':'Shlomo HaMelech','שמואל הנגיד':'Shmuel HaNagid','שמעון התרסי':'Shimon HaTarsi',
'שמריהו לוין':'Shmaryahu Levin','שמשון':'Shimshon','שניאור':'Shneor','שער ציון':'Sha\'ar Tzion','שפינוזה':'Spinoza','תל חי':'Tel Hai',
'כיכר הבימה':'Habima Square','שדרות בן ציון':'Ben Tzion Blvd','שדרות דוד בן גוריון':'David Ben Gurion Blvd','שדרות דוד המלך':'David HaMelech Blvd','שדרות הנביאים':"HaNevi'im Blvd",
'שדרות ח"ן':'Hen Blvd','שדרות מסריק':'Masaryk Blvd','שדרות נורדאו':'Nordau Blvd','שדרות תרס"ט':'Tarsat Blvd','גורדון':'Gordon','שד׳ בן גוריון':'Ben Gurion Blvd',
}
data = json.load(open(D + '/map_data.json', encoding='utf-8'))
need = set()
def walk(x):
    if isinstance(x, str):
        if re.search(r'[֐-׿]', x): need.add(x)
    elif isinstance(x, list): [walk(v) for v in x]
    elif isinstance(x, dict): [walk(v) for v in x.values()]
walk(data)
missing = sorted(need - set(EN))
json.dump({k: EN[k] for k in sorted(need & set(EN))}, open(D + '/names_en.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(need), 'strings,', len(missing), 'missing:', missing)
