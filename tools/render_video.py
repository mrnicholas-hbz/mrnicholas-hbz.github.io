"""Render a lesson video: python3 render_video.py OUTDIR OUT.mp4 LESSON_MODULE [still times...]
LESSON_MODULE (e.g. video_4_2) holds SCENES, TAG, TITLE, TURN and SCENE_FN."""
import sys, os, subprocess, importlib
sys.path.insert(0, os.path.dirname(__file__))
import cairocffi as cairo
import vkit
d, OUTMP4, MOD = sys.argv[1], sys.argv[2], sys.argv[3]
STILLS = sys.argv[4:]
L = importlib.import_module(MOD)
vkit.init(d, L)
W, H, FPS = vkit.W, vkit.H, vkit.FPS
frame = vkit.frame
surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
ctx = cairo.Context(surf)
if STILLS:
    for s in STILLS:
        t = float(s); frame(ctx, t, int(t * FPS)); surf.write_to_png(f"{d}/still_{s}.png")
    sys.exit()

nfr = int(vkit.DUR * FPS)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", d + "/mix.wav", "-c:v", "libx264", "-preset", "veryfast",
                       "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest",
                       "-movflags", "+faststart", OUTMP4], stdin=subprocess.PIPE)
for fi in range(nfr):
    frame(ctx, fi / FPS, fi)
    surf.flush()
    ff.stdin.write(bytes(surf.get_data()))
ff.stdin.close(); ff.wait()
print("video done", nfr, "frames")
