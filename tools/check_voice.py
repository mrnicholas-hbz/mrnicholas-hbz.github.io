import json, re, sys, difflib, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
D=sys.argv[1]
m=WhisperModel("small.en",device="cpu",compute_type="int8")
tl=json.load(open(D+'/timeline.json'))
v,sr=sf.read(D+'/voice.wav')
x=np.interp(np.arange(0,len(v),sr/16000),np.arange(len(v)),v).astype(np.float32)
norm=lambda s: re.sub(r"[^a-z0-9 ]","",s.lower().replace("-"," ")).split()
bad=0
for sc in tl["scenes"]:
    for l in sc["lines"]:
        seg=x[int(l["start"]*16000):int(l["end"]*16000)+1600]
        heard=" ".join(s.text for s in m.transcribe(seg,language="en",beam_size=5)[0])
        a,b=norm(l["spoken"]),norm(heard)
        r=difflib.SequenceMatcher(None,a,b).ratio()
        flag="  <-- CHECK" if r<0.9 else ""
        if flag: bad+=1
        print(f"{r:.2f} {heard.strip()}{flag}")
print("lines to check:",bad)
