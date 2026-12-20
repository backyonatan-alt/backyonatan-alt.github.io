import json, math, datetime
W=390
J=[("רז הרשקו","+78",11,30),("יצחק אשפיז","-60",14,27),("כרם פרימו","-63",19,10),("ענבל שמש","-57",27,6),("ענבר לניר","-78",29,4),("מאיה גושן","-70",27,3),("גפן פרימו","-52",30,2)]
M=[1.52,1.52,1.5,1.46,1.46,1.45,1.45,1.08,1.23,1.1,1.04,0.84,0.89,0.91,0.89,1.17,1.02,0.98,0.87,0.88,1.26,1.23,1.25,0.85,0.85,0.83,0.96,0.85,0.9,0.82]
def kg(w): return f'<span dir="ltr">{w}</span> ק״ג'

def wrap(title,h,fonts,body):
    return f'''<!doctype html>
<html lang="he">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>
body{{margin:0}}
a{{color:inherit}}a:hover{{color:inherit}}
</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''

# ---------- A: Medal Meter (light, editorial) ----------
def A(h):
    HI="#1d5fb4"; SUB="#5b6270"
    # scale 0..3 across 330px
    sx=lambda v: 10+v/3*330
    ticks=''.join(f'<line x1="{sx(t)}" x2="{sx(t)}" y1="30" y2="40" stroke="#8a909b" stroke-width="1"></line><text x="{sx(t)}" y="56" text-anchor="middle" font-size="12" fill="{SUB}">{t}</text>' for t in (0,1,2,3))
    scale=f'''<svg viewBox="0 0 350 62" role="img" aria-label="0.8 מדליות צפויות על סולם של 0 עד 3" style="display: block; width: 100%; height: 62px; direction: ltr">
<rect x="10" y="22" width="330" height="10" rx="5" fill="#e7e9ee"></rect>
<rect x="10" y="22" width="{sx(0.82)-10}" height="10" rx="5" fill="{HI}"></rect>
<circle cx="{sx(1.52)}" cy="27" r="6" fill="#fff" stroke="#8a909b" stroke-width="2"></circle>
<text x="{sx(1.52)}" y="12" text-anchor="middle" font-size="12" fill="{SUB}">אחרי פריז 1.5</text>
<circle cx="{sx(0.82)}" cy="27" r="9" fill="{HI}" stroke="#fff" stroke-width="3"></circle>
{ticks}
</svg>'''
    # sparkline
    cw,ch=350,120; x=lambda i: 8+i*(cw-72)/(len(M)-1); y=lambda v: 100-(v-0.6)/(1.6-0.6)*84
    path='M'+' L'.join(f'{x(i):.1f},{y(v):.1f}' for i,v in enumerate(M))
    spark=f'''<svg viewBox="0 0 {cw} {ch}" role="img" aria-label="מדליות צפויות לפי חודש, מאוגוסט 2024 עד דצמבר 2026" style="display: block; width: 100%; height: {ch}px; direction: ltr">
<line x1="8" x2="350" y1="{y(1)}" y2="{y(1)}" stroke="#e7e9ee" stroke-width="1"></line>
<text x="350" y="{y(1)-5}" text-anchor="end" font-size="11" fill="#8a909b">מדליה אחת</text>
<path d="{path}" fill="none" stroke="{HI}" stroke-width="2.5" stroke-linejoin="round"></path>
<circle cx="{x(0)}" cy="{y(M[0])}" r="4" fill="#fff" stroke="{HI}" stroke-width="2"></circle>
<circle cx="{x(len(M)-1)}" cy="{y(M[-1])}" r="5" fill="{HI}"></circle>
<text x="{x(0)}" y="{y(M[0])-10}" font-size="12" font-weight="700" fill="#14181f">1.5 אחרי פריז</text>
<text x="{x(len(M)-1)+8}" y="{y(M[-1])+4}" font-size="12" font-weight="700" fill="#14181f">0.8 היום</text>
<text x="8" y="116" font-size="11" fill="#8a909b">אוג׳ 2024</text><text x="{x(len(M)-1)}" y="116" font-size="11" fill="#8a909b" text-anchor="end">דצמ׳ 2026</text>
</svg>'''
    rows=''.join(f'''<div style="display: grid; grid-template-columns: minmax(0, 1fr) 96px 44px; gap: 12px; align-items: center; padding: 10px 0; border-bottom: 1px solid #e7e9ee">
<div><div style="font-size: 17px; font-weight: 700; line-height: 1.25">{n}</div><div style="font-size: 13px; color: {SUB}">{kg(w)} · מקום {r} בעולם</div></div>
<div style="height: 10px; background: #f3f5f8; border-radius: 5px; direction: ltr"><div style="width: {p/40*100:.0f}%; height: 10px; border-radius: 5px; background: {HI if p>=10 else '#9db8dd'}"></div></div>
<div style="font-size: 20px; font-weight: 800; text-align: end; color: {HI if p>=10 else '#14181f'}">{p}%</div>
</div>''' for n,w,r,p in J)
    body=f'''<div dir="rtl" style="width: {W}px; height: {h}px; box-sizing: border-box; background: #ffffff; color: #14181f; font-family: Heebo, sans-serif; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 14px 20px; border-bottom: 1px solid #e7e9ee">
<div style="font-family: 'IBM Plex Sans Hebrew', Heebo, sans-serif; font-weight: 700; font-size: 19px">מד המדליות</div>
<div style="font-size: 13px; color: {SUB}">ג׳ודו · לוס אנג׳לס 2028</div>
</div>
<div style="padding: 22px 20px 0; display: flex; flex-direction: column; gap: 12px">
<div style="font-size: 13px; font-weight: 700; color: {HI}">עודכן אחרי המאסטרס בדושנבה, 18 בדצמבר</div>
<h1 style="margin: 0; font-family: 'IBM Plex Sans Hebrew', Heebo, sans-serif; font-weight: 700; font-size: 30px; line-height: 1.15">כמה מדליות ג׳ודו ישראל תביא מלוס אנג׳לס?</h1>
<div style="display: flex; gap: 28px; align-items: flex-end; margin-top: 6px">
<div><div style="font-size: 88px; font-weight: 800; line-height: 0.95; color: {HI}">0.8</div><div style="font-size: 15px; color: {SUB}">מדליות צפויות</div></div>
<div style="padding-bottom: 2px"><div style="font-size: 44px; font-weight: 800; line-height: 1">60%</div><div style="font-size: 15px; color: {SUB}">סיכוי למדליה אחת לפחות</div></div>
</div>
{scale}
</div>
<div style="padding: 22px 20px 0">
<h2 style="margin: 0 0 2px; font-family: 'IBM Plex Sans Hebrew', Heebo, sans-serif; font-weight: 700; font-size: 21px; line-height: 1.25">התחזית ירדה מאז פריז</h2>
<div style="font-size: 14px; color: {SUB}; margin-bottom: 8px">מדליות ג׳ודו צפויות, חודש אחרי חודש</div>
{spark}
</div>
<div style="margin: 22px 20px 0; padding: 16px 18px; background: #f3f5f8; border-radius: 14px; display: flex; flex-direction: column; gap: 10px">
<div style="font-size: 17px; font-weight: 700">מה זז בסוף השבוע</div>
<div style="display: flex; justify-content: space-between; gap: 12px; font-size: 15px"><div><b>רז הרשקו</b> <span style="color: {SUB}">מקום 7 במאסטרס</span></div><div style="font-weight: 700; white-space: nowrap; color: #b3261e">מ-39% ל-30%</div></div>
<div style="display: flex; justify-content: space-between; gap: 12px; font-size: 15px"><div><b>כרם פרימו</b> <span style="color: {SUB}">הפסד בסיבוב השני</span></div><div style="font-weight: 700; white-space: nowrap; color: #b3261e">מ-12% ל-10%</div></div>
<div style="display: flex; justify-content: space-between; gap: 12px; font-size: 15px"><div><b>יצחק אשפיז</b> <span style="color: {SUB}">מקום 5 במאסטרס</span></div><div style="font-weight: 700; white-space: nowrap; color: {SUB}">בלי שינוי</div></div>
</div>
<div style="padding: 24px 20px 0">
<h2 style="margin: 0 0 2px; font-family: 'IBM Plex Sans Hebrew', Heebo, sans-serif; font-weight: 700; font-size: 21px">הסיכוי של כל ג׳ודוקא למדליה</h2>
<div style="font-size: 14px; color: {SUB}; margin-bottom: 4px">אם יתחרו בלוס אנג׳לס. לחצו על שם לעמוד האישי.</div>
{rows}
</div>
<div style="padding: 22px 20px 0"><a href="#share" style="display: block; text-align: center; background: #25d366; color: #06310f; font-size: 17px; font-weight: 700; padding: 14px; border-radius: 12px; text-decoration: none">שתפו בוואטסאפ</a></div>
<div style="padding: 16px 20px 22px; font-size: 13.5px; color: {SUB}; line-height: 1.5">איך זה עובד: דירוג מכל קרב בינלאומי מאז 2012, ו-40 אלף הרצות של הטורניר האולימפי. מתעדכן לבד אחרי כל תחרות.</div>
</div>'''
    return wrap("Medal Meter",h,"family=Heebo:wght@400;700;800&family=IBM+Plex+Sans+Hebrew:wght@700",body)

# ---------- B: Podium (scoreboard) ----------
def B(h):
    BK="#0c0c0e"; Y="#ffd400"; BL="#1746d1"; G="#b9bcc6"
    bw=350/len(M)
    bars=''.join(f'<rect x="{i*bw+1:.1f}" y="{64-v/1.6*60:.1f}" width="{bw-2:.1f}" height="{v/1.6*60:.1f}" fill="{"#ffffff" if i==len(M)-1 else ("#ffd400" if i==0 else "#4a4c55")}"></rect>' for i,v in enumerate(M))
    chart=f'''<svg viewBox="0 0 350 84" role="img" aria-label="מדליות צפויות לפי חודש מאז פריז" style="display: block; width: 100%; height: 84px; direction: ltr">{bars}
<text x="0" y="80" font-size="12" font-weight="700" fill="{Y}">1.5 אחרי פריז</text><text x="350" y="80" font-size="12" font-weight="700" fill="#ffffff" text-anchor="end">0.8 היום</text></svg>'''
    D={"רז הרשקו":"-9","כרם פרימו":"-2"}
    def row(i,n,w,r,p):
        white=i%2==0
        bg="#ffffff" if white else BL; fg=BK if white else "#ffffff"; sub="#4a4c55" if white else "#dbe4ff"
        d=D.get(n)
        delta=f'<div dir="ltr" style="font-size: 13px; font-weight: 700; color: {"#b3261e" if white else "#ffd9d4"}">{d}</div>' if d else ''
        return f'''<div style="display: grid; grid-template-columns: minmax(0, 1fr) auto 84px; align-items: stretch; background: {bg}; color: {fg}; height: 62px">
<div style="padding: 0 14px; display: flex; flex-direction: column; justify-content: center"><div style="font-size: 19px; font-weight: 800; line-height: 1.15">{n}</div><div style="font-size: 12.5px; color: {sub}">{kg(w)} · מקום {r} בעולם</div></div>
<div style="display: flex; align-items: center; padding: 0 10px">{delta}</div>
<div dir="ltr" style="background: {BK}; color: {Y}; margin: 5px; display: flex; align-items: baseline; justify-content: center; gap: 2px; padding-top: 6px; box-sizing: border-box"><span style="font-size: 36px; font-weight: 900; line-height: 1">{p}</span><span style="font-size: 15px; font-weight: 700">%</span></div>
</div>'''
    rows=''.join(row(i,*j) for i,j in enumerate(J))
    body=f'''<div dir="rtl" style="width: {W}px; height: {h}px; box-sizing: border-box; background: {BK}; color: #ffffff; font-family: Rubik, sans-serif; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 12px 20px; background: {Y}; color: {BK}">
<div style="font-weight: 900; font-size: 24px; line-height: 1">פודיום</div>
<div style="font-size: 13px; font-weight: 700">ג׳ודו · לוס אנג׳לס 2028</div>
</div>
<div style="padding: 26px 20px 0">
<div style="font-size: 15px; color: {G}">מדליות ג׳ודו צפויות לישראל</div>
<div style="display: flex; gap: 18px; align-items: flex-end; margin-top: 4px">
<div dir="ltr" style="font-size: 124px; font-weight: 900; line-height: 0.9; letter-spacing: -3px">0.8</div>
<div style="padding-bottom: 8px"><div style="font-size: 46px; font-weight: 900; line-height: 1; color: {Y}">60%</div><div style="font-size: 14px; color: {G}; line-height: 1.3">סיכוי למדליה<br>אחת לפחות</div></div>
</div>
<div style="margin-top: 22px">{chart}</div>
</div>
<div style="padding: 26px 20px 0">
<div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 10px"><h2 style="margin: 0; font-size: 22px; font-weight: 900">הלוח</h2><div style="font-size: 13px; color: {G}">אחרי המאסטרס בדושנבה · 18.12</div></div>
<div style="display: flex; flex-direction: column; gap: 5px">{rows}</div>
</div>
<div style="margin: 24px 20px 0; padding: 16px 18px; border: 2px solid {Y}; display: flex; flex-direction: column; gap: 8px">
<div style="font-size: 13px; font-weight: 700; color: {Y}">סוף השבוע במשפט אחד</div>
<div style="font-size: 19px; font-weight: 800; line-height: 1.3">הרשקו נעצרה ברבע הגמר בדושנבה, והתחזית ירדה מ-0.9 ל-0.8 מדליות.</div>
</div>
<div style="padding: 22px 20px 0"><a href="#share" style="display: block; text-align: center; background: #25d366; color: #06310f; font-size: 17px; font-weight: 800; padding: 15px; text-decoration: none">שתפו בוואטסאפ</a></div>
<div style="padding: 16px 20px 22px; font-size: 13.5px; color: {G}; line-height: 1.5">דירוג מכל קרב בינלאומי מאז 2012, ו-40 אלף הרצות של הטורניר האולימפי. מתעדכן לבד אחרי כל תחרות.</div>
</div>'''
    return wrap("Podium",h,"family=Rubik:wght@400;700;800;900",body)

# ---------- C: Olympic Radar ----------
def C(h):
    BG="#1238c9"; Y="#ffd84a"; L="#cfdaff"
    R=160; cx=cy=175
    rr=lambda p: R*math.log(0.6/p)/math.log(0.6/0.02)
    rings=''.join(f'<circle cx="{cx}" cy="{cy}" r="{rr(p):.1f}" fill="none" stroke="#ffffff" stroke-opacity="{0.55 if p==0.02 else 0.3}" stroke-width="1"></circle><text x="{cx+3}" y="{cy-rr(p)+13:.1f}" font-size="11" fill="{L}" font-family="IBM Plex Mono, monospace">{int(p*100)}%</text>' for p in (0.25,0.10,0.05,0.02))
    ang={"רז הרשקו":(-35,'s'),"יצחק אשפיז":(168,'e'),"כרם פרימו":(35,'s'),"ענבל שמש":(205,'e'),"ענבר לניר":(100,'s'),"מאיה גושן":(-70,'s'),"גפן פרימו":(-125,'e')}
    bl=''
    for n,w,r,p in J:
        a,side=ang[n]; rad=math.radians(a); x=cx+rr(p/100)*math.cos(rad); y=cy+rr(p/100)*math.sin(rad)
        big=p>=10
        dx=9 if side=='s' else -9
        anchor='start' if side=='s' else 'end'
        sur=n.split()[-1]
        bl+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 if big else 4.5}" fill="{Y if big else "#ffffff"}"></circle>'
        bl+=f'<text x="{x+dx:.1f}" y="{y+4:.1f}" text-anchor="{anchor}" direction="ltr" font-size="{14 if big else 12}" font-weight="{800 if big else 400}" fill="#ffffff" stroke="#1238c9" stroke-width="4" paint-order="stroke" stroke-linejoin="round">{sur} {p}%</text>' if side=='s' else f'<text x="{x+dx:.1f}" y="{y+4:.1f}" text-anchor="{anchor}" direction="ltr" font-size="{14 if big else 12}" font-weight="{800 if big else 400}" fill="#ffffff" stroke="#1238c9" stroke-width="4" paint-order="stroke" stroke-linejoin="round">{p}% {sur}</text>'
    radar=f'''<svg viewBox="0 0 350 350" role="img" aria-label="רדאר: כל ג׳ודוקא ישראלי כנקודה, קרוב יותר למרכז פירושו סיכוי גבוה יותר למדליה" style="display: block; width: 100%; height: 350px; direction: ltr">
<line x1="{cx-R}" x2="{cx+R}" y1="{cy}" y2="{cy}" stroke="#ffffff" stroke-opacity="0.18"></line><line x1="{cx}" x2="{cx}" y1="{cy-R}" y2="{cy+R}" stroke="#ffffff" stroke-opacity="0.18"></line>
{rings}
<circle cx="{cx}" cy="{cy}" r="{rr(0.5):.1f}" fill="#ffffff"></circle>
<text x="{cx}" y="{cy+rr(0.5)+15:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">פודיום</text>
{bl}
</svg>'''
    rows=''.join(f'''<div style="display: grid; grid-template-columns: 34px minmax(0, 1fr) auto 52px; gap: 10px; align-items: baseline; padding: 9px 0; border-bottom: 1px solid rgba(255,255,255,0.22)">
<div dir="ltr" style="font-family: 'IBM Plex Mono', monospace; font-size: 13px; color: {L}; text-align: end">#{r}</div>
<div style="font-size: 17px; font-weight: {800 if p>=10 else 400}">{n}</div>
<div style="font-size: 13px; color: {L}">{kg(w)}</div>
<div dir="ltr" style="font-family: 'IBM Plex Mono', monospace; font-size: 18px; font-weight: 600; text-align: right; color: {Y if p>=10 else "#ffffff"}">{p}%</div>
</div>''' for n,w,r,p in J)
    cell=lambda big,lab: f'<div style="padding: 12px 10px; border-inline-start: 1px solid rgba(255,255,255,0.3)"><div dir="ltr" style="font-family: \'IBM Plex Mono\', monospace; font-size: 30px; font-weight: 600; line-height: 1; text-align: right">{big}</div><div style="font-size: 12.5px; color: {L}; margin-top: 5px; line-height: 1.3">{lab}</div></div>'
    log=lambda d,t: f'<div style="display: grid; grid-template-columns: 46px minmax(0, 1fr); gap: 10px; font-size: 14.5px; line-height: 1.4"><div dir="ltr" style="font-family: \'IBM Plex Mono\', monospace; font-size: 13px; color: {L}; text-align: right">{d}</div><div>{t}</div></div>'
    body=f'''<div dir="rtl" style="width: {W}px; height: {h}px; box-sizing: border-box; background: {BG}; color: #ffffff; font-family: Heebo, sans-serif; display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: center; padding: 14px 20px; border-bottom: 1px solid rgba(255,255,255,0.3)">
<div style="font-weight: 800; font-size: 19px">רדאר אולימפי</div>
<div dir="ltr" style="font-family: 'IBM Plex Mono', monospace; font-size: 12.5px; color: {L}">JUDO · LA 2028</div>
</div>
<div style="padding: 20px 20px 0">
<h1 style="margin: 0; font-size: 29px; font-weight: 800; line-height: 1.15">כמה קרובה ישראל לפודיום בג׳ודו?</h1>
<div style="font-size: 15px; color: {L}; margin-top: 8px; line-height: 1.45">כל נקודה היא ג׳ודוקא. ככל שהיא קרובה למרכז, הסיכוי למדליה בלוס אנג׳לס גבוה יותר.</div>
</div>
<div style="padding: 10px 20px 0">{radar}</div>
<div style="margin: 12px 20px 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 1px solid rgba(255,255,255,0.3); border-bottom: 1px solid rgba(255,255,255,0.3); border-inline-end: 1px solid rgba(255,255,255,0.3)">
{cell("0.8","מדליות צפויות")}{cell("60%","סיכוי למדליה אחת לפחות")}{cell("1.5","התחזית אחרי פריז")}
</div>
<div style="padding: 22px 20px 0">
<h2 style="margin: 0 0 4px; font-size: 20px; font-weight: 800">על הרדאר</h2>
{rows}
</div>
<div style="padding: 22px 20px 0; display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0 0 2px; font-size: 20px; font-weight: 800">תנועות אחרונות</h2>
{log("18.12","המאסטרס בדושנבה. הרשקו ירדה מ-39% ל-30%, פרימו מ-12% ל-10%.")}
{log("5.12","גראנד סלאם טוקיו. שמש סיימה חמישית ועלתה ל-6%.")}
{log("29.10","גראנד סלאם אבו דאבי. הרשקו בגמר, אשפיז חמישי.")}
</div>
<div style="padding: 22px 20px 0"><a href="#share" style="display: block; text-align: center; background: #25d366; color: #06310f; font-size: 17px; font-weight: 700; padding: 14px; border-radius: 999px; text-decoration: none">שתפו בוואטסאפ</a></div>
<div style="padding: 16px 20px 22px; font-size: 13.5px; color: {L}; line-height: 1.5">דירוג מכל קרב בינלאומי מאז 2012, ו-40 אלף הרצות של הטורניר האולימפי. מתעדכן לבד אחרי כל תחרות.</div>
</div>'''
    return wrap("Olympic Radar",h,"family=Heebo:wght@400;700;800&family=IBM+Plex+Mono:wght@400;600",body)

import sys
H=json.load(open('h.json')) if len(sys.argv)>1 else {"A":1500,"B":1500,"C":1500}
files={"Main.dc.html":A(H["A"]),"Podium.dc.html":B(H["B"]),"Radar.dc.html":C(H["C"])}
for k,v in files.items(): open('project/'+k,'w').write(v)
# preview copies for a local look
for k,v in files.items():
    p=v.replace('<x-dc>','').replace('</x-dc>','').replace('<helmet>','').replace('</helmet>','').replace('<script src="./support.js"></script>','')
    open('prev_'+k.split('.')[0]+'.html','w').write(p)
names={"Main.dc.html":("A","Medal Meter: light, editorial"),"Podium.dc.html":("B","Podium: judo scoreboard"),"Radar.dc.html":("C","Olympic Radar: distance to the podium")}
boards={}; x=0
for k,(key,t) in names.items():
    boards[k]={"x":x,"y":0,"w":W,"h":H[key],"title":f"{key} · {t}"}; x+=W+80
canvas={"v":3,"createdOnFiles":{"v":1,"at":datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")},"title":"Israel Olympic meter: three design directions","launch":{"view":"canvas"},"pages":[],"boards":boards,"order":list(names),"notes":{"t1":{"x":0,"y":-300,"text":"Three directions for the live judo site","kind":"title1","maxW":3*W+160}},"designSystems":[]}
json.dump(canvas,open('project/canvas.json','w'),ensure_ascii=False,indent=1)
