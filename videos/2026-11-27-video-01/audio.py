import numpy as np, soundfile as sf, json
SR=24000; DUR=24.0
VOT=[0.5,3.95,7.7,11.0,16.4,19.8]
out=np.zeros(int(SR*DUR))
for i,t in enumerate(VOT):
    s,sr=sf.read(f'vo{i}.wav'); assert sr==SR
    a=int(t*SR); out[a:a+len(s)]+=s*0.95
# pad: soft chord, slow swell, fade out
t=np.arange(len(out))/SR
pad=sum(np.sin(2*np.pi*f*t)*g for f,g in [(130.81,1),(196.0,.7),(329.63,.5)])
env=np.minimum(1,t/2.0)*np.clip((DUR-t)/2.0,0,1)
pad=pad*env*(0.8+0.2*np.sin(2*np.pi*t/6))*0.035
out+=pad
# pops at scene changes
def pop(at,f=660):
    n=int(0.14*SR); x=np.arange(n)/SR
    s=np.sin(2*np.pi*f*x*(1+0.5*np.exp(-x*30)))*np.exp(-x*28)*0.18
    a=int(at*SR); out[a:a+n]+=s
for at,f in [(3.7,520),(7.5,620),(10.8,720),(16.2,620),(19.4,880)]: pop(at,f)
out=np.clip(out,-0.98,1)
sf.write('audio.wav',out,SR)
