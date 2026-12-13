"""Generate voice per sentence (Kokoro am_echo), build timeline JSON + voice wav."""
import json, sys, importlib, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

mod, outdir = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.dirname(__file__))
S = importlib.import_module(mod)
V = "/home/claude/voices"
k = Kokoro(V + "/onnx/model.onnx", V + "/voices.npz")
SR = 24000
GAP_SENT, GAP_SCENE = 0.35, 0.7
PAUSE = {"countdown": 4.2}  # extra silence after a sentence with this cue

audio, t, timeline = [], 0.6, []
audio.append(np.zeros(int(0.6 * SR), np.float32))
for sid, lines in S.SCENES:
    scene = {"id": sid, "start": t, "lines": []}
    for spoken, cap, cue, spd in lines:
        a, sr = k.create(spoken, voice="am_echo", speed=spd, lang="en-us")
        a = a.astype(np.float32)
        # trim silence
        nz = np.where(np.abs(a) > 0.01)[0]
        if len(nz): a = a[max(0, nz[0] - 600): nz[-1] + 1200]
        d = len(a) / SR
        scene["lines"].append({"start": t, "end": t + d, "caption": cap, "cue": cue, "spoken": spoken})
        audio.append(a); t += d
        g = GAP_SENT + PAUSE.get(cue, 0)
        audio.append(np.zeros(int(g * SR), np.float32)); t += g
    audio.append(np.zeros(int(GAP_SCENE * SR), np.float32)); t += GAP_SCENE
    scene["end"] = t
    timeline.append(scene)
v = np.concatenate(audio)
v = v / max(1e-6, np.abs(v).max()) * 0.89
sf.write(outdir + "/voice.wav", v, SR)
json.dump({"duration": t + 0.6, "scenes": timeline}, open(outdir + "/timeline.json", "w"), indent=1)
print("duration", round(t, 1))
for s in timeline: print(s["id"], round(s["start"], 1), round(s["end"], 1))
