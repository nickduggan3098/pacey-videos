from engine10 import *
def shots(segs,DUR):
    S=lambda i:segs[i]; sh=[]
    a,b=S(0); sh.append((0.0,b+0.1,'rows',dict(cap="POV: you're cooked.",ct=(0,b))))
    a,b=S(1); m=(a+b)/2
    sh.append((sh[-1][1],m+0.3,'pip',dict(pose='cheer',cap="You had a plan.",ct=(a,m))))
    sh.append((sh[-1][1],b+0.05,'clock',dict(pose='thinking',c0=0,c1=10,cap="Then you checked your phone once.",ct=(m,b))))
    a,b=S(2); m=(a+b)/2
    sh.append((sh[-1][1],m,'clock',dict(pose='thinking',c0=10,c1=30,cap="Forty minutes later,",ct=(a,m))))
    sh.append((m,b+0.05,'clock',dict(pose='shrug',c0=30,c1=40,cap="some guy's pasta.",ct=(m,b))))
    a,b=S(3); d=(b-a)/2
    sh.append((sh[-1][1],a+d,'phone',dict(scr='day',cap="Classes and due dates, one day.",ct=(a,a+d))))
    sh.append((a+d,b+0.05,'phone',dict(scr='now',cap="Then it tells you what's next.",ct=(a+d,b))))
    a,b=S(4)
    sh.append((sh[-1][1],b+0.05,'rec',dict(cap="Running late? Tell Pip.",ct=(a,b))))
    a,b=S(5); sh.append((sh[-1][1],DUR,'end',dict(ct=(a,b))))
    return sh
cfg=dict(lines=["P.O.V.: it's Wednesday night, and you're so cooked.","You had a plan. Then you checked your phone once.","Forty minutes later, you're watching some guy make pasta.","Pacey puts your classes and due dates in one day, then tells you what's next.","Running late? Just tell Pip.","Comment pip to try Pacey."],
 speed=1.05,gap=0.0,cap1="",cap4a="",cap4b="",wordcap=True,sparse=True,pops=[0.0],reczoom=True,bubble=False,free=True,ctatag=True,punch=0.03,shots=shots)
import json
# pops at key moments computed after VO: patch via closure
orig=make_vo
import engine10
def mv(lines,speed,gap,tag):
    segs,D=orig(lines,speed,gap,tag); cfg['pops']=[segs[3][0],segs[4][0],segs[5][0]]; return segs,D
engine10.make_vo=mv
build('v10',cfg)
