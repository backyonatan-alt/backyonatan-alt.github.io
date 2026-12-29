import pandas as pd,numpy as np,statsmodels.formula.api as smf,warnings;warnings.filterwarnings('ignore')
L=pd.read_json('bl/lines.json');C=pd.read_json('bl/cells.json')
print(L[['full','lane','avg','gap','km']].describe().round(2).to_string())
print('share of all cells km with lane',C.lane.mean().round(3),'full',C.full.mean().round(3))
L['lg']=np.log(L.gap);L['lk']=np.log(L.km);L['spd']=L.stops/L.km
for g in(10,15,31):
    F=L[L.gap<=g];print('\n== lines gap<=',g,len(F),'raw spearman',F[['lane','avg']].corr('spearman').iloc[0,1].round(3),'gap~lane',F[['lane','gap']].corr('spearman').iloc[0,1].round(3))
    print(' avg pairs by lane band',F.groupby(pd.cut(F.lane,[-.01,.05,.15,.3,1])).agg(n=('avg','size'),avg=('avg','mean'),gap=('gap','mean'),km=('km','mean')).round(1).to_string())
    for f in('avg~lane','avg~lane+lg+I(lg**2)+lk+spd'):
        m=smf.ols(f,F).fit(cov_type='cluster',cov_kwds={'groups':F.g.astype('category').cat.codes});print(f,'lane effect per +10pp share: %.2f pp  CI %.2f..%.2f p=%.3f'%(m.params.lane/10,*(m.conf_int().loc['lane']/10),m.pvalues.lane))
# stretches
C['grid']=(C.x//1000).astype(int).astype(str)+'_'+(C.y//1000).astype(int).astype(str)
C['k']=np.where(C.lane>=.8,1,np.where(C.lane<=.05,0,np.nan));D=C.dropna(subset=['k']).copy();D['rel']=D.spr/D.med;D['dp']=100*(D.pout-D.pin);D['spd']=500/D.med*3.6
print('\ncells',len(D),D.k.value_counts().to_dict())
for g in(15,31):
    F=D[(D.gap<=g)];print('\n== cells gap<=',g);print(F.groupby('k')[['med','spr','late','rel','dp','hv','stops','pos','spd']].mean().round(2).to_string())
    F=F[F.groupby('ref').k.transform('nunique')==2]
    for y in('med','spr','late','rel','dp','hv'):
        z=F.dropna(subset=[y]).copy();X=pd.DataFrame({'k':z.k,'stops':z.stops,'pos':z.pos,'pos2':z.pos**2,'med':z.med if y in('spr','late') else 0});Y=z[y]
        wn=lambda v:v-v.groupby(z.ref).transform('mean')
        X=X.apply(wn);X=X.loc[:,X.abs().sum()>1e-6];import statsmodels.api as sm
        for nm,cols in(('no med',[c for c in X if c!='med']),('with med',list(X))):
            if nm=='with med' and 'med' not in X: continue
            m=sm.OLS(wn(Y),X[cols]).fit(cov_type='cluster',cov_kwds={'groups':z.grid.astype('category').cat.codes});print('%-5s %-8s same line FE: lane %.2f CI %.2f..%.2f p=%.3f (mean %.2f) n=%d'%(y,nm,m.params.k,*m.conf_int().loc['k'],m.pvalues.k,Y.mean(),len(z)))
D.to_pickle('bl/D.pkl')
# same road, two directions, same line
from scipy.spatial import cKDTree
rows=[]
for g,z in C.groupby('g'):
    rs=z.ref.unique()
    if len(rs)!=2: continue
    a,b=z[z.ref==rs[0]],z[z.ref==rs[1]];t=cKDTree(b[['x','y']]);d,i=t.query(a[['x','y']])
    for (_,p),dd,j in zip(a.iterrows(),d,i):
        q=b.iloc[j]
        if dd<120 and (p.dx*q.dx+p.dy*q.dy)<-.8*np.hypot(p.dx,p.dy)*np.hypot(q.dx,q.dy): 
            for u,v in((p,q),(q,p)):
                if u.lane>=.8 and v.lane<=.05: rows.append(dict(g=g,grid=u.x//500*1e6+u.y//500,gap=u.gap,med=u.med-v.med,spr=u.spr-v.spr,late=u.late-v.late,rel=u.spr/u.med-v.spr/v.med,dp=100*((u.pout-u.pin)-(v.pout-v.pin)),stops=u.stops-v.stops,pos=u.pos-v.pos,m0=v.med,s0=v.spr))
P=pd.DataFrame(rows);print('\nopposite direction pairs',len(P),'places',P.grid.nunique(),'lines',P.g.nunique(),P[['m0','s0']].mean().round(1).to_dict())
Q=P.groupby('grid').mean(numeric_only=True)
rng=np.random.default_rng(1)
for y in('med','spr','late','rel','dp','stops','pos'):
    v=Q[y].values;b=[rng.choice(v,len(v)).mean() for _ in range(2000)];print('%-5s lane minus no lane %.2f CI %.2f..%.2f'%(y,v.mean(),*np.percentile(b,[2.5,97.5])),'median %.2f'%np.median(v))
