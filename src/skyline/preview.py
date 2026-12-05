"""Quick look at data/towers.csv for checking, not the article design. Writes preview-draft.svg."""
import csv
R=list(csv.DictReader(open('data/towers.csv')))
W,H=1200,560; s=[]
def T(x,y,t,sz=13,a='start',c='#333',w=400): s.append(f'<text x="{x}" y="{y}" font-size="{sz}" text-anchor="{a}" fill="{c}" font-weight="{w}" font-family="Heebo,Arial">{t}</text>')
# left: year x height
x0,x1,y0,y1=60,700,500,70
X=lambda y:x0+(y-1960)/(2030-1960)*(x1-x0); Y=lambda h:y0-(h-100)/(350-100)*(y0-y1)
for h in (100,150,200,250,300,350):
    s.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(h)}" y2="{Y(h)}" stroke="#eee"/>'); T(x0-8,Y(h)+4,h,11,'end','#999')
for y in range(1960,2031,10): T(X(y),y0+18,y,11,'middle','#999')
for r in R:
    if not r['height_m']: continue
    h=float(r['height_m']); tlv=r['city']=='Tel Aviv'; col='#9aa0a6' if tlv else '#e8590c'
    if r['status']=='completed' and r['year']:
        s.append(f'<circle cx="{X(int(r["year"][:4])):.1f}" cy="{Y(h):.1f}" r="5" fill="{col}" fill-opacity=".85"/>')
T(x0,30,'Every tower 120 m and up in Gush Dan, by year finished',17,w=700)
T(x0,50,'Gray: Tel Aviv. Orange: Ramat Gan, Givatayim, Bnei Brak, Bat Yam, Petah Tikva, Ramat HaSharon. Height in meters.',12,c='#666')
# right: map
la0,la1,lo0,lo1=31.995,32.155,34.725,34.875
mx0,mx1,my0,my1=760,1180,520,60
MX=lambda lo:mx0+(lo-lo0)/(lo1-lo0)*(mx1-mx0); MY=lambda la:my0-(la-la0)/(la1-la0)*(my0-my1)
s.append(f'<rect x="{mx0}" y="{my1}" width="{mx1-mx0}" height="{my0-my1}" fill="#f6f6f4"/>')
for r in R:
    if not r['lat']: continue
    h=float(r['height_m'] or 150); rr=2+ (h-110)/40; tlv=r['city']=='Tel Aviv'; col='#9aa0a6' if tlv else '#e8590c'
    if r['status']=='completed': s.append(f'<circle cx="{MX(float(r["lon"])):.1f}" cy="{MY(float(r["lat"])):.1f}" r="{rr:.1f}" fill="{col}" fill-opacity=".8"/>')
    else: s.append(f'<circle cx="{MX(float(r["lon"])):.1f}" cy="{MY(float(r["lat"])):.1f}" r="{rr:.1f}" fill="none" stroke="#333"/>')
T(mx0,30,'Where they stand',17,w=700); T(mx0,50,'Size by height. Hollow: under construction. Sea on the left.',12,c='#666')
open('preview-draft.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#fff"/>'+''.join(s)+'</svg>')
