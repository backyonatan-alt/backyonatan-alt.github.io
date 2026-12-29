import pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings;warnings.filterwarnings('ignore')
L=pd.read_json('bl/lines.json');L['lg']=np.log(L.gap);L['lk']=np.log(L.km);L['spd']=L.stops/L.km;b='+lg+I(lg**2)+lk+spd'
L['cc']=np.where(L.city.map(L.city.value_counts())>=15,L.city,'other')
def go(F,f,t):
    m=smf.ols(f,F).fit(cov_type='cluster',cov_kwds={'groups':F.g.astype('category').cat.codes});print('%-34s n=%d %.2f pp per +10  %.2f..%.2f p=%.3f'%(t,len(F),m.params.lane/10,*(m.conf_int().loc['lane']/10),m.pvalues.lane))
for g in(10,12,15):
    F=L[L.gap<=g];go(F,'avg~lane'+b,f'<={g} all');N=F[F.lane<.75];go(N,'avg~lane'+b,f'<={g} no Metronit');go(N,'avg~lane'+b+'+C(cc)',f'<={g} no Metronit, city');go(N,'avg~lane+lg+I(lg**2)',f'<={g} no Metronit, only frequency')
    T=N[N.city.isin(['Tel Aviv','Holon','Bat Yam','Ramat Gan','Petah Tikva','Bnei Brak','Givatayim','Rishon Lezion','Rishon LeZion'])];go(T,'avg~lane'+b,f'<={g} Gush Dan only')
# matched: lane-rich line against lane-poor lines of the same frequency (10%) and length (30%)
F=L[(L.gap<=15)&(L.lane<.75)];H=F[F.lane>=.3];P=F[F.lane<=.05];d=[]
for _,h in H.iterrows():
    p=P[(abs(P.gap/h.gap-1)<.1)&(abs(P.km/h.km-1)<.3)]
    if len(p)>=2: d.append((h.g,h.avg,p.avg.mean()))
d=pd.DataFrame(d,columns=['g','h','p']).groupby('g').mean();print('matched lines',len(d),d.mean().round(2).to_dict());x=(d.h-d.p).values;r=np.random.default_rng(0);print(np.percentile([r.choice(x,len(x)).mean() for _ in range(3000)],[2.5,97.5]).round(2))
