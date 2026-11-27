from engine import *
cfg=dict(lines=["P.O.V.: it's Wednesday night, and you're so cooked.","You had a perfect plan.","Then you checked your phone once.","Forty minutes later, you're watching some guy make pasta.","The plan was never the problem. You just lost the thread.","Pacey puts your classes and due dates in one day, then tells you what's next.","Comment pip to try Pacey."],
 speed=1.1,gap=0.05,cap1="Perfect plan.",cap4a="The plan was fine.",cap4b="You lost the thread.",wordcap=True)
build('v7',dict(cfg,sfx=True,reczoom=True,bubble=True,free=True,punch=0.0))
build('v8',dict(cfg,sfx=True,reczoom=True,bubble=True,free=True,punch=0.05))
build('v9',dict(cfg,sfx=True,reczoom=True,bubble=True,free=True,punch=0.035))
