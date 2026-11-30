# python3 -I dem.py <tiles dir> <out dir>  -> dem.npy (3 arc-second grid, lat 29..34, lon 34..36)
import sys,gzip,numpy as np
src,out=sys.argv[1],sys.argv[2]
LATS=[33,32,31,30,29]; LONS=[34,35]; N=1200
g=np.zeros((len(LATS)*N,len(LONS)*N),np.float32)
for i,la in enumerate(LATS):
    for j,lo in enumerate(LONS):
        a=np.frombuffer(gzip.open(f'{src}/N{la}E{lo:03d}.hgt.gz').read(),'>i2').reshape(3601,3601)[:3600,:3600].astype(np.float32)
        a[a<-12000]=np.nan
        g[i*N:(i+1)*N,j*N:(j+1)*N]=np.nanmean(a.reshape(N,3,N,3),axis=(1,3))
print(g.shape,np.isnan(g).sum(),np.nanmin(g),np.nanmax(g))
np.save(out+'/dem.npy',g)
