"""Base frames for the day reel. usage: base.py <frames dir> <H> <out dir>
Frames dir holds <clip><H>/%04d.jpg from ffmpeg (clips 1..4, filmed 30 Dec 2026). Writes out/%04d.jpg and out/t.json.
SEG is timed to his voice memo of 30 Dec 2026 (audio.sh), end time per scene in seconds."""
import numpy as np,sys,os,json
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
# scene, clip, ends at s, first frame, last frame, clock min at first, at last (None = the clip shows its own clock)
SEG=[('four',1,3.7,0,1,240,240),('wake',1,8.5,1,179,240,405),('switch',2,12.7,0,149,405,420),
('day',3,14.2,0,42,420,493.6),('peak',3,15.6,42,48,493.6,504.1),('day2',3,18.0,48,500,504.1,1296),('night',3,19.7,500,722,1296,1680),
('time',4,21.3,10,64,None,None),('area',4,23.2,64,150,None,None),('end',4,26.9,150,179,None,None)]
LAST={1:179,2:149,3:779,4:179}
def plan():
    J=[];n=0
    for s,c,e,a,b,m0,m1 in SEG:
        N=round(e*30)-n;st=n
        for i in range(N): J.append((n,s,c,a+(b-a)*i/N,a+(b-a)*(i+1)/N,None if m0 is None else m0+(m1-m0)*i/N));n+=1
    return J
def go(x):
    (n,s,c,f0,f1,m),D,H,O=x
    rd=lambda k:np.asarray(Image.open(f'{D}/{c}{H}/{min(int(k),LAST[c])+1:04d}.jpg').convert('RGB'),dtype=np.float32)
    if f1-f0>1.5:
        K=[rd(k) for k in range(int(f0),max(int(f0)+1,int(f1)))];im=np.mean(K,0)*.4+np.max(K,0)*.6
    else:
        k=int(f0);w=f0-k;im=rd(k)
        if w>.03: im=im*(1-w)+rd(k+1)*w
    im=Image.fromarray(np.clip(im,0,255).astype(np.uint8))
    if s=='four': # slow pull back, ends at full frame so the credits are in view
        W,HH=im.size;z=1+.22*(1-n/111)**1.4;w,h=W/z,HH/z;im=im.transform((W,HH),Image.EXTENT,((W-w)/2,(HH-h)*.42,(W+w)/2,(HH-h)*.42+h),Image.BICUBIC)
    im.save(f'{O}/{n:04d}.jpg',quality=95)
if __name__=='__main__':
    D,H,O=sys.argv[1:4];os.makedirs(O,exist_ok=True);J=plan()
    json.dump([dict(s=j[1],m=j[5]) for j in J],open(O+'/t.json','w'))
    with ProcessPoolExecutor(4) as e: list(e.map(go,[(j,D,H,O) for j in J],chunksize=8))
    print(len(J)/30)
