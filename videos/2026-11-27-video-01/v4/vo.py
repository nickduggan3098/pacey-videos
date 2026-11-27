import soundfile as sf, json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/voice/kokoro-v1.0.onnx','/home/claude/voice/voices-v1.0.bin')
L=["P.O.V.: it's Wednesday night, and you're so cooked.",
"You had a plan. Perfect plan.",
"Then you checked your phone once. Forty minutes later, you're watching some guy make pasta.",
"The plan was never the problem. You just lost the thread.",
"Pacey puts your classes and due dates in one day, then tells you what's next and keeps you on pace.",
"Comment pip to try Pacey."]
d=[]
for i,t in enumerate(L):
    s,sr=k.create(t,voice='am_michael',speed=1.08,lang='en-us')
    sf.write(f'vo{i}.wav',s,sr); d.append(len(s)/sr); print(i,round(len(s)/sr,2))
json.dump(d,open('vo.json','w'))
