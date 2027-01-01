# sfx.py <out.wav>: small sounds on the beats of timing.json (pops, clock, bell, light plucks). No samples used.
import json,sys,numpy as np,wave,os
T=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'timing.json')));R=48000;N=int(T['total']*R);a=np.zeros(N+R*2);rg=np.random.default_rng(4)
def put(t,s,v):
    i=int(t*R);a[i:i+len(s)]+=s*v
def tone(f,d,dec,h=(1,.35,.12)):
    t=np.arange(int(d*R))/R;return sum(k*np.sin(2*np.pi*f*(i+1)*t) for i,k in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t*400)
def pop(f):
    t=np.arange(int(.09*R))/R;return np.sin(2*np.pi*(f*t+f*2.2*t*t))*np.exp(-t*55)
def tick(hi):
    t=np.arange(int(.05*R))/R;return np.sin(2*np.pi*(2100 if hi else 1500)*t)*np.exp(-t*130)
def bell():return tone(1046,1.2,4)+tone(1568,1.2,4.5)*.7
beat=.375;sc=[0,4,7,9,7,4,2,4];root=[220,174.6,196,164.8]
for i in range(int(T['total']/beat)):
    t=i*beat
    if any(T[k]['q']+1<=t<T[k]['ans']-.2 for k in('agam','eliran','noam')):continue
    ro=root[(i//8)%4];put(t,tone(ro*2**(sc[i%8]/12)*2,.5,11),.05)
    if i%4==0:put(t,tone(ro/2,.6,6,(1,.2)),.09)
for k in('agam','eliran','noam','maya'):
    s=T[k]
    for j in range(8):put(s['a']+j*.035,pop(500+rg.random()*400),.10)
    d=min(2,s['q']-s['grow']-.15)
    for j in range(46):put(s['grow']+d*j/46+rg.random()*.02,pop(420+900*j/46+rg.random()*160),.10)
    if 'ans' in s:
        t=s['q']+1;j=0
        while t<s['ans']-.5:put(t,tick(j%2==0),.35);t+=.25;j+=1
        put(s['ans']-.45,bell(),.13)
s=T['noam']
for j in range(50):put(s['land']+1.5*j/50,pop(420+800*j/50+rg.random()*200),.10)
for j,f in enumerate((523,659,784,1046)):put(T['end']+j*.09,tone(f,1.4,3.5),.10)
a=a[:N];a[-R//2:]*=np.linspace(1,0,R//2);a=np.tanh(a*1.3)*.8
w=wave.open(sys.argv[1],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((a*32767).astype('<i2').tobytes())
