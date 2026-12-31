# fit.py <memo wav 48k mono> <voice out wav>: cut his voice memo of 31 Dec 2026 to the script, shorten the pauses, and write timing.json to match.
# SEG = one spoken phrase: start, end in the memo, pause before it in the reel, caption (None = still the caption before).
import wave,json,sys,os,numpy as np
SEG=[(1.38,5.17,.20,'ב-2002 נולדו פה<br>*21 בנות* בשם אגם'),(5.91,6.86,.40,'שנתיים אחרי, *824*'),(7.17,8.42,.28,None),(9.07,9.55,.50,'*מה קרה?*'),
(11.57,13.97,2.0,'התחילה ״אהבה מעבר לפינה״,<br>עם *אגם רודברג*'),
(15.54,16.11,.75,'אלירן. *169* ב-1983'),(16.77,19.43,.38,None),(20.39,22.58,.42,'*706* שנה אחרי'),(23.38,24.04,.50,'*מי אחראי?*'),
(25.58,26.33,2.0,'*שימי תבורי*'),(26.65,27.63,.32,'הוא שר על הבן שלו'),(27.83,29.28,.20,'ופתאום לכולם *היה אלירן*'),
(30.55,31.01,.75,'נועם. *1,273* ב-2007'),(31.48,33.84,.38,None),(35.03,35.81,.42,'*2,240* שנה אחרי'),(36.12,37.44,.31,None),(38.56,39.09,.50,'*מה קרה?*'),
(40.58,41.19,2.0,'*״הישרדות״*'),(41.90,43.32,.42,'נועם טור היה תקוע על אי'),(43.32,45.28,0,'ובארץ נולדו *עוד אלף נועמים*'),
(46.75,47.31,.75,'*ומאיה?*'),(47.61,49.47,.30,'פי חמישה בשלוש שנים,<br>בתחילת שנות השבעים'),(50.05,51.09,.38,None),(52.15,52.57,.55,'את זה *אתם* תגידו לי'),(52.84,53.82,.27,None)]
R=48000;w=wave.open(sys.argv[1]);x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
PRE,POST,F=.09,.16,int(.02*R)
starts=[];t=0
for a,b,g,c in SEG:t+=g;starts.append(t);t+=b-a
last=t;out=np.zeros(int((last+3.2)*R));room=x[int(14.15*R):int(14.75*R)]   # quiet part of the memo, laid under the joins
rm=np.concatenate([room,room[::-1]]);out+=np.resize(rm,len(out))
for (a,b,g,c),s in zip(SEG,starts):
    pre=0 if g==0 else min(PRE,g/2);nxt=[k for k in starts if k>s+.01];post=0 if any(abs(k-(s+b-a))<.001 for k in nxt) else POST
    if nxt and post:post=min(post,(nxt[0]-(s+b-a))/2)
    y=x[int((a-pre)*R):int((b+post)*R)];i=int((s-pre)*R);e=np.ones(len(y))
    if pre:e[:F]=np.linspace(0,1,F)
    if post:e[-F:]=np.linspace(1,0,F)
    out[i:i+len(y)]=out[i:i+len(y)]*(1-e)+y*e
out[int(last*R)+R//4:]*=np.linspace(1,0,len(out)-int(last*R)-R//4)
w=wave.open(sys.argv[2],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
st=[round(max(0,s-.1),2) for s in starts];end=round(last+.35,2);total=round(end+3,2)
ix=[i for i,s in enumerate(SEG) if s[3]];sc=[]
for n,i in enumerate(ix):
    e=st[ix[n+1]] if n+1<len(ix) else end
    if '?*' in SEG[i][3] and i in(3,8,16):e=round(st[i]+1.0,2)      # the question leaves, the clock ticks
    sc.append([0 if i==0 else st[i],e,SEG[i][3]])
T={'sc':sc,'agam':dict(a=0,grow=st[1],q=st[3],ans=round(st[4]-.1,2),out=st[5]),
'eliran':dict(a=st[5],grow=st[7],q=st[8],ans=round(st[9]-.1,2),song=st[10],all=st[11],out=st[12]),
'noam':dict(a=st[12],grow=st[14],q=st[16],ans=round(st[17]-.1,2),land=st[19],out=st[20]),
'maya':dict(a=st[20],grow=st[21],q=st[23],out=end),'end':end,'total':total}
json.dump(T,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timing.json'),'w'),ensure_ascii=False,indent=0)
print('total',total,{k:v for k,v in T.items() if k!='sc'})
