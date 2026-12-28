import json,numpy as np,base64,os
KY,KX=110574,94401.6
cam=json.load(open('/mnt/project-files/social/x-facts/fly-189/camera-189.json'))['frames']
J=json.load(open('fly-189.json'))
OFF={'9281201','50879404'}   # parked before its trip / already past the last stop at 7:30
F=[]
for a,b in zip(J['tall'],J['feed']):
  c=cam[a['camera_frame']]
  F.append(dict(e=round(c[1]*KX,2),n=round(c[0]*KY,2),w=c[2],km=c[3],b=[[x['vehicle'],x['x'],x['y']] for x in a['buses'] if x['vehicle'] not in OFF]))
  y=[p['y']-q['y'] for p,q in zip(a['buses'],b['buses'])];assert max(abs(v-285) for v in y)<1,y
D=[0]
for a,b in zip(F,F[1:]): D.append(D[-1]+np.hypot(b['e']-a['e'],b['n']-a['n'])/((a['w']+b['w'])/2)+.35*abs(np.log(b['w']/a['w'])))
P=[2.5,3.1,2.3,3.1,2.6]           # pause, fly, pause, fly, pause (s)
src=[(30,62),(147,183),(267,300)] # source frames each pause covers
d=[(D[a],D[b]) for a,b in src]
out=[];T=np.cumsum([0]+P);N=round(T[-1]*30)
vel=[(b-a)/P[i*2] for i,(a,b) in enumerate(d)]
def her(p0,v0,p1,v1,L,u):  # quintic, zero acceleration at both ends
  t=u;h=10*t**3-15*t**4+6*t**5
  return p0+v0*L*(t-6*t**3+8*t**4-3*t**5)+(p1-p0)*h+v1*L*(-4*t**3+7*t**4-3*t**5)
for k in range((N+12)*20):
  t=k/600;i=min(4,int(np.searchsorted(T,t,'right')-1));u=(t-T[i])/P[i]
  if i%2==0: a,b=d[i//2];x=a+(b-a)*u
  else: x=her(d[i//2][1],vel[i//2],d[i//2+1][0],vel[i//2+1],P[i],u)
  j=int(np.clip(np.searchsorted(D,x,'right')-1,29,len(D)-2));f=(x-D[j])/max(1e-9,D[j+1]-D[j]);out.append([j,round(min(1,max(0,f)),4)])
g=lambda q:sum(1 for a,b in zip(q,q[1:]) if b<a)
kms=[F[j]['km']+(F[j+1]['km']-F[j]['km'])*f for j,f in out];print('frames',N,'backwards',g(kms),'km at pauses',[round(kms[int(x*600)],2) for x in T[:-1]])
Q=np.array(json.load(open('../fly/route189.json')))*[KY,KX]
k=np.exp(-.5*(np.arange(-3,4)/1.2)**2);k/=k.sum();E=np.r_[np.repeat(Q[:1],3,0),Q,np.repeat(Q[-1:],3,0)]
Q=np.c_[np.convolve(E[:,0],k,'valid'),np.convolve(E[:,1],k,'valid')]
fly=dict(F=F,out=out,T=T.round(3).tolist(),route=[[round(e,1),round(n,1)] for n,e in Q],km=[1.08,4.92,4.96,5.24,12.28,12.60,12.64,19.96,20.24])
B=lambda p:base64.b64encode(open(p,'rb').read()).decode();FF='/home/claude/fonts/node_modules/@fontsource/heebo/files/heebo-';ff=''
for w in (500,700,800):
  for s,r in (('hebrew','U+0590-05FF,U+200F'),('latin','U+0000-024F,U+2000-200E,U+2010-206F')):
    q=f'{FF}{s}-{w}-normal.woff2'
    if os.path.exists(q): ff+=f"@font-face{{font-family:Heebo;font-weight:{w};src:url(data:font/woff2;base64,{B(q)});unicode-range:{r}}}"
open('v3b.html','w').write(open('v3.html').read().replace('FONTS',ff).replace('ROUTE',open('route.json').read()).replace('PROFILE','[3.4,4.8,6.8,8.6,10.7,10.9,13.1,14.6,16.6,18.3]').replace('FLYDATA',json.dumps(fly)))
