# python3 -I check_hydrorivers.py <work dir> <HydroRIVERS .shp>
# How far are HydroRIVERS reaches from the streams computed here, and do they agree on where the water ends?
import sys,numpy as np,shapefile
from scipy import ndimage as ndi
W=sys.argv[1]; area=np.load(W+'/area.npy'); rcv=np.load(W+'/rcv.npy'); dest=np.load(W+'/dest.npy'); H,Wd=dest.shape
dist=ndi.distance_transform_edt(~((area>=4)&(rcv>=0)).reshape(H,Wd))*92.66
sf=shapefile.Reader(sys.argv[2]); f=[x[0] for x in sf.fields[1:]]; print(f)
box=(34.25,29.5,35.9,33.3); res={}; n=0
for sr in sf.iterShapeRecords(bbox=box):
    rec=dict(zip(f,sr.record)); up=rec['UPLAND_SKM']
    if up<20: continue
    b='20-100' if up<100 else '100-1000' if up<1000 else '1000+'
    for x,y in sr.shape.points:
        if not(box[0]<x<box[2] and box[1]<y<box[3]): continue
        r,c=int((34-y)*1200),int((x-34)*1200)
        if rcv[r*Wd+c]<0: continue
        res.setdefault(b,[]).append(dist[r,c]); n+=1
for b,v in res.items():
    v=np.array(v); print(b,'vertices',len(v),'median m',round(float(np.median(v))),'within 500 m',round(float((v<500).mean()),2),'within 1 km',round(float((v<1000).mean()),2))
