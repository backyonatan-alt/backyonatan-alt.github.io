"""Second pass, Jewish boys and girls: (1) small names that appear from almost nothing, (2) common names with a one-year bump, (3) 2024 against 2020-22."""
import json, os, math
H=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(os.path.join(H,'..','names.json'))); Y0=D['from']; T={}
R=[(n,r[0],[2.5 if x<0 else x for x in r[7]],r[7]) for n,rs in D['n'].items() for r in rs if r[0]<2]
for n,g,v,_ in R:
    for i,x in enumerate(v): T[g,i]=T.get((g,i),0)+x
a,b,c,d=[],[],[],[]
for n,g,v,s in R:
    for i in range(3,len(v)):
        m=sum(v[i-3:i])/3*T[g,i]/(sum(T[g,k] for k in range(i-3,i))/3)
        z=(v[i]-m)/math.sqrt(m+4); w=(round(z,1),'fm'[g],n,Y0+i,s[max(0,i-4):i+5])
        if 15<=v[i]<75 and v[i]>=3*m and v[i]>=2*v[i-1]: a.append(w)
        if m>=60 and 1.2*m<=v[i]<2.3*m and v[i]>=1.15*v[i-1] and i+3<len(v)+1 and i+1<len(v) and v[i+1]<v[i] and (i+2>=len(v) or v[i+2]<v[i]): b.append(w)
    i=len(v)-1; m=sum(v[i-4:i-1])/3
    z=(v[i]-m)/math.sqrt(m+4); w=(round(z,1),'fm'[g],n,s[i-6:])
    if v[i]>=12 and v[i]>=1.7*v[i-1] and z>2.5: c.append(w)
    if m>25 and v[i]<=.65*v[i-1]: d.append(w)
for t,L,k in(('SMALL',a,130),('BUMP',b,110),('2024 UP',c,60)):
    print(t,len(L)); [print(*x) for x in sorted(L,reverse=True)[:k]]
print('2024 DOWN'); [print(*x) for x in sorted(d)[:25]]
