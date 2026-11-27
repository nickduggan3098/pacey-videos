import math, json, subprocess, os, sys, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
exec(open('base_build.py').read().split("def frame(t):")[0].replace("vo=json.load(open('vo.json'))","").replace("DUR=24.5","DUR=0"))
K='/home/claude/kit/pacey-kit/brand-kit'
pose['peek']=img(f'{K}/pip/poses/pip-peek.png')
NREC=len(os.listdir('rec'))
REC=[None]+[None]*NREC
def recf(i):
    i=max(1,min(NREC,i)); return Image.open(f'rec/f{i:04d}.png').convert('RGB')
from kokoro_onnx import Kokoro
KK=Kokoro('/home/claude/voice/kokoro-v1.0.onnx','/home/claude/voice/voices-v1.0.bin')

def big(im,text,fpath,size,cy,fill,al=1.0,maxw=980):
    f=fit(text,fpath,size,maxw); text_c(im,text,f,cy,fill,al)
def make_vo(lines,speed,gap,tag):
    segs=[];t=0.12
    for i,l in enumerate(lines):
        s,sr=KK.create(l,voice='am_michael',speed=speed,lang='en-us')
        sf.write(f'{tag}_vo{i}.wav',s,sr); d=len(s)/sr
        segs.append((t,t+d)); t+=d+gap
    return segs, t+0.2
def wrap(words,f,maxw):
    lines=[[]];
    for w in words:
        cur=lines[-1]+[w]
        if f.getlength(' '.join(cur))>maxw and lines[-1]: lines.append([w])
        else: lines[-1]=cur
    return lines
def caption(im,text,t0,t1,t,y,size=84,hl=True,al=1.0,color=CREAM):
    words=text.split(); f=font('BricolageGrotesque_800ExtraBold.ttf',size)
    lines=wrap(words,f,940); lens=[len(w)+1 for w in words]; tot=sum(lens)
    frac=max(0,min(0.999,(t-t0)/max(0.01,(t1-t0)))); cum=0; cur=0
    for k,l in enumerate(lens):
        if frac*tot>=cum: cur=k
        cum+=l
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); idx=0; yy=y
    for line in lines:
        lw=f.getlength(' '.join(line)); x=(W-lw)/2
        for w in line:
            ww=f.getlength(w)
            if True:
                if idx>cur and hl: d.text((x,yy),w,font=f,fill=(120,135,160,int(255*al)))
                elif hl and idx==cur:
                    d.rounded_rectangle([x-14,yy-6,x+ww+14,yy+size+10],22,fill=ORANGE+(int(255*al),))
                    d.text((x,yy),w,font=f,fill=NAVY+(int(255*al),))
                else: d.text((x,yy),w,font=f,fill=color+(int(255*al),))
            x+=ww+f.getlength(' '); idx+=1
        yy+=size+20
    im.alpha_composite(lay)
def bubble(im,text,x,y,al=1.0):
    f=font('HankenGrotesk_600SemiBold.ttf',44); w=f.getlength(text)+60
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle([x,y,x+w,y+90],40,fill=(255,241,220,int(255*al))); d.polygon([(x+30,y+86),(x+10,y+130),(x+70,y+88)],fill=(255,241,220,int(255*al)))
    d.text((x+30,y+18),text,font=f,fill=NAVY+(int(255*al),)); im.alpha_composite(lay)
def punch(im,u,amt):
    # zoom punch decaying after a cut: u seconds since cut
    s=1+amt*math.exp(-u*9)
    if s<=1.002: return im
    w,h=im.size; nw,nh=int(w*s),int(h*s); z=im.resize((nw,nh),Image.BILINEAR)
    return z.crop(((nw-w)//2,(nh-h)//2,(nw-w)//2+w,(nh-h)//2+h))

def build(ver,cfg):
    lines=cfg['lines']; segs,DUR=make_vo(lines,cfg['speed'],cfg['gap'],ver)
    S=lambda i:segs[i]
    # shots: (start,end,kind,params)
    shots=[]
    def seg_split(i,n): a,b=S(i); step=(b-a)/n; return [(a+k*step,a+(k+1)*step) for k in range(n)]
    a,b=S(0); shots.append((0.0,b+0.15,'rows',dict(cap="POV: you're cooked.",ct=(0,b))))
    a,b=S(1); shots.append((b-b+shots[-1][1],b+0.1,'pip',dict(pose='cheer',cap=cfg['cap1'],ct=(a,b))))
    a,b=S(2); shots.append((shots[-1][1],b+0.05,'clock',dict(pose='thinking',c0=0,c1=12,cap="Then you checked your phone once.",ct=(a,b))))
    (a1,b1),(a2,b2)=seg_split(3,2)
    a,b=S(3)
    shots.append((shots[-1][1],b1,'clock',dict(pose=cfg.get('peekpose','thinking'),c0=12,c1=30,cap="Forty minutes later,",ct=(a,b1))))
    shots.append((b1,b+0.05,'clock',dict(pose='shrug',c0=30,c1=40,cap="some guy's pasta.",ct=(b1,b))))
    (a1,b1),(a2,b2)=seg_split(4,2); a,b=S(4)
    shots.append((shots[-1][1],b1,'pip',dict(pose='idle',cap=cfg['cap4a'],ct=(a,b1))))
    shots.append((b1,b+0.05,'pip',dict(pose='shrug',cap=cfg['cap4b'],ct=(b1,b),col=ORANGE)))
    a,b=S(5); d=(b-a)/3
    shots.append((shots[-1][1],a+d,'phone',dict(scr='day',cap="Classes and due dates, one day.",ct=(a,b))))
    shots.append((a+d,a+2*d,'rec',dict(cap="Running late? Say it.",ct=(a,b))))
    shots.append((a+2*d,b+0.05,'phone',dict(scr='now',cap="Then your next task.",ct=(a,b))))
    a,b=S(6); shots.append((shots[-1][1],DUR,'end',dict(ct=(a,b))))
    json.dump(shots,open(f'{ver}_shots.json','w'),default=str)
    def frame(t):
        im=BGI.copy()
        cur=None
        for k,(a,b,kind,p) in enumerate(shots):
            if a-1e-6<=t<b: cur=(k,a,b,kind,p)
        if cur is None: cur=(len(shots)-1,)+tuple(shots[-1][:2])+(shots[-1][2],shots[-1][3])
        k,a,b,kind,p=cur; tt=t-a
        al=1.0 if k==0 else ease(tt/0.08)
        if kind=='rows':
            caption(im,p['cap'],0,1,1,150,100,hl=False,al=al)
            for kk,(row,t0,y0) in enumerate([(row1,0.0,420),(row2,0.45,640)]):
                if tt<t0: continue
                u=max(0,min(1,(tt-t0)/0.16)); sc_=1.1-0.1*ease(u)
                rw=row.resize((int(row.width*sc_),int(row.height*sc_)),Image.LANCZOS)
                im.alpha_composite(rw,((W-rw.width)//2+int(10*math.exp(-(tt-t0)*6)*math.sin(tt*70)),y0))
            big(im,"Wed, 11:41 PM",'HankenGrotesk_600SemiBold.ttf',52,880,ORANGE,al)
            pip_at(im,'shrug',600,540,1330,t,al)
        elif kind=='pip':
            caption(im,p['cap'],p['ct'][0],p['ct'][1],t,330,92,hl=cfg['wordcap'],color=p.get('col',CREAM))
            pip_at(im,p['pose'],860,540,1180,t,al)
            if cfg.get('bubble') and p['pose']=='idle': bubble(im,"I got you.",470,760,al)
        elif kind=='clock':
            caption(im,p['cap'],p['ct'][0],p['ct'][1],t,300,84,hl=cfg['wordcap'])
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
            d.rounded_rectangle([190,560,890,800],56,fill=(30,48,76,255),outline=(58,82,118,255),width=3); im.alpha_composite(lay)
            m=int(p['c0']+(p['c1']-p['c0'])*min(1,tt/max(0.01,b-a)))
            big(im,f"3:{m:02d} PM",'Rubik_700Bold.ttf',130,590,CREAM,al)
            pip_at(im,p['pose'],700,540,1290,t,al)
        elif kind in ('phone','rec'):
            caption(im,p['cap'],p['ct'][0],p['ct'][1],t,120,64,hl=False,al=al)
            if kind=='phone': sc=day_s if p['scr']=='day' else now_s; zoom=1.0+0.04*(tt/(b-a))
            else:
                frac=min(1,tt/(b-a)); sc=recf(int(1+frac*(NREC-1)*0.97)); zoom=1.0+(0.10*frac if cfg.get('reczoom') else 0.02*frac)
            ph,x,y=phone(sc,al,0,zoom); im.alpha_composite(ph,(x,y))
            pip_at(im,'idle' if kind=='phone' else 'listening',380,200,1450,t,al)
        else:
            lw=820; l=lock.resize((lw,int(lock.height*lw/lock.width)),Image.LANCZOS)
            u=ease(tt/0.25)
            if u<1: l.putalpha(l.getchannel('A').point(lambda v:int(v*u)))
            im.alpha_composite(l,((W-lw)//2,640))
            f=fit('Comment "PIP" to try Pacey','BricolageGrotesque_800ExtraBold.ttf',74,960)
            text_c(im,'Comment "PIP" to try Pacey',f,960,CREAM,u)
            if cfg.get('free'): text_c(im,"Free during launch.",font('HankenGrotesk_500Medium.ttf',40),1080,(200,210,226),u)
        if cfg.get('punch') and k>0 and kind!='end': im=punch(im.convert('RGBA'),tt,cfg['punch'])
        return im.convert('RGB')
    # audio
    SR=24000; out=np.zeros(int(SR*(DUR+0.3))); tt_=np.arange(len(out))/SR
    for i,(a,b) in enumerate(segs):
        s,sr=sf.read(f'{ver}_vo{i}.wav'); aa=int(a*SR); out[aa:aa+len(s)]+=s*0.95
    pad=sum(np.sin(2*np.pi*f*tt_)*g for f,g in [(130.81,1),(196.0,.7),(329.63,.5)])
    out+=pad*np.minimum(1,tt_/1.0)*np.clip((DUR-tt_)/1.5,0,1)*0.025
    def add(at,s):
        aa=int(at*SR); n=min(len(s),len(out)-aa)
        if n>0: out[aa:aa+n]+=s[:n]
    def thump(at,v=0.5):
        n=int(0.35*SR); x=np.arange(n)/SR; add(at,np.sin(2*np.pi*(70-40*x)*x)*np.exp(-x*9)*v)
    def pop(at,f):
        n=int(0.14*SR); x=np.arange(n)/SR; add(at,np.sin(2*np.pi*f*x*(1+0.5*np.exp(-x*30)))*np.exp(-x*28)*0.16)
    rng=np.random.default_rng(3)
    def whoosh(at):
        n=int(0.22*SR); x=np.arange(n)/SR; nz=rng.standard_normal(n)*np.sin(np.pi*x/0.22)**2
        from numpy.fft import rfft,irfft
        add(at-0.1,nz*0.05)
    thump(0.0); 
    for (a,b,kind,p) in shots[1:]:
        if cfg.get('sfx'): whoosh(a); pop(a+0.02,520+int(60*(a%3)))
        else: pop(a,560)
    if cfg.get('sfx'):
        for k_ in range(int(DUR/0.5)): 
            n=int(0.05*SR); x=np.arange(n)/SR; add(k_*0.5,np.sin(2*np.pi*(55)*x)*np.exp(-x*40)*0.18)
            add(k_*0.5+0.25,rng.standard_normal(n)*np.exp(-x*120)*0.05)
    for (a,b,kind,p) in shots:
        if kind=='clock':
            for k_ in range(int((b-a)/0.25)): 
                n=int(0.03*SR); x=np.arange(n)/SR; add(a+k_*0.25,np.sin(2*np.pi*1800*x)*np.exp(-x*160)*0.05)
    out=out[:int(DUR*SR)]; pk=np.max(np.abs(out)); out=out/pk*0.9
    sf.write(f'{ver}.wav',out,SR)
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-preset','veryfast',f'{ver}_silent.mp4'],stdin=subprocess.PIPE)
    for i in range(int(DUR*30)): p.stdin.write(frame(i/30).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{ver}_silent.mp4','-i',f'{ver}.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'pacey-video-01-{ver}.mp4'])
    # contact sheet
    n=9; ts=[DUR*(i+0.5)/n for i in range(n)]
    for i,t in enumerate(ts): frame(t).resize((240,426)).save(f'cs_{i}.png')
    subprocess.run(['ffmpeg','-loglevel','error','-y']+sum([['-i',f'cs_{i}.png'] for i in range(n)],[])+['-filter_complex',f'hstack={n}',f'{ver}_sheet.png'])
    print(ver,'dur',round(DUR,1),'shots',len(shots))
