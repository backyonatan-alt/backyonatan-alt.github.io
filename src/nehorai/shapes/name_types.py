"""Sorts names into shape types by plain rules on q = 5-year average share of births, as a part of the name's own peak."""
import sys
from feat import load, Y, np
ORDER=('always','back','old','flash','hill','now')
def kind(f,keep=.25,half=.5,hi=.8,old=1960,fast=15):
    if f['second']>=half and f['dip']<=half: return 'back'  # fell to half or less between two highs
    if f['mn']>=keep: return 'always'                       # never under a quarter of its peak
    if f['end']>=hi: return 'now'                           # 2022-24 at 80%+ of its peak
    if f['peak']<=old: return 'old'                         # peaked by 1960, never came back
    return 'flash' if f['run']<=fast else 'hill'            # one wave, by years spent above half its peak
def mid(f):
    c=f['c'].cumsum()/f['c'].sum(); return Y[(c>=.25).argmax()],Y[(c>=.75).argmax()]
if __name__=='__main__':
    F=load(); tot=sum(f['N'] for f in F)
    for f in F: f['k']=kind(f); f['iq']=mid(f)
    for k in ORDER:
        G=sorted([f for f in F if f['k']==k],key=lambda f:-f['N'])
        print('\n##',k,len(G),'names',sum(f['N'] for f in G),'people %.0f%%'%(100*sum(f['N'] for f in G)/tot),'boys',sum(f['g'] for f in G),
          'median yrs between quartiles',np.median([f['iq'][1]-f['iq'][0] for f in G]),'2024 births',int(sum(f['c'][-1] for f in G)))
        print(' '.join(('' if f['g'] else '*')+f['n'] for f in G[:60]))
    base=[f['k'] for f in F]
    for kw in(dict(keep=.25),dict(keep=.35),dict(half=.45),dict(half=.55),dict(hi=.75),dict(hi=.85),dict(old=1955),dict(old=1965),dict(fast=13),dict(fast=17)):
        print(kw,'names that change type: %.0f%%'%(100*np.mean([kind(f,**kw)!=b for f,b in zip(F,base)])))
    for n in 'דוד שלמה איתן עומרי עמרי נהוראי נועה יעל מיכל'.split():
        print(n,[(f['k'],f['peak'],tuple(map(int,f['iq'])),round(f['mn'],2),round(f['end'],2)) for f in F if f['n']==n])
