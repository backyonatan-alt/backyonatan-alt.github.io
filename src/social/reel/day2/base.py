"""Base frames for the day reel. usage: base.py <frames dir> <H> <out dir> [only,these,frames]
Frames dir holds <clip><H>/%04d.jpg from ffmpeg (clips 1..4, filmed 30 Dec 2026). Writes out/%04d.jpg and out/t.json.
Timed to his voice memo of 30 Dec 2026 (audio.sh). 1 Jan 2027: no hard cuts. Each clip has a smooth time curve
(KEY: seconds -> source frame), clips overlap in a soft dissolve, in-between frames are made with optical flow."""
import numpy as np,sys,os,json,cv2
from scipy.interpolate import PchipInterpolator as P
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1)
END=26.9;LAST={1:179,2:149,3:779,4:179}
KEY={1:P([0,3.75,4.4,6.3,7.9,9.2],[0,1,18,106,166,179]),
2:P([8.0,9.15,11.0,11.4,13.1,13.4],[24,36,76,94,148,149]),
3:P([13.0,14.3,15.0,15.7,18.1,19.7,20.6],[0,40,46,49,460,735,779]),
4:P([19.3,20.1,21.3,21.7,23.9,26.9],[12,22,57,69,136,179])}
# dissolves: from clip, to clip, start, end. 2 to 3 is the same picture, so it only needs a few frames
DIS=[(1,2,8.15,9.15),(2,3,12.95,13.15),(3,4,19.35,20.25)]
CLK={1:([0,1,179],[240,240,405]),2:([0,149],[405,420]),3:([0,779],[420,1680])}
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def mix(t):
    c=1
    for a,b,s,e in DIS:
        if t>=e: c=b
        elif t>=s: return [(a,1-ss((t-s)/(e-s))),(b,ss((t-s)/(e-s)))]
    return [(c,1)]
def clock(t):
    g=lambda c:float(np.interp(KEY[c](t),*CLK[c]))
    m=mix(t)
    if m[-1][0]==4: return g(3) if len(m)>1 else None
    return sum(g(c)*w for c,w in m)
DI=None
def rd(D,H,c,k): return cv2.imread(f'{D}/{c}{H}/{min(max(int(k),0),LAST[c])+1:04d}.jpg')
def flow(a,b):
    global DI
    if DI is None: DI=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    g=[cv2.cvtColor(cv2.resize(x,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(a,b)]
    return cv2.resize(DI.calc(*g,None),(a.shape[1],a.shape[0]))*2
def warp(im,F,s):
    h,w=im.shape[:2];x,y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    return cv2.remap(im,x-F[...,0]*s,y-F[...,1]*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def still(c,H): # parts that do not move with the map: the site's time panel and the credit
    m=np.zeros((H,1080),np.float32)
    if c==4: m[(1172 if H==1920 else 1034):(1414 if H==1920 else 1274),30:1050]=1
    m[H-76:,640:]=1
    return cv2.GaussianBlur(m,(0,0),4)[...,None]
def src(D,H,c,f,f1):
    f=min(max(f,0),LAST[c]);k=int(f);w=f-k
    if c in(1,3) or f1-f>1.9:
        if f1-f>1.5:
            K=np.stack([rd(D,H,c,j) for j in range(k,max(k+1,int(np.ceil(f1))))]).astype(np.float32);return K.mean(0)*.4+K.max(0)*.6
        a=rd(D,H,c,k).astype(np.float32);return a if w<.03 else a*(1-w)+rd(D,H,c,k+1).astype(np.float32)*w
    a=rd(D,H,c,k)
    if w<.03 or k>=LAST[c]: return a.astype(np.float32)
    b=rd(D,H,c,k+1);o=warp(a,flow(a,b),w)*(1-w)+warp(b,flow(b,a),1-w)*w
    m=still(c,H);return o*(1-m)+(b if w>.5 else a).astype(np.float32)*m
def go(x):
    n,D,H,O=x;t=n/30;im=0
    for c,w in mix(t):
        if w>0: im=im+w*src(D,H,c,float(KEY[c](t)),float(KEY[c](t+1/30)))
    im=np.clip(im,0,255).astype(np.uint8)
    if t<4.4: # slow pull back, eases out into the full frame so the credits are in view
        z=1+.2*(1-t/4.4)**2
        W,HH=1080,H;w,h=W/z,HH/z;x0=(W-w)/2;y0=(HH-h)*.42
        im=cv2.warpAffine(im,np.float32([[z,0,-x0*z],[0,z,-y0*z]]),(W,HH),flags=cv2.INTER_CUBIC)
    cv2.imwrite(f'{O}/{n:04d}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,95])
if __name__=='__main__':
    D,H,O=sys.argv[1],int(sys.argv[2]),sys.argv[3];os.makedirs(O,exist_ok=True);N=round(END*30)
    json.dump([clock(n/30) for n in range(N)],open(O+'/t.json','w'))
    fr=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
    with ProcessPoolExecutor(4) as e: list(e.map(go,[(n,D,H,O) for n in fr],chunksize=4))
