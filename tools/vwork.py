"""Generic 'worked example' scenes for the lesson videos.
A lesson module defines WORK = {scene_id: {"head": str, "prob": str or [str], "lines": [(cue, text, color[, size])],
"ans": (cue, text) or None, "draw": optional fn(c, t, sc)}} and sets SCENE_FN = vwork.make(WORK).
Lines appear when their cue starts (cue None = with the problem)."""
from vkit import *

CXB = (BX0 + BX1) / 2
COL = {"ink": INK, "dark": DARK, "green": GREEN, "red": D.NEG, "blue": D.POS, "terra": TERRA, "gold": GOLD}


def _col(x): return COL.get(x, x) if isinstance(x, str) else x


def work_scene(W):
    def fn(c, t, sc):
        heading(c, W["head"], t, sc)
        a0 = ease((t - sc["start"] - 0.2) * 3)
        prob = W.get("prob") or []
        if isinstance(prob, str): prob = wrap(c, prob, W.get("psize", 32), 780)
        ps = W.get("psize", 32); y = BY0 + 100 + ps
        for s in prob:
            T(c, s, CXB, y, ps, INK, alpha=a0); y += ps + 14
        if W.get("draw"): W["draw"](c, t, sc)
        y = W.get("y0", y + 50)
        gap = W.get("gap", 60)
        for ln in W.get("lines", []):
            cue, text, col = ln[:3]; size = ln[3] if len(ln) > 3 else 36
            k = 1 if cue is None else since(t, cue_time(sc, cue))
            if k > 0:
                a = ease(k * 3)
                T(c, text, CXB, y + 14 * (1 - a), size, _col(col), alpha=a)
            y += gap
        if W.get("ans"):
            cue, text = W["ans"]
            k = since(t, cue_time(sc, cue))
            if k > 0:
                ya = W.get("ans_y", y + 40)
                c.save(); scale_at(c, CXB, ya - 15, back(min(1, k * 2.5)))
                w = T(c, text, CXB, ya, W.get("asize", 46), GREEN, alpha=0)
                c.set_source_rgba(*GREEN, 0.10); rrect(c, CXB - w / 2 - 26, ya - 50, w + 52, 70, 18); c.fill()
                c.set_source_rgba(*GREEN, 0.9); c.set_line_width(3); rrect(c, CXB - w / 2 - 26, ya - 50, w + 52, 70, 18); c.stroke()
                T(c, text, CXB, ya, W.get("asize", 46), GREEN)
                c.restore()
    return fn


def make(WORK):
    return {k: work_scene(v) for k, v in WORK.items()}
