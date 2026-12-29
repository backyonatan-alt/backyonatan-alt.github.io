import pandas as pd,numpy as np,json,statsmodels.formula.api as smf
L=pd.read_json('/tmp/w/bl/lines.json');M=[11685,11689,11693,11695,34095,32346,32348,29919]
L['met']=L.ref.isin(M)*1;L['lg']=np.log(L.gap);L['lk']=np.log(L.km);L['spd']=L.stops/L.km
W=L.groupby('g').agg(num=('num','first'),city=('city','first'),avg=('avg','mean'),gap=('gap','mean'),km=('km','mean'),spd=('spd','mean'),lane=('lane','mean'),met=('met','max'),n=('ref','size')).reset_index();W['lg']=np.log(W.gap);W['lk']=np.log(W.km)
for g in(11,12,15):
    N=W[(W.met==0)&(W.gap<=g)]
    for f in('avg~lg','avg~lg+I(lg**2)+lk'):
        m=smf.ols(f,N).fit();Z=W[W.met==1].copy();Z['pred']=m.predict(Z).round(1);print(g,f,len(N),[(a,round(b,1),c) for a,b,c in zip(Z.num,Z.avg,Z.pred)],'mean',round(Z.avg.mean(),1),round(Z.pred.mean(),1),'resid sd',round(m.resid.std(),1))
    F=W[W.gap<=g];
    for f in('avg~met+lg+I(lg**2)+lk','avg~met+lg'):
        m=smf.ols(f,F).fit(cov_type='HC3');print('  met effect %.1f  %.1f..%.1f p=%.3f'%(m.params.met,*m.conf_int().loc['met'],m.pvalues.met))
print(W[W.gap<=9][['num','city','met','avg','gap','lane','km']].sort_values('gap').round(2).to_string())
# permutation-free check: median of the same-frequency neighbours per Metronit line
for _,z in W[W.met==1].iterrows():
    p=W[(W.met==0)&(abs(W.gap/z.gap-1)<.12)];print(z.num,round(z.avg,1),'neighbours',len(p),'mean',round(p.avg.mean(),1),'range',p.avg.min().round(1),p.avg.max().round(1),'below it',int((p.avg<z.avg).sum()))
