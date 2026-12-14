"""Build one Term 2 lesson from its spec module (e.g. L5_1).
python3 make_lesson.py L5_1 deck|voice|stills T...|render"""
import sys, os, subprocess, importlib, shutil, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
B = os.path.dirname(os.path.abspath(__file__))
mod, what = sys.argv[1], sys.argv[2]
M = importlib.import_module(mod)
lid = M.DECK["id"]
OUT = f"/home/claude/g6site/out/{lid}"; VD = OUT + "/video"; SITE = f"/home/claude/g6site/site/assets/{lid}"
run = lambda *a: subprocess.run([sys.executable, *a], cwd=B, check=True)

if what == "deck":
    import gdeck; gdeck.build(M.DECK)
    print("slides:", len(glob.glob(OUT + "/slides/*.jpg")))
elif what == "voice":
    os.makedirs(VD, exist_ok=True)
    subprocess.run([sys.executable, "voice.py", mod, VD], cwd=B, check=True, capture_output=True)
    r = subprocess.run([sys.executable, "check_voice.py", VD], cwd=B, capture_output=True, text=True)
    print("\n".join(l for l in r.stdout.splitlines() if "CHECK" in l))
    run("mix.py", VD)
    import json; tl = json.load(open(VD + "/timeline.json"))
    print({s["id"]: round(s["start"], 1) for s in tl["scenes"]}, "dur", round(tl["duration"], 1))
elif what == "stills":
    run("render_video.py", VD, "/tmp/x.mp4", mod, *sys.argv[3:])
elif what == "slides":
    if os.path.exists(SITE + "/slides"): shutil.rmtree(SITE + "/slides")
    shutil.copytree(OUT + "/slides", SITE + "/slides")
    pdf = glob.glob(OUT + "/*_Web_Slides.pdf")[0]
    shutil.copy(pdf, SITE + "/" + os.path.basename(pdf).replace("_Web_Slides", "_Slides"))
elif what == "render":
    os.makedirs(SITE, exist_ok=True)
    run("render_video.py", VD, SITE + "/video.mp4", mod)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "3", "-i", SITE + "/video.mp4", "-frames:v", "1", "-q:v", "3", SITE + "/poster.jpg"], check=True)
    if os.path.exists(SITE + "/slides"): shutil.rmtree(SITE + "/slides")
    shutil.copytree(OUT + "/slides", SITE + "/slides")
    pdf = glob.glob(OUT + "/*_Web_Slides.pdf")[0]
    shutil.copy(pdf, SITE + "/" + os.path.basename(pdf).replace("_Web_Slides", "_Slides"))
    print("assets:", os.listdir(SITE))
