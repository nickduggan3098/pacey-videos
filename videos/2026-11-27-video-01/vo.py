import soundfile as sf, numpy as np, json
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/voice/kokoro-v1.0.onnx','/home/claude/voice/voices-v1.0.bin')
L=["You swore you would stay ahead of it.",
"Then class ran long, and the due dates piled up.",
"I plan your day around your classes.",
"Running late? Say so. I redraw it, and you approve.",
"Then I move you through it, one task at a time.",
"Technology that is on your side. Comment pip below, and I will send you the waitlist link."]
d=[]
for i,t in enumerate(L):
    s,sr=k.create(t,voice='af_heart',speed=1.0,lang='en-us')
    sf.write(f'vo{i}.wav',s,sr); d.append(len(s)/sr); print(i,round(len(s)/sr,2))
json.dump(d,open('vo.json','w'))
