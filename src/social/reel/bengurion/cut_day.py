"""Day replay reel (Tue 29 Dec 2026): his Mac's replay and rotation clips, captions, no voice.
usage: python3 cut_day.py <clips dir> <work dir> <out prefix> [45]"""
import subprocess as sp, sys, os, json
S,W,OUT=sys.argv[1:4]; R45=len(sys.argv)>4
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(W,'45' if R45 else '916'); os.makedirs(W,exist_ok=True)
H=1350 if R45 else 1920; F=0.2; ENDL=2.8
crop='crop=1080:1350:0:280,' if R45 else ''
# clip, start, length on screen, speed, zoom (1 = full frame, x and y of the crop's middle), captions [(from, text, high)]
SH=[('replay-day',2.0,3.4,1.9,None,[(0,'כ-6,200 אוטובוסים ורכבות.<br>יום אחד בגוש דן',0)]),
('replay-towers',1.0,4.2,3.2,None,[(0,'עומס הבוקר: עמוד גבוה,<br>יותר אוטובוסים ורכבות',0)]),
('replay-close',0.9,5.0,1.75,None,[(0,'אפשר לצלול<br>עד לרחוב שלכם',0)]),
('rotate-tlv',1.0,4.6,2.1,None,[(0,'והמפה גם מסתובבת',0)]),
('replay-day',61,5.2,7,None,[(0,'וכשמחשיך,<br>העיר נדלקת',0)])]
caps=[];t=0
for _,_,l,_,_,cs in SH:
    for j,(a,x,h) in enumerate(cs): caps.append((t+a,t+(cs[j+1][0] if j+1<len(cs) else l),x,h))
    t+=l
TOT=t+ENDL
json.dump({f'c{i}':[c[2],'',c[3]] for i,c in enumerate(caps)},open(W+'/tx.json','w'))
sp.check_call(['node',HERE+'/overlays-play.js',W]+(['45'] if R45 else []),env={**os.environ,'TXJSON':W+'/tx.json','ENDCARD':'מה קורה ברחוב שלכם<br>ב-8 בבוקר?'})
cmd=['ffmpeg','-v','error','-y']; fc=''; E='setsar=1,fps=30,format=yuv420p,settb=1/30'
for i,(f,s,l,v,z,_) in enumerate(SH):
    cmd+=['-ss',str(s),'-t',str((l+F)*v+.1),'-i',f'{S}/{f}.mp4']; k=''
    if z:
        w,h=int(1080/z[0]/2)*2,int(1920/z[0]/2)*2; k=f'crop={w}:{h}:{max(0,min(1080-w,int(1080*z[1]-w/2)))}:{max(0,min(1920-h,int(1920*z[2]-h/2)))},scale=1080:1920:flags=lanczos,'
    fc+=f'[{i}:v]{k}{crop}setpts=(PTS-STARTPTS)/{v},{E},trim=0:{l+F:.3f}[s{i}];'
n=len(SH); cmd+=['-loop','1','-t',str(ENDL+F),'-i',W+'/end.png']; fc+=f'[{n}:v]{E}[s{n}];'
t=0;p='s0'
for i in range(1,n+1):
    t+=SH[i-1][2]; fc+=f'[{p}][s{i}]xfade=fade:duration={F}:offset={t:.3f}[x{i}];'; p=f'x{i}'
for i,(a,b,_,_) in enumerate(caps):
    cmd+=['-i',f'{W}/c{i}.png']; fc+=f"[{p}][{n+1+i}:v]overlay=0:0:enable='gte(t,{a:.3f})*lt(t,{b:.3f})'[o{i}];"; p=f'o{i}'
cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']; fc+=f'[{p}]format=yuv420p[v]'
sp.check_call(cmd+['-filter_complex',fc,'-map','[v]','-map',f'{n+1+len(caps)}:a','-t',f'{TOT:.3f}','-c:v','libx264','-preset','medium','-crf','19','-maxrate','14M','-bufsize','28M','-c:a','aac','-b:a','96k','-movflags','+faststart',f"{OUT}-{'4x5' if R45 else '9x16'}.mp4"])
print(TOT)
