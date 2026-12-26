"""Ben Gurion reel 2 (Thu 24 Dec 2026): cuts his recordings to his voice memo.
23 Dec: "in real time" dropped from line 2 (buses run a few minutes late): 8.56-9.18 s cut out of the memo first,
ffmpeg -i reel2-22dec.m4a -filter_complex "[0]atrim=0:8.56,afade=t=out:st=8.535:d=0.025[a];[0]atrim=9.18,asetpts=PTS-STARTPTS,afade=t=in:d=0.02[b];[a][b]concat=v=0:a=1" reel2-23dec-cut.m4a
usage: python3 cut_reel2.py <voice.m4a> <work dir> <out prefix> [45]"""
import subprocess as sp, sys, os, json
V,W,OUT=sys.argv[1:4]; R45=len(sys.argv)>4
R='/mnt/project-files/social/bengurion/'; HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(W,'45' if R45 else '916'); os.makedirs(W,exist_ok=True)
H=1350 if R45 else 1920; CUT=0.2; F=0.3; END=21.68; TOT=24.2
lo='592:740:0:285' if R45 else '562:1000:15:158'; hi='1180:1475:0:570' if R45 else '1124:2000:28:316'
A,B,D,T=(R+x for x in('raw3/a-1855.mp4','raw3/b-1856.mp4','raw3/d-1901-waves.mp4','raw2/r1-1845-ayalon-train.mov'))
# source, start, length, crop
SH=[(B,3.2,7.2,hi),(A,6.9,1.53,lo),(T,46.8,2.7,'635:794:50:0' if R45 else '446:794:150:0'),(A,0.3,4.15,lo),(A,14.3,2.0,lo),(D,2.8,1.7,hi),(A,11.0,2.4,lo)]
# captions timed to the memo with its first 0.2 s cut
C=[(0,5.0,'בניתי את נתב״ג ואת כל גוש דן<br>כמודל תלת ממדי. והוא חי'),(5.0,8.73,'המטוסים, הרכבות והאוטובוסים:<br>אמיתיים'),(8.73,11.43,'הרכבת עוברת את הפקק באיילון'),(11.43,15.58,'המפה מגיעה מהרצליה וכפר סבא<br>עד ראשון ולוד'),(15.58,19.28,'חופים, מרינות,<br>וגלים לפי תחזית הים'),(19.28,END,'חפשו את הרחוב שלכם')]
json.dump({'c%d'%i:[c[2]] for i,c in enumerate(C)},open(W+'/tx.json','w'))
sp.check_call(['node',HERE+'/overlays-reel2.js',W]+(['45'] if R45 else []),env={**os.environ,'TXJSON':W+'/tx.json'})
cmd=['ffmpeg','-v','error','-y']; fc=''
for i,(f,s,l,c) in enumerate(SH):
    cmd+=['-ss',str(s),'-t',str(l+F),'-i',f]; fc+=f'[{i}:v]crop={c},scale=1080:{H},setsar=1,fps=30,format=yuv420p,settb=1/30,setpts=PTS-STARTPTS[s{i}];'
n=len(SH); cmd+=['-loop','1','-t',str(TOT-END+F),'-i',W+'/end.png']; fc+=f'[{n}:v]scale=1080:{H},setsar=1,fps=30,format=yuv420p,settb=1/30[s{n}];'
t=0;p='s0'
for i in range(1,n+1):
    t+=SH[i-1][2]; fc+=f'[{p}][s{i}]xfade=fade:duration={F}:offset={t:.3f}[x{i}];'; p=f'x{i}'
for i,(a,b,_) in enumerate(C):
    cmd+=['-i',f'{W}/c{i}.png']; fc+=f"[{p}][{n+1+i}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[o{i}];"; p=f'o{i}'
k=n+1+len(C); cmd+=['-ss',str(CUT),'-i',V]; fc+=f'[{p}]format=yuv420p[v];[{k}:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad[a]'
sp.check_call(cmd+['-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(TOT),'-c:v','libx264','-crf','19','-c:a','aac','-ar','48000','-b:a','160k','-movflags','+faststart',f"{OUT}-{'4x5' if R45 else '9x16'}.mp4"])
