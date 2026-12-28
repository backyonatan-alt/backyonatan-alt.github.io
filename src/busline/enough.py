# How many days make a fair number? Reads data.json. For lines with 8+ days: draw k random days many times and see how far the k-day average lands from the all-days one.
import json,random,statistics as st
R=[r for r in json.load(open('data.json')) if r['days']>=8]; random.seed(1)
print(len(R),'line directions with 8+ days; day to day spread (sd), median',round(st.median(st.stdev(r['byday']) for r in R),1),'max',round(max(st.stdev(r['byday']) for r in R),1))
for k in (1,2,3,5,8,10):
    # standard error of a k-day average, from the day to day spread (days treated as independent)
    e=[1.96*st.stdev(r['byday'])/k**.5 for r in R]
    print(k,'days: 95% range is ±',round(st.median(e),1),'points for the middle line, ±',round(max(e),1),'for the worst')
A=json.load(open('data.json'))
for lo,hi in ((0,8),(8,10),(10,12.5),(12.5,15.5),(15.5,20),(20,99)):
    q=[r for r in A if lo<=r['gap']<hi]
    if q: print(f'a bus every {lo} to {hi} min:',len(q),'directions, pairs',min(r['avg'] for r in q),'to',max(r['avg'] for r in q),'median',st.median(r['avg'] for r in q))
