L=[("Canaanite walled city","about 1900 BC",-1900,1),("Egyptian stronghold","1400s BC",-1450,1),("Burned","about 1000 BC",-1000,0),
("Fortress of the kingdom of Israel","800s BC",-880,1),("Assyrian province capital","732 BC",-732,1),("The mound is left empty","about 350 BC",-350,0),
("Roman legion camp","100s to 200s AD",150,1),("Battles for Lajjun","940, 945",940,1),("Crusader estate, 100 sergeants","1100s",1150,1),
("Mamluk fort and post station","1400s",1450,1),("Ottoman district capital and khan","1500s to 1700s",1600,1),("British police fort","1940",1940,1),("Iraqi army base, taken by Golani","1948",1948,1)]
HEAD='''<!doctype html><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Inter:wght@400;500;600;700&display=swap" rel=stylesheet>
<style>body{margin:0}.s{position:relative;width:1600px;height:1000px;background:url(bg.png) 0 0/1600px 1000px;font-family:Inter,Arial,sans-serif;overflow:hidden}
h1{font-family:Fraunces,serif;font-weight:800;margin:0}svg{position:absolute;left:0;top:0}
.tag{position:absolute;left:28px;top:24px;background:#1d1a16;color:#fff;font:700 13px Inter;letter-spacing:.1em;padding:6px 10px;border-radius:4px}
%s</style><div class=s>%s<div class=tag>OPTION %s</div></div>'''
# A: time rail on a dark scrim, true time scale
def A():
    y0,y1=285,955
    def Y(t):return y1-(t+1950)/(1950+1948)*(y1-y0)
    o=['<div style="position:absolute;left:0;top:0;width:520px;height:1000px;background:linear-gradient(90deg,rgba(14,18,22,.93) 0,rgba(14,18,22,.88) 70%,rgba(14,18,22,0) 100%)"></div>',
    '<div style="position:absolute;left:44px;top:70px;width:440px;color:#fff"><div style="font:700 12px Inter;letter-spacing:.14em;color:#ffcf6b">WADI ARA</div><h1 style="font-size:28px;line-height:1.08;margin-top:6px">One gap in the ridge. 3,800 years of building on it.</h1><div style="font-size:14px;color:#c9c4ba;margin-top:8px;line-height:1.4">The way through the hills, coast to Jezreel Valley.</div></div>',
    '<svg width=1600 height=1000><line x1=120 x2=120 y1=%d y2=%d stroke="#5a5f66" stroke-width=2 />'%(y0,y1)]
    for yr in (-1500,-1000,-500,0,500,1000,1500):
        o.append('<text x=104 y=%d fill="#8b9098" font-size=11.5 text-anchor=end font-family=Inter>%s</text><line x1=114 x2=120 y1=%d y2=%d stroke="#5a5f66"/>'%(Y(yr)+4,('%d BC'%-yr if yr<0 else ('0' if yr==0 else str(yr))),Y(yr),Y(yr)))
    ly=[];
    for n,d,t,k in L:
        y=Y(t);lab=y
        if ly and ly[-1]-lab<24:lab=ly[-1]-24
        ly.append(lab)
        if k:o.append('<circle cx=120 cy=%.0f r=6.5 fill="#ffcf6b"/><path d="M127 %.0f L150 %.0f L160 %.0f" stroke="#ffcf6b" stroke-opacity=.5 fill=none /><text x=166 y=%.0f fill="#fff" font-size=14 font-weight=600 font-family=Inter>%s <tspan fill="#a9a399" font-weight=400 font-size=12> %s</tspan></text>'%(y,y,y,lab,lab+5,n,d))
        else:o.append('<circle cx=120 cy=%.0f r=5 fill="#14181c" stroke="#e0573a" stroke-width=2 /><path d="M127 %.0f L150 %.0f L160 %.0f" stroke="#e0573a" stroke-opacity=.5 fill=none /><text x=166 y=%.0f fill="#ff8a6e" font-size=13 font-style=italic font-family=Inter>%s, %s</text>'%(y,y,y,lab,lab+5,n,d))
    o.append('<path d="M500 592 L606 592" stroke="#ffcf6b" stroke-width=2 stroke-dasharray="3 4"/></svg>')
    return HEAD%('',''.join(o),'A')
# B: tell cross-section, strata as earth layers of a mound
def B():
    o=['<div style="position:absolute;left:28px;top:70px;width:470px;height:900px;background:#f4ead6;border-radius:6px;box-shadow:0 10px 40px rgba(0,0,0,.45)"></div>',
    '<div style="position:absolute;left:56px;top:96px;width:420px;color:#2a2219"><div style="font:700 12px Inter;letter-spacing:.14em;color:#a0522d">WADI ARA · THE SPOT, CUT OPEN</div><h1 style="font-size:28px;line-height:1.1;margin-top:6px">Ruined, rebuilt, ruined, rebuilt. Same hill.</h1></div><svg width=1600 height=1000>']
    built=[x for x in L];n=len(built);top=250;bot=935;h=(bot-top)/n
    cols=['#c9a25e','#c08f52','#5b4a3a','#b98349','#ad7742','#5b4a3a','#a26c3d','#996338','#8f5b34','#86542f','#7c4d2b','#6f4a30','#5e4a3c']
    for i,(nm,d,t,k) in enumerate(built):
        yb=bot-i*h;yt=yb-h+2;ins=i*9.5
        xl=56+ins;xr=300-ins*0.25
        if k:
            o.append('<path d="M%.0f %.0f Q%.0f %.0f %.0f %.0f L%.0f %.0f Q%.0f %.0f %.0f %.0f Z" fill="%s"/>'%(xl,yb,(xl+xr)/2,yb-5,xr,yb,xr-3,yt,(xl+xr)/2,yt-5,xl+9,yt,cols[i]))
            o.append('<line x1=%.0f x2=318 y1=%.0f y2=%.0f stroke="#b9a98c"/><text x=324 y=%.0f font-family=Inter font-size=13 font-weight=600 fill="#2a2219">%s</text><text x=324 y=%.0f font-family=Inter font-size=11.5 fill="#7a6c58">%s</text>'%(xr,(yb+yt)/2,(yb+yt)/2,(yb+yt)/2-2,nm.replace(', 100 sergeants','').replace(', taken by Golani','').replace(' and post station','').replace(' and khan','').replace(' of the kingdom',''),(yb+yt)/2+13,d))
        else:
            ym=(yb+yt)/2
            o.append('<path d="M%.0f %.0f Q%.0f %.0f %.0f %.0f" stroke="#2b211a" stroke-width=7 fill=none stroke-dasharray="14 5 4 5"/>'%(xl+4,ym,(xl+xr)/2,ym-5,xr,ym))
            o.append('<text x=324 y=%.0f font-family=Inter font-size=12.5 font-style=italic fill="#a0522d">%s, %s</text>'%(ym+4,nm,d))
    o.append('<text x=56 y=958 font-family=Inter font-size=11 fill="#7a6c58">A drawing of the idea, not a measured section.</text>')
    o.append('<path d="M498 592 L606 592" stroke="#f4ead6" stroke-width=2.5/><circle cx=612 cy=592 r=6 fill="#f4ead6"/></svg>')
    return HEAD%('',''.join(o),'B')
# C: one era at a time, map is the hero; stepper strip at the bottom
def C():
    o=['<div style="position:absolute;left:0;bottom:0;width:1600px;height:330px;background:linear-gradient(0deg,rgba(12,15,18,.94) 0,rgba(12,15,18,.85) 55%,rgba(12,15,18,0) 100%)"></div>',
    '<div style="position:absolute;left:60px;bottom:118px;color:#fff;width:900px"><div style="font:700 12px Inter;letter-spacing:.14em;color:#ffcf6b">WADI ARA · 7 OF 13</div><div style="display:flex;align-items:baseline;gap:22px;margin-top:4px"><h1 style="font-size:64px;line-height:1">150 AD</h1><div><div style="font:600 24px Inter">Roman legion camp</div><div style="font:400 15px Inter;color:#c9c4ba;margin-top:4px">The Sixth Legion, set here to guard the road. The mound next door had been empty for 500 years.</div></div></div></div><svg width=1600 height=1000>']
    x0=60;w=(1480)/13
    for i,(nm,d,t,k) in enumerate(L):
        x=x0+i*w;cur=i==6
        if k:o.append('<rect x=%.0f y=912 width=%.0f height=%d rx=3 fill="%s"/>'%(x,w-6,14,'#ffcf6b' if cur else ('#8d7a4c' if i<6 else '#3b4047')))
        else:o.append('<rect x=%.0f y=917 width=%.0f height=4 fill="none" stroke="%s" stroke-dasharray="3 4"/>'%(x,w-6,'#e0573a'))
        o.append('<text x=%.0f y=950 font-family=Inter font-size=11.5 fill="%s" font-weight="%s">%s</text>'%(x,'#fff' if cur else '#8b9098','700' if cur else '400',d.replace('about ','').replace('100s to 200s AD','150 AD').replace('1500s to 1700s','1600s')))
    o.append('<circle cx=626 cy=592 r=34 fill="none" stroke="#ffcf6b" stroke-width=3 /><circle cx=626 cy=592 r=48 fill="none" stroke="#ffcf6b" stroke-opacity=.4 stroke-width=2 /></svg>')
    return HEAD%('',''.join(o),'C')
for k,f in (('a',A),('b',B),('c',C)):open('opt-%s.html'%k,'w').write(f())
