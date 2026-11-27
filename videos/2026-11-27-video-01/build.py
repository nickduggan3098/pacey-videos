import math, json, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K='/home/claude/kit/pacey-kit/brand-kit'
W,H,FPS=1080,1920,30
BG=(11,23,41); CREAM=(255,241,220); ORANGE=(255,159,28); NAVY=(16,34,61)
DUR=24.0
vo=json.load(open('vo.json'))
# scenes: (start,end)
SC=[(0.0,3.7),(3.7,7.5),(7.5,10.8),(10.8,16.2),(16.2,19.4),(19.4,DUR)]
VOT=[0.5,3.95,7.7,11.0,16.4,19.8]
CAP=["Your plan looked fine at 8 AM.","Then class ran long, Canvas piled up.","Pip plans around your classes.","Running late? Say so, then approve.","Then one task at a time.",None]
POSE=['shrug','thinking','idle','listening','cheer',None]
def font(p,s): return ImageFont.truetype(f'{K}/fonts/{p}',s)
def fit(text,path,size,maxw):
    while size>30:
        f=font(path,size)
        if f.getlength(text)<=maxw: return f
        size-=2
    return f
def img(p): return Image.open(p).convert('RGBA')
pose={n:img(f'{K}/pip/poses/pip-{n}.png') for n in ['shrug','thinking','idle','listening','cheer']}
lock=img(f'{K}/logos/lockup-pip-pacey-dark.png')
S=lambda n:img(f'{K}/screens/dark/{n}.png')
def scr(im,w=560):
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); return im
canvas_s=scr(S('onboarding/ob-06-more-dark')); day_s=scr(S('tabs/03-day-dark')); now_s=scr(S('tabs/02-now-task-dark'))
def rr(im,r):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,im.width-1,im.height-1],r,fill=255)
    o=im.convert('RGBA'); o.putalpha(m); return o
def phone(screen,alpha,dy=0,zoom=1.0):
    sw,sh=screen.size
    if zoom!=1.0:
        screen=screen.resize((int(sw*zoom),int(sh*zoom)),Image.LANCZOS)
        l=(screen.width-sw)//2; t=0
        screen=screen.crop((l,t,l+sw,t+sh)); 
    pad=14
    fw,fh=sw+2*pad,sh+2*pad
    fr=Image.new('RGBA',(fw,fh),(0,0,0,0))
    d=ImageDraw.Draw(fr)
    d.rounded_rectangle([0,0,fw-1,fh-1],64,fill=(30,48,76,255),outline=(58,82,118,255),width=3)
    fr.alpha_composite(rr(screen,52),(pad,pad))
    if alpha<1:
        a=fr.getchannel('A').point(lambda v:int(v*alpha)); fr.putalpha(a)
    return fr,(W-fw)//2,400+dy
def pip_at(base,name,size,cx,cy,t,alpha=1.0):
    p=pose[name]; s=size*(1+0.012*math.sin(2*math.pi*t/3.6))
    p=p.resize((int(s),int(s)),Image.LANCZOS)
    y=cy-p.height//2+int(7*math.sin(2*math.pi*t/3.6))
    if alpha<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*alpha)))
    base.alpha_composite(p,(cx-p.width//2,y))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def sa(t,a,b,fi=0.3,fo=0.25):
    return min(ease((t-a)/fi),ease((b-t)/fo))
def text_c(base,text,f,cy,fill,alpha=1.0):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    w=f.getlength(text); d.text(((W-w)/2,cy),text,font=f,fill=fill+(int(255*alpha),))
    base.alpha_composite(lay)
def bgimg():
    im=Image.new('RGBA',(W,H),BG+(255,))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(g)
    d.ellipse([140,980,940,1780],fill=(255,159,28,22)); g=g.filter(ImageFilter.GaussianBlur(120)); im.alpha_composite(g); return im
BGI=bgimg()
FB=fit
def frame(t):
    im=BGI.copy()
    for i,(a,b) in enumerate(SC):
        if not (a-0.01<=t<=b+0.01): continue
        al=sa(t,a,b)
        if i==5: al=ease((t-a)/0.35)
        rise=int((1-al)*30)
        if CAP[i]:
            f=fit(CAP[i],'BricolageGrotesque_700Bold.ttf',64,940)
            text_c(im,CAP[i],f,170+rise,CREAM,al)
        if i==0:
            pip_at(im,'shrug',620,540,1020,t,al)
        elif i in (1,2,3,4):
            if i==1: sc,zoom=canvas_s,1.0
            elif i==2: sc,zoom=day_s,1.0
            elif i==3:
                n=min(int((t-a)*FPS)+1,171) if False else None
                idx=max(1,min(len(__import__('os').listdir('rec02')),int((t-a)*FPS)+1))
                sc=Image.open(f'rec02/f{idx:04d}.png').convert('RGB'); zoom=1.0
            else: sc,zoom=now_s,1.0+0.04*((t-a)/(b-a))
            ph,x,y=phone(sc,al,rise,zoom); im.alpha_composite(ph,(x,y))
            pip_at(im,POSE[i],230,540,1760,t,al)
        else:
            lw=860; l=lock.resize((lw,int(lock.height*lw/lock.width)),Image.LANCZOS)
            if al<1: l.putalpha(l.getchannel('A').point(lambda v:int(v*al)))
            im.alpha_composite(l,((W-lw)//2,620+rise))
            f=fit("Technology that's on your side.",'BricolageGrotesque_700Bold.ttf',60,940)
            text_c(im,"Technology that's on your side.",f,1000+rise,CREAM,al)
            # button
            bw,bh=560,120; bx=(W-bw)//2; by=1180+rise
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
            d.rounded_rectangle([bx,by,bx+bw,by+bh],60,fill=ORANGE+(int(255*al),))
            ff=font('HankenGrotesk_600SemiBold.ttf',46); tw=ff.getlength('Join the waitlist')
            d.text((bx+(bw-tw)/2,by+bh/2-30),'Join the waitlist',font=ff,fill=NAVY+(int(255*al),))
            im.alpha_composite(lay)
            f2=font('HankenGrotesk_500Medium.ttf',42)
            text_c(im,'getpacey.com/waitlist',f2,1350+rise,CREAM,al)
    return im.convert('RGB')
if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='frames':
        for t in [1.5,3.0,5.5,9.0,13.0,15.5,18.0,21.5,23.5]:
            frame(t).resize((360,640)).save(f'chk_{t}.png')
    else:
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','veryfast','silent.mp4'],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)):
            p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
