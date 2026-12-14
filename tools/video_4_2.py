"""Lesson 4-2 Opposites and Absolute Value — video script + scenes. Book pp. 199–202."""
TAG = "Lesson 4-2 · Opposites and Absolute Value"
TITLE = ("Module 4 · Lesson 4-2", "Opposites and Absolute Value")

SCENES = [
    ("title", [
        ("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
        ("Today is lesson four two. Opposites, and absolute value. Let's go!", "Today: Lesson 4-2. Opposites and Absolute Value. Let's go!", None, 1.04),
    ]),
    ("opp", [
        ("Look at two, and negative two.", "Look at 2 and −2.", "dots", 1.0),
        ("They are both two units from zero, but in opposite directions.", "Both are 2 units from 0, in opposite directions.", "bars", 0.98),
        ("So, two and negative two are opposites!", "So 2 and −2 are opposites!", "word", 1.02),
        ("And zero? Zero is its own opposite.", "And 0? Zero is its own opposite.", "zero", 1.0),
    ]),
    ("ex1", [
        ("Example one. Find the opposite, of negative five.", "Example 1. Find −(−5), the opposite of −5.", None, 1.0),
        ("Negative five is five units to the left of zero.", "−5 is 5 units to the left of 0.", "dot", 0.98),
        ("Jump to five units on the right. The answer is five!", "Go 5 units to the right. −(−5) = 5!", "arc", 1.02),
    ]),
    ("sand", [
        ("Example two. A sandcastle is seventeen inches tall.", "Example 2. A sandcastle is 17 inches tall.", "castle", 1.0),
        ("The moat is just as deep. Deep means below zero.", "The moat is just as deep. Deep means below 0.", "moat", 1.0),
        ("So, the moat is negative seventeen. Seventeen and negative seventeen are opposites.", "So the moat is −17. 17 and −17 are opposites.", "label", 1.0),
    ]),
    ("absval", [
        ("Now, absolute value. It is the distance from a number to zero.", "Absolute value is the distance from a number to 0.", "line", 1.0),
        ("Four is four units from zero. Negative four is also four units from zero.", "4 is 4 units from 0. −4 is also 4 units from 0.", "bars", 0.98),
        ("So, the absolute value of both is four. Distance is never negative!", "So |4| = 4 and |−4| = 4. Distance is never negative!", "sym", 1.0),
    ]),
    ("cave", [
        ("Example four. A cave explorer is at negative one hundred fifty feet.", "Example 4. A cave explorer is at −150 feet.", "dot", 1.0),
        ("How far did she travel? Find the absolute value. One hundred fifty feet!", "How far did she travel? |−150| = 150 feet!", "dist", 1.0),
    ]),
    ("turn", [
        ("Okay, your turn! A coin falls into a well. It is at negative thirty two feet.", "Your turn! A coin is at −32 feet in a well.", None, 1.02),
        ("How many feet did it fall? Pause the video, and think!", "How many feet did it fall? Pause the video and think!", "countdown", 1.0),
    ]),
    ("answer", [
        ("Is it negative thirty two? Nope! Distance is never negative.", "Is it −32? No! Distance is never negative.", "wrong", 1.02),
        ("It's thirty two feet! The absolute value of negative thirty two is thirty two.", "It's 32 feet! |−32| = 32.", "right", 1.02),
    ]),
    ("outro", [
        ("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
        ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04),
    ]),
]

TURN = {"q1": "A coin is at −32 feet in a well.", "q2": "How many feet did it fall?",
        "opts": [("A", "−32"), ("B", "32"), ("C", "0")], "wrong": "A", "right": "B",
        "note": "Distance is never negative"}

# ------------------------------------------------------------------ scenes
from vkit import *
import vkit


def arc(c, x0, x1, y, h, col, k):
    """animated arc from x0 to x1 above y; k in 0..1"""
    if k <= 0: return
    n = 40; c.set_source_rgb(*col); c.set_line_width(6)
    pts = []
    for i in range(int(n * min(1, k)) + 1):
        u = i / n; x = (1 - u) ** 3 * x0 + 3 * (1 - u) ** 2 * u * x0 + 3 * (1 - u) * u ** 2 * x1 + u ** 3 * x1
        yy = (1 - u) ** 3 * y + 3 * (1 - u) ** 2 * u * (y - h) + 3 * (1 - u) * u ** 2 * (y - h) + u ** 3 * y
        pts.append((x, yy))
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()


def s_opp(c, t, sc):
    heading(c, "Opposites", t, sc)
    y = 380
    pos = D.number_line(c, 60, 850, y, -5, 5, label_size=30)
    k = since(t, cue_time(sc, "dots"))
    pop_dot(c, pos(-2), y, 16, D.NEG, k); pop_dot(c, pos(2), y, 16, D.POS, k - 0.3)
    k = since(t, cue_time(sc, "bars"))
    if k > 0:
        p = ease(k * 1.2)
        for a, col in ((-2, D.NEG), (2, D.POS)):
            c.set_source_rgb(*col); c.set_line_width(8); c.move_to(pos(0), y - 60); c.line_to(pos(0) + (pos(a) - pos(0)) * p, y - 60); c.stroke()
            T(c, "2 units", (pos(0) + pos(a)) / 2, y - 80, 28, col, alpha=p)
    k = since(t, cue_time(sc, "word"))
    if k > 0:
        c.save(); scale_at(c, 454, 220, back(min(1, k * 2.5))); T(c, "2 and −2 are opposites", 454, 230, 44, DARK); c.restore()
    k = since(t, cue_time(sc, "zero"))
    if k > 0:
        a = ease(k * 2.5)
        c.set_source_rgba(*D.GREY, a); c.set_line_width(5); c.new_sub_path(); c.arc(pos(0), y + 22, 40 * back(min(1, k * 2.5)), 0, 6.2832); c.stroke()
        T(c, "0 is its own opposite", pos(0), y + 130, 30, D.GREY, alpha=a)


def s_ex1(c, t, sc):
    heading(c, "Example 1 · Find −(−5)", t, sc)
    y = 400
    pos = D.number_line(c, 60, 850, y, -6, 6, label_size=26)
    k = since(t, cue_time(sc, "dot"))
    pop_dot(c, pos(-5), y, 16, D.NEG, k)
    if k > 0:
        c.set_source_rgba(*D.NEG, ease(k * 2)); c.set_line_width(7); c.move_to(pos(0), y + 70); c.line_to(pos(-5), y + 70); c.stroke()
        T(c, "5 units", (pos(0) + pos(-5)) / 2, y + 105, 28, D.NEG, alpha=ease(k * 2))
    k = since(t, cue_time(sc, "arc"))
    if k > 0:
        arc(c, pos(-5), pos(5), y - 20, 190, D.DARK, ease(k * 0.9))
        pop_dot(c, pos(5), y, 16, D.POS, k - 1.1)
        if k > 1.1: T(c, "−(−5) = 5", 454, 210, 52, D.POS, alpha=ease((k - 1.1) * 3))


def s_sand(c, t, sc):
    heading(c, "Example 2 · The Sandcastle", t, sc)
    ox, oy = 80, 165
    c.save(); c.rectangle(ox, oy, 760, 415); c.clip()
    c.set_source_rgb(0.82, 0.91, 0.98); c.rectangle(ox, oy, 760, 230); c.fill()
    c.set_source_rgb(0.93, 0.83, 0.62); c.rectangle(ox, oy + 230, 760, 210); c.fill()
    k = since(t, cue_time(sc, "castle"))
    if k > 0:
        h = 150 * ease(k * 1.5)
        c.set_source_rgb(0.84, 0.70, 0.45); c.rectangle(ox + 360, oy + 230 - h, 170, h); c.fill()
        if k > 0.6:
            for i in range(4): c.rectangle(ox + 360 + i * 47, oy + 230 - h - 28, 30, 30); c.fill()
    k2 = since(t, cue_time(sc, "moat"))
    if k2 > 0:
        d = 150 * ease(k2 * 1.5)
        c.set_source_rgb(0.55, 0.70, 0.88); c.rectangle(ox + 290, oy + 230, 55, d); c.fill(); c.rectangle(ox + 545, oy + 230, 55, d); c.fill()
    c.restore()
    ax = ox + 120
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(ax, oy + 40); c.line_to(ax, oy + 420); c.stroke()
    for yy, lab, col, cue in ((oy + 80, "17", D.POS, "castle"), (oy + 230, "0", D.GREY, None), (oy + 380, "−17", D.NEG, "label")):
        if cue and since(t, cue_time(sc, cue)) < 0: continue
        c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(ax - 16, yy); c.line_to(ax + 16, yy); c.stroke()
        T(c, lab, ax - 26, yy + 12, 36, col, anchor="r")
    k = since(t, cue_time(sc, "label"))
    if k > 0:
        T(c, "17 and −17 are opposites", 520, oy + 410, 32, DARK, alpha=ease(k * 2))


def s_absval(c, t, sc):
    heading(c, "Absolute Value = Distance from 0", t, sc)
    y = 380
    reveal = ease((t - cue_time(sc, "line")) * 1.2)
    c.save(); c.rectangle(BX0, 0, 60 + reveal * 800, H); c.clip()
    pos = D.number_line(c, 60, 850, y, -5, 5, label_size=30); c.restore()
    k = since(t, cue_time(sc, "bars"))
    if k > 0:
        for i, (a, col) in enumerate(((4, D.POS), (-4, D.NEG))):
            kk = k - i * 1.2
            if kk <= 0: continue
            p = ease(kk * 1.2)
            pop_dot(c, pos(a), y, 16, col, kk)
            c.set_source_rgb(*col); c.set_line_width(8); c.move_to(pos(0), y - 60); c.line_to(pos(0) + (pos(a) - pos(0)) * p, y - 60); c.stroke()
            T(c, "4 units", (pos(0) + pos(a)) / 2, y - 80, 28, col, alpha=p)
    k = since(t, cue_time(sc, "sym"))
    if k > 0:
        c.save(); scale_at(c, 454, 520, back(min(1, k * 2.5)))
        T(c, "|4| = 4      |−4| = 4", 454, 535, 46, TERRA); c.restore()


def s_cave(c, t, sc):
    heading(c, "Example 4 · The Cave Explorer", t, sc)
    ox, oy = 120, 160
    c.save(); c.rectangle(ox, oy, 680, 425); c.clip()
    c.set_source_rgb(0.82, 0.91, 0.98); c.rectangle(ox, oy, 680, 80); c.fill()
    c.set_source_rgb(0.55, 0.47, 0.40); c.rectangle(ox, oy + 80, 680, 370); c.fill()
    c.set_source_rgb(0.30, 0.24, 0.20); c.move_to(ox + 330, oy + 80); c.curve_to(ox + 290, oy + 250, ox + 430, oy + 330, ox + 400, oy + 450); c.line_to(ox + 520, oy + 450); c.curve_to(ox + 560, oy + 330, ox + 430, oy + 230, ox + 470, oy + 80); c.fill()
    c.restore()
    ax = ox + 120; ys, yd = oy + 80, oy + 390
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(ax, oy + 20); c.line_to(ax, oy + 420); c.stroke()
    c.set_line_width(4); c.move_to(ax - 16, ys); c.line_to(ax + 16, ys); c.stroke()
    T(c, "0", ax - 26, ys + 12, 34, D.GREY, anchor="r"); T(c, "sea level", ax + 26, ys - 12, 26, INK, anchor="l")
    k = since(t, cue_time(sc, "dot"))
    if k > 0:
        c.set_source_rgb(*INK); c.move_to(ax - 16, yd); c.line_to(ax + 16, yd); c.stroke()
        pop_dot(c, ax, yd, 16, D.NEG, k)
        T(c, "−150", ax - 26, yd + 14, 38, D.NEG, anchor="r", alpha=ease(k * 3))
    k = since(t, cue_time(sc, "dist"))
    if k > 0:
        p = ease(k * 1.2)
        c.set_source_rgb(1, 0.85, 0.35); c.set_line_width(8); c.move_to(ax + 45, ys); c.line_to(ax + 45, ys + (yd - ys) * p); c.stroke()
        T(c, "|−150| = 150 ft", ax + 70, (ys + yd) / 2 + 10, 38, (1, 0.88, 0.4), anchor="l", alpha=p)


SCENE_FN = {"opp": s_opp, "ex1": s_ex1, "sand": s_sand, "absval": s_absval, "cave": s_cave}
