import math, json, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
exec(open('base_build.py').read().split("def frame(t):")[0].replace("DUR=24.5","DUR=22.6").replace("vo=json.load(open('vo.json'))",""))
SC=[(0.0,3.5),(3.5,5.6),(5.6,11.2),(11.2,14.9),(14.9,19.6),(19.6,DUR)]
def clock(tt):
    m=int(min(1,max(0,tt))*40); return f"3:{m:02d} PM"
def shake(t,amp,decay):
    return int(amp*math.exp(-t*decay)*math.sin(t*60))
def big(im,text,fpath,size,cy,fill,al=1.0,maxw=980):
    f=fit(text,fpath,size,maxw); text_c(im,text,f,cy,fill,al)
def frame(t):
    im=BGI.copy()
    for i,(a,b) in enumerate(SC):
        if not (a-0.01<=t<=b+0.01): continue
        tt=t-a
        al=min(1.0 if i==0 else ease(tt/0.12),ease((b-t)/0.12)) if i!=5 else ease(tt/0.3)
        if i==0: al=min(1.0,ease((b-t)/0.12))
        rise=int((1-al)*20)
        if i==0:
            sx=shake(tt,14,5)
            big(im,"POV: you're cooked.",'BricolageGrotesque_800ExtraBold.ttf',104,150+sx,CREAM,al)
            for k,(row,t0,y0) in enumerate([(row1,0.0,420),(row2,0.5,640)]):
                u=max(0,min(1,(tt-t0)/0.18)); sc_=1.1-0.1*ease(u)+(0.04*math.sin(u*math.pi) if t0>0 else 0)
                if t0>0 and tt<t0: continue
                rw=row.resize((int(row.width*sc_),int(row.height*sc_)),Image.LANCZOS)
                im.alpha_composite(rw,((W-rw.width)//2+shake(max(0,tt-t0),10,6),y0))
            big(im,"Wed, 11:41 PM",'HankenGrotesk_600SemiBold.ttf',52,880,ORANGE,al)
            pip_at(im,'shrug',600,540,1330,t,al)
        elif i==1:
            big(im,"You had a plan.",'BricolageGrotesque_800ExtraBold.ttf',92,430+rise,CREAM,al)
            big(im,"Perfect plan.",'HankenGrotesk_600SemiBold.ttf',60,580+rise,ORANGE,al)
            pip_at(im,'cheer',560,540,1250,t,al)
        elif i==2:
            cap="Then you checked your phone once." if tt<2.4 else "40 minutes. Some guy's pasta."
            big(im,cap,'BricolageGrotesque_800ExtraBold.ttf',80,330+rise,CREAM,al,960)
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
            d.rounded_rectangle([190,560,890,800],56,fill=(30,48,76,int(255*al)),outline=(58,82,118,int(255*al)),width=3)
            im.alpha_composite(lay)
            big(im,clock((tt-0.4)/4.6),'Rubik_700Bold.ttf',130,590+rise,CREAM,al)
            pip_at(im,'thinking' if tt<2.4 else 'shrug',520,540,1230,t,al)
        elif i==3:
            big(im,"The plan was fine.",'BricolageGrotesque_800ExtraBold.ttf',92,420+rise,CREAM,al)
            if tt>1.0: big(im,"You lost the thread.",'BricolageGrotesque_800ExtraBold.ttf',92,560,ORANGE,ease((tt-1.0)/0.2)*al)
            pip_at(im,'shrug',560,540,1250,t,al)
        elif i==4:
            first = tt<2.3
            big(im,"Classes and due dates, one day." if first else "Then your next task.",'BricolageGrotesque_700Bold.ttf',64,170+rise,CREAM,al)
            ph,x,y=phone(day_s if first else now_s,al,rise,1.0+0.03*(min(tt,2.3)/2.3 if first else (tt-2.3)/2.4)); im.alpha_composite(ph,(x,y))
            pip_at(im,'idle',380,200,1450,t,al)
        else:
            lw=820; l=lock.resize((lw,int(lock.height*lw/lock.width)),Image.LANCZOS)
            if al<1: l.putalpha(l.getchannel('A').point(lambda v:int(v*al)))
            im.alpha_composite(l,((W-lw)//2,430+rise))
            f=fit("Technology that's on your side.",'BricolageGrotesque_700Bold.ttf',60,940)
            text_c(im,"Technology that's on your side.",f,780+rise,CREAM,al)
            bw,bh=900,190; bx=(W-bw)//2; by=980+rise
            lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
            d.rounded_rectangle([bx,by,bx+bw,by+bh],70,fill=ORANGE+(int(255*al),))
            txt='Comment "PIP" to try Pacey'; ff=fit(txt,'BricolageGrotesque_800ExtraBold.ttf',66,bw-80)
            tw=ff.getlength(txt); d.text((bx+(bw-tw)/2,by+bh/2-48),txt,font=ff,fill=NAVY+(int(255*al),))
            im.alpha_composite(lay)
            text_c(im,"I will DM you the link.",font('HankenGrotesk_500Medium.ttf',42),1240+rise,CREAM,al)
            text_c(im,'getpacey.com/waitlist',font('HankenGrotesk_500Medium.ttf',38),1320+rise,(200,210,226),al)
    return im.convert('RGB')
if __name__=='__main__':
    import sys
    if sys.argv[1]=='frames':
        for t in [0.0,0.3,1.0,2.5,4.0,6.5,9.5,12.5,15.0,20.0]:
            frame(t).resize((300,533)).save(f'chk_{t}.png')
    else:
        p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','veryfast','silent.mp4'],stdin=subprocess.PIPE)
        for i in range(int(DUR*30)): p.stdin.write(frame(i/30).tobytes())
        p.stdin.close(); p.wait()
