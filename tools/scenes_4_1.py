"""Lesson 4-1 scenes."""
from vkit import *
import vkit

def s_bigidea(c, t, sc):
    heading(c, "The Big Idea: Integers", t, sc)
    T(c, "…  −3, −2, −1, 0, 1, 2, 3  …", 454, 200, 40, INK, alpha=ease((t - sc["start"] - 0.3) * 2))
    y = 360
    reveal = ease((t - cue_time(sc, "line")) * 1.2)
    c.save(); c.rectangle(BX0, 0, 60 + reveal * 800, H); c.clip()
    pos = D.number_line(c, 70, 840, y, -5, 5, label_size=30); c.restore()
    for cue, lo, hi, col, lab in (("neg", -5, -1, D.NEG, "less than 0"), ("pos", 1, 5, D.POS, "greater than 0")):
        k = since(t, cue_time(sc, cue))
        if k > 0:
            a = ease(k * 2.5)
            c.set_source_rgba(*col, 0.15 * a); rrect(c, pos(lo) - 30, y - 70, pos(hi) - pos(lo) + 60, 150, 18); c.fill()
            T(c, ("Negative " if lo < 0 else "Positive ") + "integers", (pos(lo) + pos(hi)) / 2, y - 90, 32, col, alpha=a)
            T(c, lab, (pos(lo) + pos(hi)) / 2, y + 130, 28, col, False, alpha=a)
    k = since(t, cue_time(sc, "zero"))
    if k > 0:
        a = ease(k * 2.5)
        c.set_source_rgba(*D.GREY, a); c.set_line_width(5); c.new_sub_path(); c.arc(pos(0), y + 22, 44 * back(min(1, k * 2.5)), 0, 2 * math.pi); c.stroke()
        T(c, "neither", pos(0), y + 130, 28, D.GREY, False, alpha=a)


def thermo(c, x, y, temp, col, city, k):
    if k <= 0: return
    c.save(); scale_at(c, x, y + 150, back(min(1, k * 2.5)))
    c.set_source_rgb(0.97, 0.97, 0.97); rrect(c, x - 170, y - 10, 340, 330, 26); c.fill()
    c.set_source_rgb(*col); c.set_line_width(5); rrect(c, x - 170, y - 10, 340, 330, 26); c.stroke()
    T(c, city, x, y + 40, 30, INK)
    T(c, temp, x, y + 170, 96, col)
    T(c, "positive" if col == D.POS else "negative", x, y + 260, 30, col, False)
    c.restore()


def s_temps(c, t, sc):
    heading(c, "Integers in Real Life", t, sc)
    thermo(c, 245, 170, "80°", D.POS, "Miami, Florida", since(t, cue_time(sc, "miami")))
    thermo(c, 665, 170, "−10°", D.NEG, "Caribou, Maine", since(t, cue_time(sc, "caribou")))


def s_football(c, t, sc):
    heading(c, "Example 1 · Football", t, sc)
    T(c, "A team has a 10-yard loss.", 454, 205, 34, INK, False, alpha=ease((t - sc["start"] - 0.3) * 2))
    y = 400
    pos = D.number_line(c, 60, 850, y, -12, 4, label_size=22)
    k = since(t, cue_time(sc, "arrow"))
    if k > 0:
        p = ease(k * 0.9)
        x0, x1 = pos(0), pos(0) + (pos(-10) - pos(0)) * p
        c.set_source_rgb(*D.NEG); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0, y - 70); c.line_to(x1, y - 70); c.stroke()
        c.move_to(x1 - 6, y - 70); c.line_to(x1 + 26, y - 88); c.line_to(x1 + 26, y - 52); c.close_path(); c.fill()
        if p > 0.98:
            pop_dot(c, pos(-10), y, 16, D.NEG, k - 1.1)
            T(c, "−10", pos(-10), y - 105, 56, D.NEG, alpha=ease((k - 1.1) * 3))
    k = since(t, cue_time(sc, "zero"))
    if k > 0:
        a = ease(k * 2.5)
        c.set_source_rgba(*D.GREY, a); c.set_line_width(5); c.new_sub_path(); c.arc(pos(0), y + 18, 36, 0, 2 * math.pi); c.stroke()
        T(c, "0 = no gain, no loss", pos(0) - 40, y + 120, 30, D.GREY, alpha=a)


def s_valley(c, t, sc):
    heading(c, "Death Valley", t, sc)
    ox, oy = 80, 120
    c.save(); c.rectangle(ox, oy + 50, 760, 410); c.clip()
    c.set_source_rgb(0.80, 0.90, 0.97); c.rectangle(ox, oy + 50, 760, 80); c.fill()
    c.set_source_rgb(0.86, 0.72, 0.55); c.rectangle(ox, oy + 130, 760, 330); c.fill()
    c.set_source_rgb(0.74, 0.58, 0.41)
    c.move_to(ox + 330, oy + 130); c.curve_to(ox + 400, oy + 520, ox + 640, oy + 520, ox + 720, oy + 130); c.fill()
    c.restore()
    ax = ox + 140
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(ax, oy + 60); c.line_to(ax, oy + 440); c.stroke()
    ys, yv = oy + 130, oy + 380
    c.set_line_width(4); c.move_to(ax - 18, ys); c.line_to(ax + 18, ys); c.stroke()
    T(c, "0", ax - 30, ys + 12, 34, D.GREY, anchor="r")
    T(c, "sea level", ax + 30, ys - 14, 28, INK, anchor="l")
    k = since(t, cue_time(sc, "dot"))
    if k > 0:
        c.set_source_rgb(*INK); c.move_to(ax - 18, yv); c.line_to(ax + 18, yv); c.stroke()
        pop_dot(c, ax, yv, 16, D.NEG, k)
        T(c, "−282", ax - 30, yv + 14, 44, D.NEG, anchor="r", alpha=ease(k * 3))
        c.set_dash([10, 8]); c.set_source_rgba(*D.NEG, ease(k * 2)); c.set_line_width(3)
        c.move_to(ax + 20, yv); c.line_to(ox + 520, yv); c.stroke(); c.set_dash([])
        T(c, "282 ft below", ox + 540, yv + 10, 30, D.NEG, anchor="l", alpha=ease(k * 2))
    k = since(t, cue_time(sc, "sea"))
    if k > 0:
        a = 0.5 + 0.5 * math.sin(k * 6)
        c.set_source_rgba(*GOLD, ease(k * 3)); c.set_line_width(7); c.move_to(ax + 8, ys); c.line_to(ox + 760, ys); c.stroke()


def s_graph(c, t, sc):
    heading(c, "Example 2 · Graph a Set", t, sc)
    T(c, "{−4, 2, −1}", 454, 215, 54, INK, alpha=ease((t - sc["start"] - 0.3) * 2))
    y = 390
    pos = D.number_line(c, 60, 850, y, -5, 5, label_size=30)
    for i, n in enumerate((-4, 2, -1)):
        ln = [l for l in sc["lines"] if l["cue"] == f"d{i}"][0]
        tdot = ln["end"] - 0.35
        # guide hop arrow while talking
        if ln["start"] <= t < tdot:
            p = ease((t - ln["start"]) / max(0.3, tdot - ln["start"]))
            xx = pos(0) + (pos(n) - pos(0)) * p
            c.set_source_rgba(*D.col(n), 0.9); c.set_line_width(5)
            c.move_to(pos(0), y - 30); c.curve_to(pos(0), y - 90, xx, y - 90, xx, y - 30); c.stroke()
        pop_dot(c, pos(n), y, 17, D.col(n), t - tdot)



SCENE_FN = {"bigidea": s_bigidea, "temps": s_temps, "football": s_football, "valley": s_valley, "graph": s_graph}
