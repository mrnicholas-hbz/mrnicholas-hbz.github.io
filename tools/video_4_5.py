"""Lesson 4-5 The Coordinate Plane — video script + scenes. Book pp. 225–232."""
TAG = "Lesson 4-5 · The Coordinate Plane"
TITLE = ("Module 4 · Lesson 4-5", "The Coordinate Plane")

SCENES = [
    ("title", [
        ("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
        ("Today is lesson four five. The coordinate plane. Let's go!", "Today: Lesson 4-5. The Coordinate Plane. Let's go!", None, 1.04),
    ]),
    ("plane", [
        ("The coordinate plane is two number lines. The x axis goes left and right.", "Two number lines: the x-axis goes left and right.", "x", 1.0),
        ("The y axis goes up and down. They cross at zero. That's the origin.", "The y-axis goes up and down. They cross at the origin (0, 0).", "y", 1.0),
        ("The axes make four quadrants. One, two, three, and four!", "The axes make four quadrants: I, II, III and IV!", "quads", 1.0),
    ]),
    ("quad", [
        ("Example one. Where is the point, negative three fourths, one and one half?", "Example 1. Where is (−3/4, 1 1/2)?", "pt", 1.0),
        ("X is negative. Y is positive. Negative, positive is quadrant two!", "x is negative, y is positive. (−, +) is Quadrant II!", "ans", 1.0),
    ]),
    ("name", [
        ("Example three. What ordered pair names point D?", "Example 3. What ordered pair names point D?", "pt", 1.0),
        ("Start at the origin. Move right one and one half. That's x.", "Start at the origin. Move right 1 1/2. That's x.", "mx", 0.98),
        ("Then move down one. That's y. So, D is one and one half, negative one!", "Then move down 1. That's y. D(1 1/2, −1)!", "my", 1.0),
    ]),
    ("graph", [
        ("Example five. Graph point N. Negative two and one half, negative three and one half.", "Example 5. Graph N(−2 1/2, −3 1/2).", None, 1.0),
        ("X is negative, so move left two and one half.", "x is negative: move left 2 1/2.", "mx", 1.0),
        ("Y is negative, so move down three and one half. Dot!", "y is negative: move down 3 1/2. Dot!", "my", 1.0),
    ]),
    ("turn", [
        ("Okay, your turn! Which quadrant is the point, negative two and one half, negative two and one half?", "Your turn! Which quadrant is (−2 1/2, −2 1/2)?", None, 1.02),
        ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0),
    ]),
    ("answer", [
        ("Is it quadrant two? Nope! In quadrant two, y is positive.", "Is it Quadrant II? No! In Quadrant II, y is positive.", "wrong", 1.02),
        ("It's quadrant three! Negative, negative is quadrant three.", "It's Quadrant III! (−, −) is Quadrant III.", "right", 1.02),
    ]),
    ("outro", [
        ("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
        ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04),
    ]),
]

TURN = {"q1": "Which quadrant is the point", "q2": "(−2 1/2, −2 1/2)?",
        "opts": [("A", "II"), ("B", "III"), ("C", "IV")], "wrong": "A", "right": "B",
        "note": "(−, −) is Quadrant III"}

from vkit import *
import vkit

CX, CY, U = 300, 378, 37   # plane centre and unit (−5..5 fits in the board)


def plane(c, pts=(), quads=0.0, grid=1.0):
    return D.coord_plane(c, CX, CY, U, -5, 5, points=pts, quad_labels=quads > 0, label_size=17, grid_alpha=grid, quad_alpha=quads)


def s_plane(c, t, sc):
    heading(c, "The Coordinate Plane", t, sc)
    kx = since(t, cue_time(sc, "x")); ky = since(t, cue_time(sc, "y")); kq = since(t, cue_time(sc, "quads"))
    px, py = plane(c, quads=ease(kq * 1.5) if kq > 0 else 0, grid=0.25 + 0.75 * ease(kx * 2) if kx > 0 else 0.25)
    if kx > 0 and ky < 0:
        c.set_source_rgba(*D.POS, 0.5 + 0.5 * abs(math.sin(kx * 4))); c.set_line_width(9); c.move_to(px(-5), py(0)); c.line_to(px(5), py(0)); c.stroke()
        T(c, "x-axis", px(5) - 20, py(0) - 16, 26, D.POS, anchor="r")
    if ky > 0:
        c.set_source_rgba(*D.NEG, 0.5 + 0.5 * abs(math.sin(ky * 4)) if kq < 0 else 0.0); c.set_line_width(9); c.move_to(px(0), py(5)); c.line_to(px(0), py(-5)); c.stroke()
        pop_dot(c, px(0), py(0), 11, GOLD, ky - 1.2)
        if ky > 1.2: T(c, "origin (0, 0)", px(0) + 16, py(0) - 14, 24, DARK, anchor="l", alpha=ease((ky - 1.2) * 3))


def s_quad(c, t, sc):
    heading(c, "Example 1 · Which Quadrant?", t, sc)
    k = since(t, cue_time(sc, "pt")); ka = since(t, cue_time(sc, "ans"))
    plane(c, [(-0.75, 1.5, "(−3/4, 1 1/2)", D.NEG, ease(k * 3) if k > 0 else 0, "l")], quads=ease(ka * 2) if ka > 0 else 0)
    if ka > 0:
        c.save(); scale_at(c, 690, 360, back(min(1, ka * 2.5)))
        T(c, "(−, +)", 690, 330, 48, INK); T(c, "Quadrant II", 690, 400, 46, GREEN); c.restore()


def path_scene(c, t, sc, target, label, color):
    kp = since(t, cue_time(sc, "pt")) if cue_time(sc, "pt") is not None else -1
    kx = since(t, cue_time(sc, "mx")); ky = since(t, cue_time(sc, "my"))
    tx_, ty_ = target
    a = 0
    if kp > 0 and kx < 0: a = ease(kp * 3)
    if ky > 1.0 or (kp > 0 and kx < 0): a = 1 if ky > 1.0 else a
    px, py = plane(c, [(tx_, ty_, label, color, a if (kx < 0 or ky > 1.0) else 0, "l" if tx_ < 0 else "r")])
    c.set_line_width(7); c.set_dash([12, 7])
    if kx > 0:
        T(c, ("right " if tx_ > 0 else "left ") + fmt((abs(tx_),))[0], 690, 250, 34, DARK, alpha=ease(kx * 3))
    if ky > 0:
        T(c, ("up " if ty_ > 0 else "down ") + fmt((abs(ty_),))[0], 690, 305, 34, color, alpha=ease(ky * 3))
    if kx > 0:
        p = ease(kx * 1.0); c.set_source_rgb(*DARK)
        c.move_to(px(0), py(0)); c.line_to(px(0) + (px(tx_) - px(0)) * p, py(0)); c.stroke()
    if ky > 0:
        p = ease(ky * 1.0); c.set_source_rgb(*color)
        c.move_to(px(tx_), py(0)); c.line_to(px(tx_), py(0) + (py(ty_) - py(0)) * p); c.stroke()
        if ky > 1.0: pop_dot(c, px(tx_), py(ty_), 12, color, ky - 1.0)
    c.set_dash([])
    if ky > 1.2:
        name = f"{label}(" + ", ".join(f for f in fmt(target)) + ")"
        T(c, name, 705, 390, 34, GREEN, alpha=ease((ky - 1.2) * 3))


def fmt(pt):
    out = []
    for v in pt:
        s = "−" if v < 0 else ""; v = abs(v); w = int(v); f = v - w
        out.append(s + (f"{w} 1/2" if abs(f - 0.5) < 1e-9 and w else ("1/2" if abs(f - 0.5) < 1e-9 else str(w))))
    return out


def s_name(c, t, sc):
    heading(c, "Example 3 · Name Point D", t, sc)
    path_scene(c, t, sc, (1.5, -1), "D", D.POS)


def s_graph(c, t, sc):
    heading(c, "Example 5 · Graph N", t, sc)
    path_scene(c, t, sc, (-2.5, -3.5), "N", D.NEG)


SCENE_FN = {"plane": s_plane, "quad": s_quad, "name": s_name, "graph": s_graph}
