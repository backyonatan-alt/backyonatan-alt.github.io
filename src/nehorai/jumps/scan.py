"""Finds names whose yearly count jumps or falls far beyond a normal fashion curve. python3 src/nehorai/jumps/scan.py"""
import json, os, math
H=os.path.dirname(os.path.abspath(__file__))
D=json.load(open(os.path.join(H,'..','names.json')))
Y0=D['from']; T={}
for n,rs in D['n'].items():
    for r in rs:
        for i,v in enumerate(r[7]): T[(r[0],i)]=T.get((r[0],i),0)+max(v,0)
up,dn=[],[]
for n,rs in D['n'].items():
    for r in rs:
        g=r[0]; v=[2.5 if x<0 else x for x in r[7]]
        # correct for the size of the birth cohort
        for i in range(3,len(v)):
            b=sum(v[i-3:i])/3*T[g,i]/(sum(T[g,k] for k in range(i-3,i))/3)
            big=60 if g<2 else 30
            z=(v[i]-b)/math.sqrt(b+4)
            if v[i]-b>=big*.6 and v[i]>=2.2*b and v[i]>=1.8*v[i-1]: up.append((z,g,n,Y0+i,r[7][max(0,i-4):i+7]))
            if b>=big and v[i]<=.55*b and v[i]<=.62*v[i-1]: dn.append(((b-v[i])/math.sqrt(b+4),g,n,Y0+i,r[7][max(0,i-4):i+7]))
for t,L,k in(('UP',up,170),('DOWN',dn,70)):
    L.sort(reverse=True); print(t,len(L))
    for z,g,n,y,s in L[:k]: print(f'{z:.0f} {D["g"][g]} {n} {y}: {s}')
