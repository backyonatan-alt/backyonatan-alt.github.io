# Today's road through Wadi Milek, from OpenStreetMap (official API map calls, read 9 Dec 2026 in the browser on Yonatan's Mac).
# Route 67 "Wadi Milek" from the coast to the Highway 6 interchange, then Highway 6 on to Yokneam. One carriageway, thinned to 300 m.
# Values are lon*1e5-3490000, lat*1e5-3250000. Hash checks the typing. Run: python3 data/roads_today.py <out dir>
import json,sys,os
R67="3051,8766 3368,8813 3728,9034 4053,9208 4408,9281 4722,9219 5157,9149 5428,8870 5679,8634 6303,8419 6674,8308 7029,8209 7415,8231 7993,8644 8311,8899 8632,9019 8976,8997 9360,9076 9825,9281 10150,9568 10378,9761 10779,9954 11075,10074 11668,10242 12133,10363 12448,10421 12845,10469 13238,10740 13476,10947 13787,11040 14111,10988"
M6="14761,10924 14968,11238 15125,11487 15349,11742 15675,12077 15996,12515 16188,12749 16326,13097 16411,13361 16520,13670 16764,13959 17146,14079 17552,14178 17857,14325 18073,14536 18264,14766 18540,14985 18826,15130 19241,15257 19574,15412 19890,15598 20121,15802 20253,16080 20251,16381 20149,16703 20137,16988 20238,17246 20430,17482 20582,17721 20635,18004 20588,18333 20569,18427"
def dec(s,h,n):
    p=[[int(a)+3490000,int(b)+3250000] for a,b in (q.split(',') for q in s.split())];x=7
    for q in p:
        for v in q:x=(x*31+v)%999983
    assert x==h and len(p)==n,(x,len(p));return [c for q in p for c in (q[0]/1e5,q[1]/1e5)]
out=[{"pass":"milek","name":"Route 67 (Wadi Milek)","src":"OpenStreetMap","ll":dec(R67,954508,31)},{"pass":"milek","name":"Highway 6 to Yokneam","src":"OpenStreetMap","ll":dec(M6,25478,32)}]
# The other passes (read 10 Dec 2026, same API, same browser): every way with the route's ref inside a corridor, averaged in 300 m steps
# along a hand-typed guide line, so the two carriageways become one line. roads_today_raw.txt: pass|points|hash|lon*1e5-3490000,lat*1e5-3150000 ...
# Highway 1: refetched 13 Dec 2026 in 0.02 degree tiles, all answered; each 300 m step averages the nearest point of every ref 1 way within 250 m.
NAME={"ara":"Route 65 (Wadi Ara)","bridge":"Route 91 (Bnot Ya'akov Bridge)","tyre":"Route 4 to Rosh HaNikra","carmel":"Route 4 (old coastal road)","beitshean":"Route 71 to the Jordan","yarkon":"Route 444","jerusalem":"Highway 1 to Jerusalem"}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'roads_today_raw.txt')):
    k,n,h,s=l.strip().split('|');p=[[int(a)+3490000,int(b)+3150000] for a,b in (q.split(',') for q in s.split())];x=7
    for q in p:
        for v in q:x=(x*31+v)%999983
    assert x==int(h) and len(p)==int(n),k
    out.append({"pass":k,"name":NAME[k],"src":"OpenStreetMap","ll":[c for q in p for c in (q[0]/1e5,q[1]/1e5)]})
json.dump(out,open(os.path.join(sys.argv[1] if len(sys.argv)>1 else '.','roads_today.json'),'w'));print('ok',len(out))
