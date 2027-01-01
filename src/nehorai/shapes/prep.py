"""Writes data.json for the page: every Jewish name with 20+ people, a type for those with 1,000+,
and the group figures (the 659 names with 2,000+). python3 prep.py"""
import json, os
from name_types import *
from feat import D
H=os.path.dirname(os.path.abspath(__file__)); BIG,MIN=2000,1000
A62='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
enc=lambda q:''.join(A62[x//62]+A62[x%62] for x in (round(float(v)*3843) for v in q))   # two characters a year
# names carried mostly by people born abroad (picked by hand): the curve shows immigration, not fashion
ABROAD=set('''אלכסנדר אירינה בוריס ולדימיר טטיאנה סופיה לאוניד יורי ויקטור גלינה תמרה אלברט נינה גריגורי יבגניה מרגריטה אלנה לודמילה ליודמילה ליזה לילי ליליה פולינה קלרה ראיסה רוזה ריטה
אנטולי ארקדי יפים סמיון אולגה סבטלנה נטליה אנה ילנה מרינה ויקטוריה אינה אלינה אלכסנדרה אנסטסיה דיאנה יאנה יוליה יקטרינה לריסה אלכס אלכסיי אנדריי גנאדי דמיטרי ודים ויאצ'סלב ויטלי ולדיסלב ולרי יבגני
מקסים סטניסלב סרגיי פבל רומן איגור מריה יאן אדוארד דניס ולנטינה ורה זויה זינאידה לובוב ליובוב לידיה נדז'דה סוניה רימה ניקולאי אוקסנה אינסה ולריה ורוניקה ז'אנה מילנה מריאנה סופי סטלה קרינה ארטיום ארתור קונסטנטין רוסלן אנדרי פליקס פיליפ אנטון יליזבטה פסיה קים אלן בלה רגינה סוזן'''.split())
def alt(f,k):  # which type a small move of the thresholds gives, if any
    for kw in(dict(hi=.77),dict(hi=.83),dict(keep=.22),dict(keep=.28),dict(half=.46),dict(half=.54),dict(fast=14),dict(fast=16),dict(old=1958),dict(old=1962)):
        o=kind(f,**kw)
        if o!=k: return o
F=load(MIN); names={}
for f in F:
    k=kind(f); a,b=mid(f); o=alt(f,k)
    names.setdefault(f['n'],{})[f['g']]=[f['N'],ORDER.index(k),f['peak'],int(a),int(b),f['run'],round(100*float(f['q'][-1])),ORDER.index(o) if o else -1,int(f['n'] in ABROAD),enc(f['q'])]
for n,v in D['n'].items():
    for r in v:
        if r[0]<2 and r[0] not in names.get(n,{}): names.setdefault(n,{})[r[0]]=[r[1]]
B=[f for f in F if f['N']>=BIG]; tot=sum(f['N'] for f in B)
for f in B: f['k']=kind(f); a,b=mid(f); f['iq']=int(b-a)
def pack(G):  # circles sized by people, biggest in the middle, each at the first free spot on a tight spiral
    X=np.zeros(0);Y_=X.copy();Rr=X.copy();out=[]
    t=np.sqrt(np.arange(0,160000)); R=t*12; A=t*3.5449   # even spiral, one candidate about every 21 units
    for i,f in enumerate(sorted(G,key=lambda f:-f['N'])):
        r=f['N']**.5+4; px,py=R*np.cos(A+i),R*np.sin(A+i)
        for s in range(0,len(t),4000):
            q=slice(s,s+4000); ok=((px[q,None]-X)**2+(py[q,None]-Y_)**2>=(Rr+r)**2).all(1)
            if ok.any(): j=s+int(ok.argmax()); break
        X=np.append(X,px[j]);Y_=np.append(Y_,py[j]);Rr=np.append(Rr,r); out.append([f['n'],f['g'],f['N'],round(float(px[j])),round(float(py[j]))])
    return out
groups=[]
for k in ORDER:
    G=[f for f in B if f['k']==k]
    groups.append(dict(pack=pack(G),k=k,n=len(G),share=round(100*sum(f['N'] for f in G)/tot),span=float(np.median([f['iq'] for f in G])),
      sex=[round(100*sum(f['N'] for f in G if f['g']==g)/sum(f['N'] for f in B if f['g']==g),1) for g in(0,1)],
      lines=[enc(f['q']) for f in sorted(G,key=lambda f:-f['N'])[:60]]))
T=[sum(max(r[7][i],0) for v in D['n'].values() for r in v if r[0]<2) for i in range(76)]
kept=[round(100*sum(f['c'][i] for f in B if f['k']=='always')/T[i],2) for i in range(76)]
# every type as a share of that year's births (3-year average); the rest are names under 2,000 people
def sm(v): return [sum(v[max(0,i-1):i+2])/len(v[max(0,i-1):i+2]) for i in range(76)]
TS=sm(T); byyear=[[round(100*x/t,1) for x,t in zip(sm([float(sum(f['c'][i] for f in B if f['k']==k)) for i in range(76)]),TS)] for k in ORDER]
W=[f for f in B if f['start']<.2 and 1959<=f['peak']<=2012]
def up(f):
    i=p=f['peak']-1949
    while i>0 and f['q'][i]>.2: i-=1
    return p-i
r=np.array([up(f) for f in W]); t=np.percentile(r,[33.3,66.7]); speed=[]
for m in(r<=t[0],r>t[1]):
    S=[f for f,x in zip(W,m) if x]; line=[]
    for d in range(-20,21):
        v=[f['q'][f['peak']-1949+d] for f in S if 0<=f['peak']-1949+d<76]; line.append(round(float(np.median(v)),3) if len(v)>=.8*len(S) else None)
    speed.append(dict(n=len(S),rise=float(np.median(r[m])),line=line))
json.dump(dict(byyear=byyear,names=names,groups=groups,kept=kept,speed=speed,nspeed=len(W),nbig=len(B)),open(os.path.join(H,'data.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(names),os.path.getsize(os.path.join(H,'data.json'))//1024,'KB'); print([(g['k'],g['n'],g['share'],g['span'],g['sex']) for g in groups]); print(kept[1],min(kept),1949+kept.index(min(kept)),kept[26],kept[-1]); print([(s['n'],s['rise'],s['line'][15:31]) for s in speed])
print('borderline',sum(v[7]>=0 for n in names.values() for v in n.values() if len(v)>1),'of',len(F))
for n in 'איתן יונתן נעמי קרן דוד רות מזל לביא עומרי שרה יובל'.split(): print(n,{g:v[:9] for g,v in names[n].items()})
