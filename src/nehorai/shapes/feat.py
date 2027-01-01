"""Shape features for every big Jewish first name, from share of births (src/nehorai/names.json)."""
import json, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(os.path.join(H,'..','names.json')))
Y=np.arange(1949,2025)
def smooth(v,w=5):
    k=np.ones(w); return np.convolve(v,k,'same')/np.convolve(np.ones(len(v)),k,'same')
def load(minp=2000,groups=(0,1)):
    out=[]
    for g in groups:
        tot=np.array([sum(max(r[7][i],0) for v in D['n'].values() for r in v if r[0]==g) for i in range(76)],float)
        for n,v in D['n'].items():
            for r in v:
                if r[0]!=g or r[1]<minp: continue
                c=np.array([max(x,0) for x in r[7]],float)
                s=smooth(c/tot*1000)           # per 1,000 births of that sex
                p=int(s.argmax()); q=s/s[p]
                above=q>=.5
                a=p
                while a>0 and above[a-1]: a-=1
                b=p
                while b<75 and above[b+1]: b+=1
                # valley: deepest drop between two highs -> second wave size
                val=0;vy=None;py2=None
                for i in range(1,75):
                    L,R=q[:i].max(),q[i+1:].max(); m=min(L,R)
                    if m-q[i]>val: val=m-q[i];vy=i;rat=q[i]/m;small=m
                out.append(dict(n=n,g=g,N=r[1],c=c,s=s,q=q,peak=int(Y[p]),pk=s[p],years50=int(above.sum()),run=b-a+1,start=q[0],end=q[-1],mn=q.min(),mean=q.mean(),
                    dip=(rat if val else 1),second=(small if val else 0),vy=(int(Y[vy]) if vy else None),val=val))
    return out
