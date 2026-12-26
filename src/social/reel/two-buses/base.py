import json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
D='/mnt/user-data/uploads/TLV airport/data/'
sj={"e0":-20485.2,"n1":22335.9,"m":10}
# box in metres (e,n) around the route; 4 m/px
E0,E1,N0,N1=-20000,-1000,-5000,18000;M=4
W,H=(E1-E0)//M,(N1-N0)//M
sea=Image.open(D+'sea.png');print(sea.size,sea.mode,sea.getextrema())
a=np.asarray(sea.split()[1])[...,None]
s=a[...,0]
s=Image.fromarray(s)
im=Image.new('RGB',(W,H),(20,25,33))
cs=s.crop((round((E0-sj['e0'])/10),round((sj['n1']-N1)/10),round((E1-sj['e0'])/10),round((sj['n1']-N0)/10))).resize((W,H),Image.BICUBIC)
im.paste((11,34,52),mask=cs.point(lambda v:255 if v>127 else 0))
d=ImageDraw.Draw(im)
st=json.load(open(D+'streets.json'))
k={}
for r in st: k[r[0]]=k.get(r[0],0)+1
print(k)
for big in (0,1):
  for r in st:
    c=r[0]&7
    b=c>=4
    if b!=bool(big): continue
    x,y=r[1]/2,r[2]/2;p=[(x,y)]
    for i in range(3,len(r)-1,2): x+=r[i]/2;y+=r[i+1]/2;p.append((x,y))
    q=[((e-E0)/M,(N1-n)/M) for e,n in p]
    d.line(q,fill=(62,72,86) if b else (38,45,56),width=5 if b else 3)
im.save('base.png');im.resize((W//4,H//4)).save('bs.png');print(W,H)
