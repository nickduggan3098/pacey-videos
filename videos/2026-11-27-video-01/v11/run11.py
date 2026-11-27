from engine11 import *
import engine11
from align import word_times
LINES=["P.O.V.: it's Wednesday night, and you're so cooked.","You had a plan. Then you checked your phone once.","Forty minutes later, you're watching some guy make pasta.","Pacey puts your classes and due dates in one day, then tells you what's next.","Running late? Just tell Pip.","Comment pip to try Pacey."]
SP=1.05
def shots(segs,DUR):
    W=[[segs[i][0]+x for x in word_times(f'v11_vo{i}.wav',LINES[i],SP)] for i in range(5)]
    cfg['pops']=[segs[3][0],segs[4][0],segs[5][0]]
    sh=[]
    a,b=segs[0]; sh.append((0.0,b+0.1,'rows',dict(cap="POV: you're cooked.",ct=(0,b))))
    a,b=segs[1]; c=W[1][4]-0.05
    sh.append((sh[-1][1],c,'pip',dict(pose='cheer',cap="You had a plan.",ct=(a,c),wt=W[1][0:4])))
    sh.append((c,b+0.05,'clock',dict(pose='thinking',c0=0,c1=10,cap="Then you checked your phone once.",ct=(c,b),wt=W[1][4:10])))
    a,b=segs[2]; c=W[2][5]-0.05
    sh.append((sh[-1][1],c,'clock',dict(pose='thinking',c0=10,c1=30,cap="Forty minutes later,",ct=(a,c),wt=W[2][0:3])))
    sh.append((c,b+0.05,'clock',dict(pose='shrug',c0=30,c1=40,cap="some guy's pasta.",ct=(c,b),wt=[W[2][5],W[2][6],W[2][8]])))
    a,b=segs[3]; c=W[3][10]-0.05
    sh.append((sh[-1][1],c,'phone',dict(scr='day',cap="Classes and due dates, one day.",ct=(a,c))))
    sh.append((c,b+0.05,'phone',dict(scr='now',cap="Then it tells you what's next.",ct=(c,b))))
    a,b=segs[4]; sh.append((sh[-1][1],b+0.05,'rec',dict(cap="Running late? Tell Pip.",ct=(a,b))))
    a,b=segs[5]; sh.append((sh[-1][1],DUR,'end',dict(ct=(a,b))))
    # fix first-shot caption word times
    sh[0][3]['wt']=[W[0][0],W[0][5],W[0][7]]
    return sh
cfg=dict(lines=LINES,speed=SP,gap=0.0,cap1="",cap4a="",cap4b="",wordcap=True,sparse=True,pops=[0],reczoom=True,bubble=False,free=True,ctatag=True,punch=0.03,shots=shots)
build('v11',cfg)
