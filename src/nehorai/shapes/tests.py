"""Checks behind the research note: fast rise vs fast fall, old names returning, boys vs girls, towns."""
import os
from name_types import *
H=os.path.dirname(os.path.abspath(__file__))
def rank(a): return np.argsort(np.argsort(a))
F=load(); 
for f in F: f['k']=kind(f); a,b=mid(f); f['iq']=b-a
# 1. Berger & Le Mens 2009: names that start low, peak inside the data, >=10 years seen after the peak
W=[f for f in F if f['start']<.2 and 1959<=f['peak']<=2012]
def up(q,p):  # years from 20% of peak to peak
    i=p
    while i>0 and q[i]>.2: i-=1
    return p-i
rise=np.array([up(f['q'],f['peak']-1949) for f in W]); kept=np.array([f['q'][f['peak']-1949+10] for f in W])
vel=np.array([1-f['q'][f['peak']-1949-5] for f in W])   # share of the peak gained in the last 5 years
tot=np.array([f['N'] for f in W])
def rho(a,b): return np.corrcoef(rank(a),rank(b))[0,1]
rng=np.random.default_rng(0)
def ci(a,b): 
    v=[]
    for _ in range(2000): i=rng.integers(0,len(a),len(a)); v.append(np.corrcoef(a[i],b[i])[0,1])
    return np.percentile(v,[2.5,97.5]).round(2)
print('1. names',len(W)); print(' rise years vs share kept after 10y: rho %.2f'%rho(rise,kept),ci(rank(rise),rank(kept)))
print(' 5y velocity vs kept: rho %.2f'%rho(vel,kept),ci(rank(vel),rank(kept)),' velocity vs total people rho %.2f'%rho(vel,tot))
t=np.percentile(rise,[33.3,66.7]); print(' tercile cuts',t)
for n,m in(('fast',rise<=t[0]),('mid',(rise>t[0])&(rise<=t[1])),('slow',rise>t[1])): print(' ',n,m.sum(),'names, rise median',np.median(rise[m]),'kept median %.0f%%'%(100*np.median(kept[m])),'people median',int(np.median(tot[m])))
for g in(0,1):
    m=np.array([f['g']==g for f in W]); print('  sex',g,m.sum(),'rho %.2f'%rho(rise[m],kept[m]))
for lo,hi in((1959,1979),(1980,1995),(1996,2012)):
    m=np.array([lo<=f['peak']<=hi for f in W]); print('  peak',lo,hi,m.sum(),'rho %.2f'%rho(rise[m],kept[m]))
# 2. names that peaked by 1960: where are they now
O=[f for f in F if f['peak']<=1960 and f['q'][-1]<1]
r=[]
for f in O:
    q=f['q']; i=f['peak']-1949; j=i+int(q[i:].argmin()); r.append((q[-1]/max(q[j],1e-3),q[j],q[-1],f['n'],int(Y[j]),f['k']))
print('2. peaked by 1960:',len(r),'| now at 2x+ of low point and >=10%% of peak: %d'%sum(a>=2 and c>=.1 for a,b,c,*_ in r),'| back to half of peak:',sum(c>=.5 for a,b,c,*_ in r),'| under 10% today:',sum(c<.1 for a,b,c,*_ in r))
print('  ',[(x[3],round(x[1],2),round(x[2],2),x[4]) for x in sorted(r,reverse=True) if x[0]>=2 and x[2]>=.1])
# 3. boys vs girls
for g in(0,1):
    G=[f for f in F if f['g']==g]; print('3. sex',g,{k:'%d, %.0f%% people'%(sum(f['k']==k for f in G),100*sum(f['N'] for f in G if f['k']==k)/sum(f['N'] for f in G)) for k in ORDER},'median span',np.median([f['iq'] for f in G]))
# 4. towns
import openpyxl
wb=openpyxl.load_workbook(os.path.join(H,'..','data','cbs_391_2025_t4_boys_towns.xlsx'))
for ws in wb:
    for row in ws.iter_rows(values_only=True):
        v=[x for x in row if x is not None]
        if v: print('4.',v)
# 5. share of all Jewish births that the 51 "always" names take
from feat import D
for g in(0,1,None):
    o=[]
    for y in(1950,1960,1975,1990,2000,2010,2024):
        i=y-1949; t=sum(max(r[7][i],0) for v in D['n'].values() for r in v if (r[0]==g if g is not None else r[0]<2))
        o.append((y,round(100*sum(f['c'][i] for f in F if f['k']=='always' and (g is None or f['g']==g))/t,1)))
    print('5. always share, sex',g,o)
