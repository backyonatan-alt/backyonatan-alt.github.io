"""Play mode reel (Thu 24 Dec 2026): his Mac's Play mode clips, captions, no voice.
usage: python3 cut_play.py <clips dir> <work dir> <out prefix> [45]"""
import subprocess as sp, sys, os, json
S,W,OUT=sys.argv[1:4]; R45=len(sys.argv)>4
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(W,'45' if R45 else '916'); os.makedirs(W,exist_ok=True)
H=1350 if R45 else 1920; F=0.2; ENDL=2.4
crop='crop=1080:1350:0:280,' if R45 else ''
# clip, start, length on screen, speed, captions [(from, text, high)]
SH=[('alien-arrives',1.2,4.8,1,[(0,'עוד יום רגיל בתל אביב',0),(1.3,'ואז הגיע חייזר',0)]),
('alien-close',4.0,2.4,1,[(0,'הוספתי למפה מצב משחק',0)]),
('menu',0.5,3.4,1.6,[(0,'12 אורחים. אתם בוחרים מי בא',1)]),
('cat',4.5,2.3,1,[(0,'חתול ענק',0)]),
('boars',3.6,2.5,1,[(0,'חזירי בר מחיפה<br>שעברו לכיכר רבין',0)]),
('matkot',4.5,2.2,1,[(0,'מטקות. בענק',0)]),
('snow',0.2,2.8,1,[(0,'ואפילו שלג',0)]),
('rebuild',0.3,2.6,1,[(0,'הרסתם? בונים מחדש בלחיצה',0)])]
caps=[];t=0
for _,_,l,_,cs in SH:
    for j,(a,x,h) in enumerate(cs): caps.append((t+a,t+(cs[j+1][0] if j+1<len(cs) else l),x,h))
    t+=l
TOT=t+ENDL
json.dump({f'c{i}':[c[2],'',c[3]] for i,c in enumerate(caps)},open(W+'/tx.json','w'))
sp.check_call(['node',HERE+'/overlays-play.js',W]+(['45'] if R45 else []),env={**os.environ,'TXJSON':W+'/tx.json'})
cmd=['ffmpeg','-v','error','-y']; fc=''; E='setsar=1,fps=30,format=yuv420p,settb=1/30'
for i,(f,s,l,v,_) in enumerate(SH):
    cmd+=['-ss',str(s),'-t',str((l+F)*v+.1),'-i',f'{S}/{f}.mp4']; fc+=f'[{i}:v]{crop}setpts=(PTS-STARTPTS)/{v},{E},trim=0:{l+F:.3f}[s{i}];'
n=len(SH); cmd+=['-loop','1','-t',str(ENDL+F),'-i',W+'/end.png']; fc+=f'[{n}:v]{E}[s{n}];'
t=0;p='s0'
for i in range(1,n+1):
    t+=SH[i-1][2]; fc+=f'[{p}][s{i}]xfade=fade:duration={F}:offset={t:.3f}[x{i}];'; p=f'x{i}'
for i,(a,b,_,_) in enumerate(caps):
    cmd+=['-i',f'{W}/c{i}.png']; fc+=f"[{p}][{n+1+i}:v]overlay=0:0:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[o{i}];"; p=f'o{i}'
cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']; fc+=f'[{p}]format=yuv420p[v]'
sp.check_call(cmd+['-filter_complex',fc,'-map','[v]','-map',f'{n+1+len(caps)}:a','-t',f'{TOT:.3f}','-c:v','libx264','-preset','medium','-crf','19','-maxrate','14M','-bufsize','28M','-c:a','aac','-b:a','96k','-movflags','+faststart',f"{OUT}-{'4x5' if R45 else '9x16'}.mp4"])
print(TOT)
