import numpy as np, soundfile as sf
SR=24000; DUR=22.6
VOT=[0.15,3.6,5.75,11.3,15.0,19.75]
out=np.zeros(int(SR*DUR)); t=np.arange(len(out))/SR
for i,a in enumerate(VOT):
    s,sr=sf.read(f'vo{i}.wav'); a=int(a*SR); out[a:a+len(s)]+=s*0.95
pad=sum(np.sin(2*np.pi*f*t)*g for f,g in [(130.81,1),(196.0,.7),(329.63,.5)])
env=np.minimum(1,t/1.5)*np.clip((DUR-t)/2.0,0,1)
out+=pad*env*(0.8+0.2*np.sin(2*np.pi*t/6))*0.03
def add(at,s):
    a=int(at*SR); out[a:a+len(s)]+=s[:len(out)-a]
def pop(at,f):
    n=int(0.14*SR); x=np.arange(n)/SR; add(at,np.sin(2*np.pi*f*x*(1+0.5*np.exp(-x*30)))*np.exp(-x*28)*0.18)
def thump(at):
    n=int(0.35*SR); x=np.arange(n)/SR; add(at,np.sin(2*np.pi*(70-40*x)*x)*np.exp(-x*9)*0.5)
thump(0.0); thump(0.5)
for at,f in [(3.5,520),(5.6,620),(11.2,520),(14.9,720),(17.2,640),(19.6,880)]: pop(at,f)
for k in range(10):  # ticks during clock scene
    n=int(0.03*SR); x=np.arange(n)/SR; add(6.0+k*0.5,np.sin(2*np.pi*1800*x)*np.exp(-x*160)*0.1)
sf.write('audio.wav',np.clip(out,-0.98,1),SR)
