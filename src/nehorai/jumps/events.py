"""Names that jumped or fell, with the event proposed for each. Counts come from ../names.json. Writes jumps.csv.
python3 src/nehorai/jumps/events.py
evidence: named = a source says babies were named for it; timing = the date fits, no source says so; open = no explanation found."""
import csv, json, os
H=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(os.path.join(H,'..','names.json')))
W='https://he.wikipedia.org/wiki/'; Y1='https://www.ynet.co.il/news/article/hyqyqqzjj'; Y2='https://www.ynet.co.il/news/article/ryvnnlhmgl'
# name, group (0 Jewish girls, 1 Jewish boys, 2 Muslim girls), jump year, event, event date, evidence, source
E=[
('עובדיה',1,2014,'Rabbi Ovadia Yosef died','2013-10-07','named',W+'עובדיה_יוסף'),
('סיון',0,1981,'Yigal Bashan song "Sivan"','1981','named',Y2),
('אלירן',1,1984,'Shimi Tavori song for his son Eliran','1984-04','named',Y2),
('אלינור',0,1981,'Zohar Argov song "Elinor"','1980','named',Y2),
('אגם',0,2004,'Agam Rudberg in the soap "Love Around the Corner"','2003-07-13','named',Y1),
('נועם',1,2008,'Noam Tor on the first Israeli Survivor','2007-12','named',Y1),
('אדם',1,1987,'The singer Adam, first album "Sod"','1987','named',Y1),
('סיגל',0,1969,'Aris San song "Sigal" (ynet gives 1968 in one piece, 1969 in the other)','1968/1969','named',Y2),
('מאיה',0,1973,'Shalom Hanoch song "Maya"','1970','named',Y2),
('יוני',1,1977,'Yoni Netanyahu killed at Entebbe','1976-07-04','named',Y2),
('אורון',1,1980,'Oron Yarden, 8, kidnapped and murdered (not for a game)','1980-06-08','named',Y2),
('אלירז',1,2010,'Maj. Eliraz Peretz killed in Gaza','2010-03-26','named',Y2),
('בניה',1,2015,'Maj. Benaya Sarel killed in Gaza','2014 (Protective Edge)','named','https://www.srugim.co.il/120555-שנה-אחרי-כ-100-תינוקות-נקראו-על-שמו-של-בני'),
('ענר',1,2024,'Aner Shapira, 7 October','2023-10-07','named',W+'ענר_שפירא'),
('דקר',1,1968,'Submarine Dakar lost','1968-01-25','timing',W+'אח"י_דקר'),
('טיראן',1,1967,'Straits of Tiran, Six-Day War','1967-05','timing','https://en.wikipedia.org/wiki/Six-Day_War'),
('טירנה',0,1967,'Straits of Tiran, Six-Day War','1967-05','timing','https://en.wikipedia.org/wiki/Six-Day_War'),
('גולן',1,1967,'Golan Heights captured','1967-06','timing','https://en.wikipedia.org/wiki/Six-Day_War'),
('גולן',1,1973,'Yom Kippur War','1973-10-06','timing',''),
('נצח',1,1967,'Victory in the Six-Day War','1967-06','timing',''),
('סיני',1,1956,'Sinai campaign','1956-10-29','timing',''),
('ניצנה',0,1955,'Operation Volcano at Nitzana','1955-11-02','timing',W+'מבצע_הר_געש'),
('ויצמן',1,1953,'President Weizmann died','1952-11-09','timing',W+'חיים_ויצמן'),
('אשכול',1,1969,'Prime Minister Eshkol died','1969-02-26','timing',W+'לוי_אשכול'),
('כפיר',1,1975,'Kfir fighter jet shown to the public','1975 (day not settled)','timing',W+'כפיר_(מטוס)'),
('כפיר',1,2024,'Kfir Bibas held hostage','2023-10-07','timing',W+'משפחת_ביבס'),
('בארי',1,2024,'FALL. Kibbutz Beeri massacre','2023-10-07','timing','https://ynetnews.com/magazine/article/hjwaalp4a'),
('ימית',0,1983,'FALL. Yamit evacuated','1982-04-21','timing',W+'ימית'),
('שמריהו',1,2022,'Rabbi Chaim Kanievsky died, full name Shmaryahu Yosef Chaim','2022-03-18','timing',W+'חיים_קנייבסקי'),
('ירחמיאל',1,2023,'Rabbi Gershon Edelstein died, full name Yerachmiel Gershon','2023-05-30','timing',W+'גרשון_אדלשטיין'),
('אהרון',1,2018,'Rabbi Aharon Leib Shteinman died (2017 was already up, before it)','2017-12-12','timing',W+'אהרן_יהודה_לייב_שטיינמן'),
('יורם',1,2016,'Rabbi Yoram Abergel died','2015-10-10','timing',W+"יורם_אברג'ל"),
('יוסף',1,2012,'Rabbi Yosef Shalom Elyashiv died','2012-07-18','timing',W+'יוסף_שלום_אלישיב'),
('מיכל',1,2011,'Rabbi Michel Yehuda Lefkowitz died','2011-06-27','timing',W+'מיכל_יהודה_ליפקוביץ'),
('אלעזר',1,2002,'Rabbi Elazar Shach died','2001-11-02','timing',W+'אלעזר_מנחם_מן_שך'),
('פנחס',1,1996,'Gur rebbe Pinchas Menachem Alter died','1996-03-07','timing',W+'פנחס_מנחם_אלתר'),
('יקותיאל',1,1994,'Klausenburg rebbe Yekutiel Yehuda Halberstam died in Netanya','1994-06','timing','https://en.wikipedia.org/wiki/Yekusiel_Yehudah_Halberstam'),
('שמחה',1,1992,'Gur rebbe Simcha Bunim Alter died','1992-07-07','timing',W+'שמחה_בונים_אלתר'),
('יואל',1,1980,'Satmar rebbe Yoel Teitelbaum died','1979-08-19','timing','https://en.wikipedia.org/wiki/Joel_Teitelbaum'),
('ישראל',1,1977,'Gur rebbe Yisrael Alter died','1977-02-20','timing',W+'ישראל_אלתר'),
('יערית',0,1979,'Song "Yaarit", Ruhama Raz, children song festival 9','1978','timing',W+'יערית'),
('חדוה',0,1971,'First Israeli TV drama, "Hedva and Shlomik"','1971-04-16','timing','https://www.maariv.co.il/culture/tv/article-833792'),
('אליאן',0,2004,'Elian, a character in "Love Around the Corner"','2003-07-13','timing',W+'אהבה_מעבר_לפינה'),
('למיס',2,2008,'Lamis, heroine of the Turkish series "Sanawat al-Dayaa"','2008-02-02','timing','https://ar.wikipedia.org/wiki/سنوات_الضياع'),
('רפיף',2,2008,'Rafif, same series','2008-02-02','timing','https://ar.wikipedia.org/wiki/سنوات_الضياع'),
('שריהאן',2,1985,'Sherihan, first Ramadan fawazeer','1985','timing','https://ar.wikipedia.org/wiki/شريهان'),
('צליל',0,1986,'','','open',''),('אליאור',1,1986,'','','open',''),('יובל',0,1992,'','','open',''),('עתי',1,2011,'','','open',''),
('כרמית',0,1978,'','','open',''),('רוית',0,1963,'','','open',''),('ענהאל',0,2012,'','','open',''),('תהל',0,2010,'','','open',''),('אופיר',0,2013,'','','open',''),
('נילי',0,2024,'Maybe the Nili unit set up after 7 October','2023','open','https://en.wikipedia.org/wiki/Nili_(unit)'),
('אדל',0,2012,'Adele, or the daughter of the Baal Shem Tov: ynet gives both','2011','open',Y2)]
f=lambda x:'<5' if x<0 else x
R=[]
for n,g,y,ev,d,k,s in E:
    v=next(r[7] for r in D['n'][n] if r[0]==g); i=y-1949
    R.append([n,D['g'][g],y]+[f(v[j]) if 0<=j<len(v) else '' for j in range(i-2,i+3)]+[k,ev,d,s])
with open(os.path.join(H,'jumps.csv'),'w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh); w.writerow('name group year y-2 y-1 y y+1 y+2 evidence event event_date source'.split()); w.writerows(R)
for r in R: print(*r[:10],sep=' | ')
