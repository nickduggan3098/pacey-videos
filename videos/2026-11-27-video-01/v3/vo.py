import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/voice/kokoro-v1.0.onnx','/home/claude/voice/voices-v1.0.bin')
L=["P.O.V.: it is Wednesday night, and you are so cooked.",
"You made a perfect plan on Sunday.",
"Then you checked your phone once. Forty minutes later, you are watching a stranger make pasta.",
"The plan was fine. You just lost the thread.",
"I tell you the next task. Just one.",
"Comment pip below, and I will send you the waitlist link."]
d=[]
for i,t in enumerate(L):
    s,sr=k.create(t,voice='af_heart',speed=1.05,lang='en-us')
    sf.write(f'vo{i}.wav',s,sr); d.append(len(s)/sr); print(i,round(len(s)/sr,2))
json.dump(d,open('vo.json','w'))
