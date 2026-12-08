# Makes the page photos from the HEIC originals (Downloads/Lego Mini Figure on Yonatan's Mac: first scan, ZOOM in, Switches made).
# Not in the repo: the originals (about 350 MB). Steps: 1) HEIC -> 1400px JPEG, 2) square crop around the figure
# (fixed size so every figure is the same scale; loose-parts photos get a wider crop), 3) 220px grid tiles, 520px big photos.
# Needs pillow-heif and scipy. The three steps were run as separate scripts; they are kept here as they ran.

# ---- step 1 ----
import pillow_heif,glob,os,sys
from PIL import Image, ImageOps
pillow_heif.register_heif_opener()
src="/mnt/user-data/uploads/Lego Mini Figure/"
out="/tmp/lego/full/"
for f in sorted(glob.glob(src+"*/*")):
    sub=f.split('/')[-2]
    n=os.path.basename(f)
    if n.endswith('.HEIC'): key=n[4:8]
    else:
        k=n.split('38')[-1].strip(' .jpeg()') or '0'; key='sw'+k
    im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    im.thumbnail((1400,1400))
    im.save(out+key+'.jpg',quality=85)
print(len(os.listdir(out)))

# ---- step 2 (crop2: figures) ----
# import numpy as np, glob, os, sys
# from PIL import Image
# from scipy import ndimage as nd
# out='/tmp/lego/crop/'; os.makedirs(out,exist_ok=True)
# fs=sys.argv[1:] or sorted(glob.glob('/tmp/lego/full/6*.jpg'))
# K=8
# for f in fs:
#     im=Image.open(f); W,H=im.size
#     s=im.resize((W//K,H//K)); a=np.asarray(s).astype(float)
#     bg=nd.median_filter(a,size=(21,21,1))
#     d=np.abs(a-bg).sum(2)
#     m=d>70
#     m=nd.binary_opening(m,iterations=1); m=nd.binary_closing(m,iterations=3); m=nd.binary_fill_holes(m)
#     lab,n=nd.label(m)
#     best=None;bs=0;cents={}
#     for i in range(1,n+1):
#         ys,xs=np.where(lab==i)
#         cents[i]=(xs.mean(),ys.mean(),len(xs),ys.min())
#         if ys.min()<2: continue   # glass / edge blobs
#         if len(xs)>bs: bs=len(xs);best=i
#     if best is None: cx,cy=W/2,H*0.6
#     else:
#         bx,by,_,_=cents[best]
#         pts=[(x,y,c) for i,(x,y,c,t) in cents.items() if t>=2 and c>bs*0.03 and abs(x-bx)<40/K*8 and abs(y-by)<50/K*8]
#         sx=sum(x*c for x,y,c in pts)/sum(c for x,y,c in pts); sy=sum(y*c for x,y,c in pts)/sum(c for x,y,c in pts)
#         cx,cy=sx*K,sy*K
#     side=int(0.46*H)
#     x0=int(min(max(cx-side/2,0),W-side)); y0=int(min(max(cy-side/2,0),H-side))
#     im.crop((x0,y0,x0+side,y0+side)).resize((600,600),Image.LANCZOS).save(out+os.path.basename(f),quality=82)

# ---- step 2b (crop3: loose parts and the swap photos) ----
# import numpy as np, sys, os
# from PIL import Image
# from scipy import ndimage as nd
# out='/tmp/lego/crop/'
# K=8
# for p in sys.argv[1:]:
#     f='/tmp/lego/full/%s.jpg'%p
#     im=Image.open(f); W,H=im.size
#     s=im.resize((W//K,H//K)); a=np.asarray(s).astype(float)
#     bg=nd.median_filter(a,size=(21,21,1)); d=np.abs(a-bg).sum(2)
#     m=nd.binary_opening(d>70,iterations=1); m=nd.binary_closing(m,iterations=3); m=nd.binary_fill_holes(m)
#     lab,n=nd.label(m); xs=[];ys=[]
#     for i in range(1,n+1):
#         yy,xx=np.where(lab==i)
#         if yy.min()<2 or len(xx)<40: continue
#         xs+= [xx.min(),xx.max()]; ys+=[yy.min(),yy.max()]
#     x0,x1,y0,y1=min(xs)*K,max(xs)*K,min(ys)*K,max(ys)*K
#     side=int(max(x1-x0,y1-y0)*1.25); side=max(side,int(0.46*H)); side=min(side,W,H)
#     cx,cy=(x0+x1)/2,(y0+y1)/2
#     X=int(min(max(cx-side/2,0),W-side)); Y=int(min(max(cy-side/2,0),H-side))
#     im.crop((X,Y,X+side,Y+side)).resize((600,600),Image.LANCZOS).save(out+p+'.jpg',quality=82)
