import numpy as np, wave
SR=48000; D=38.4; N=int(D*SR); L=np.zeros(N+SR*4); R=np.zeros(N+SR*4); WL=L.copy(); WR=L.copy()   # dry + reverb send
rng=np.random.default_rng(7); hz=lambda m:440*2**((m-69)/12)
def put(x,t,g=1,pan=0,wet=.2):
  i=int(t*SR); n=min(len(x),len(L)-i); x=x[:n]*g; a=np.cos((pan+1)*np.pi/4); b=np.sin((pan+1)*np.pi/4)
  L[i:i+n]+=x*a*1.41; R[i:i+n]+=x*b*1.41; WL[i:i+n]+=x*wet*a; WR[i:i+n]+=x*wet*b
T=lambda d:np.arange(int(d*SR))/SR
def lp(x,fc): # one-pole twice by FFT
  X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(f/fc)**2)**1.0,len(x))
def band(x,a,b):
  X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*(1/(1+(a/np.maximum(f,1))**4))*(1/(1+(f/b)**4)),len(x))
def kick():
  t=T(.32); return np.sin(2*np.pi*(48*t+ 42*(1-np.exp(-t*38))/38*2.6))*np.exp(-t*11)
def clap():
  t=T(.22); x=band(rng.standard_normal(len(t)),900,5200); e=np.exp(-t*26)+.6*np.exp(-((t-.012)/.004)**2); return x*e*.5
def hat(o=0):
  t=T(.22 if o else .06); return band(rng.standard_normal(len(t)),7000,15000)*np.exp(-t*(18 if o else 70))
def bell(m,d=1.5): # the bus stop bell
  t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t+1.3*np.exp(-t*7)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*4.2)+.3*np.sin(2*np.pi*f*2*t)*np.exp(-t*7))*np.minimum(1,t/.002)
def ep(ms,d):
  t=T(d); x=0
  for k,m in enumerate(ms):
    f=hz(m); x=x+np.sin(2*np.pi*f*t+.9*np.exp(-t*3)*np.sin(2*np.pi*f*t*2.001))*np.exp(-t*1.5)
  return x/len(ms)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.05)
def bass(m,d):
  t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*6)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.04)*np.exp(-t*1.3)
def tick(hi):
  t=T(.05); return np.sin(2*np.pi*(2300 if hi else 1700)*t)*np.exp(-t*130)
def whoosh(d,up=1):
  t=T(d); n=rng.standard_normal(len(t)); a=band(n,250,900); b=band(n,900,3800); u=t/d; u=u if up else 1-u; e=np.sin(np.pi*np.clip(t/d,0,1))**1.6; return (a*(1-u)+b*u)*e
bt=8.7/16; CH=[([57,60,64,67],33),([53,57,60,64],29),([60,64,67,71],36),([55,59,62,66-2],31)]
def groove(t0,beats,lvl=1,full=1,start=0):
  for b in range(beats):
    t=t0+b*bt; c,r=CH[((b+start)//4)%4]
    put(kick(),t,.62*lvl,0,.02)
    if b%2==1: put(clap(),t,.34*lvl,.05,.25)
    for h,g in ((0,.09),(.25,.045),(.5,.13),(.75,.05)): put(hat(h==.5 and b%4==3),t+h*bt+(.012 if h in(.25,.75) else 0),g*lvl*(1 if full else .6),.25,.05)
    if b%4==0: put(ep(c,bt*2.4),t,.30*lvl,-.15,.35)
    if b%4==2: put(ep(c,bt*1.2),t+bt*.5,.22*lvl,.15,.35)
    if full:
      for o,d,k in ((0,.7,0),(.75,.22,0)) if b%2==0 else ((.5,.4,12 if b%4==3 else 0),): put(bass(r+k,d*bt*1.3),t+o*bt,.42*lvl,0,.0)
# 0-2.4: waiting, then two at once
for i in range(4): put(tick(i%2==0),.05+i*.36,.30,0,.3)
put(bell(76),1.45,.36,.2,.4); put(bell(79),1.63,.36,-.2,.4); put(whoosh(.7),1.8,.14,0,.3)
groove(2.4,16,.85)
for t,m in ((2.5,72),(3.6,72),(4.7,72)): put(bell(m),t,.17,.3,.4)          # evenly spaced
for t,m in ((5.9,72),(6.5,74),(6.9,76),(7.15,79)): put(bell(m),t,.17,-.3,.4) # closing in
for k,m in enumerate((76,79,84)): put(bell(m),8.62+k*.16,.30,(-.3,0,.3)[k],.4)
# 11.1-13.1: everything stops, you wait
for i in range(6): put(tick(i%2==0),11.15+i*.33,.32,0,.35)
put(ep([57,64],2.2),11.1,.14,0,.6)
put(bell(76),13.12,.38,.2,.4); put(bell(79),13.30,.38,-.2,.4); put(whoosh(1.3),13.5,.2,0,.3)
# flight
groove(14.6,40,1)
for t0,ms in ((14.75,(76,79,84)),(20.3,(76,79,84)),(25.7,(76,79))):
  for k,m in enumerate(ms): put(bell(m),t0+k*.18,.30,(-.3,0,.3)[k],.4)
put(whoosh(2.9),17.2,.09,-.2,.3); put(whoosh(2.9),22.6,.09,.2,.3)
# ten columns, one note each, going up
SC=[57,60,62,64,67,69,72,74,76,79]
def tc(i): # when the bus reaches column i (same easing as the picture)
  y=(i+.4)/10.6; lo,hi=0,1
  for _ in range(40):
    m=(lo+hi)/2
    if m*m*(3-2*m)<y: lo=m
    else: hi=m
  return 28.2+.1+2.5*lo
for i,m in enumerate(SC): put(bell(m,.9),tc(i),.16+.014*i,.7-.14*i,.35)
put(bell(76),30.62,.30,-.4,.5); put(bell(84),30.62,.2,-.4,.5)
# seven lines
for i,m in enumerate((79,76,74,72,69,67,64)): put(bell(m,.8),33.2+.2+i*.13,.20,.6-.2*i,.35)
e=14.6+40*bt; put(kick(),e,.6,0,.02); put(ep([57,60,64,67,71],3.6),e,.42,0,.6); put(bass(33,2.6),e,.42,0,0); put(bell(81,2.5),e,.24,.2,.6)
print('ending chord at',round(e,2))
# reverb
n=int(1.5*SR); t=np.arange(n)/SR
def rev(x):
  ir=lp(rng.standard_normal(n),4200)*np.exp(-t*4.4); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; return np.fft.irfft(np.fft.rfft(x,m)*np.fft.rfft(ir,m),m)[:len(x)]
X=np.stack([L+rev(WL),R+rev(WR)],1)[:N]
f=np.minimum(1,(N-np.arange(N))/(SR*1.1)); X*=f[:,None]
X=np.tanh(X*1.15/np.percentile(np.abs(X),99.7)*.75); X*=.89/np.abs(X).max()
for a in range(0,38,3): print(a,round(20*np.log10(np.sqrt((X[a*SR:(a+3)*SR]**2).mean())+1e-9),1),end=' | ')
w=wave.open('snd.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X*32767).astype('<i2').tobytes()); w.close()
