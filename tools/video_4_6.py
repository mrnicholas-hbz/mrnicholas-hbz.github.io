"""Lesson 4-6 Graph Reflections of Points — video script + scenes. Book pp. 237–241."""
TAG = "Lesson 4-6 · Graph Reflections of Points"
TITLE = ("Module 4 · Lesson 4-6", "Graph Reflections of Points")

SCENES = [
    ("title", [
        ("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
        ("Today is lesson four six. Reflections of points. Let's go!", "Today: Lesson 4-6. Graph Reflections of Points. Let's go!", None, 1.04),
    ]),
    ("mirror", [
        ("A reflection is like a mirror. Here is point A, at negative four, zero.", "A reflection is like a mirror. Here is A(−4, 0).", "pt", 1.0),
        ("The y axis is the mirror.", "The y-axis is the mirror.", "mirror", 1.0),
        ("Flip it! A prime is at four, zero. Same distance from the mirror.", "Flip it! A'(4, 0). Same distance from the mirror.", "flip", 1.0),
        ("Only x changed sign. Y stayed the same.", "Only x changed sign. y stayed the same.", "ans", 1.0),
    ]),
    ("xaxis", [
        ("Example one. Reflect A, negative three and one half, two, across the x axis.", "Example 1. Reflect A(−3 1/2, 2) across the x-axis.", "pt", 1.0),
        ("Now, the x axis is the mirror.", "Now the x-axis is the mirror.", "mirror", 1.0),
        ("Flip it down! X stays the same. Y changes sign.", "Flip it down! x stays the same. y changes sign.", "flip", 1.0),
        ("So, A prime is negative three and one half, negative two!", "A'(−3 1/2, −2)!", "ans", 1.0),
    ]),
    ("yaxis", [
        ("Example two. A fence post is at S, negative two, two.", "Example 2. A fence post is at S(−2, 2).", "pt", 1.0),
        ("Reflect it across the y axis.", "Reflect it across the y-axis.", "mirror", 1.0),
        ("Flip it over! X changes sign. Y stays the same.", "Flip it over! x changes sign. y stays the same.", "flip", 1.0),
        ("The new post is at two, two!", "The new post is at (2, 2)!", "ans", 1.0),
    ]),
    ("which", [
        ("Example three. A moves to A prime. Which axis is the mirror?", "Example 3. A moves to A'. Which axis is the mirror?", "pt", 1.0),
        ("Look! X changed sign. Y stayed the same.", "Look! x changed sign. y stayed the same.", "flip", 1.0),
        ("When x changes, the mirror is the y axis!", "x changes, so the mirror is the y-axis!", "ans", 1.0),
    ]),
    ("turn", [
        ("Okay, your turn! Reflect the point, four, negative three, across the y axis.", "Your turn! Reflect (4, −3) across the y-axis.", None, 1.02),
        ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0),
    ]),
    ("answer", [
        ("Is it four, three? Nope! That flips across the x axis.", "Is it (4, 3)? No! That flips across the x-axis.", "wrong", 1.02),
        ("It's negative four, negative three! X changes sign. Y stays the same.", "It's (−4, −3)! x changes sign. y stays the same.", "right", 1.02),
    ]),
    ("outro", [
        ("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
        ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04),
    ]),
]

TURN = {"q1": "Reflect (4, −3) across the y-axis.", "q2": "",
        "opts": [("A", "(4, 3)"), ("B", "(−4, −3)"), ("C", "(−4, 3)")], "wrong": "A", "right": "B",
        "note": "x changes sign, y stays"}

from vkit import *
import vkit

CX, CY, U = 300, 378, 37


def plane(c, pts=()):
    return D.coord_plane(c, CX, CY, U, -5, 5, points=pts, label_size=17)


def glow_axis(c, px, py, axis, k):
    if k <= 0: return
    c.set_source_rgba(*GOLD, (0.35 + 0.35 * abs(math.sin(k * 3))) * ease(k * 2)); c.set_line_width(14)
    if axis == "x": c.move_to(px(-5.3), py(0)); c.line_to(px(5.3), py(0))
    else: c.move_to(px(0), py(5.3)); c.line_to(px(0), py(-5.3))
    c.stroke()


def reflect_scene(c, t, sc, P, axis, lab, ans_lines, show_axis=True):
    kp = since(t, cue_time(sc, "pt")); km = since(t, cue_time(sc, "mirror")) if cue_time(sc, "mirror") is not None else -1
    kf = since(t, cue_time(sc, "flip")); ka = since(t, cue_time(sc, "ans"))
    Q = (P[0], -P[1]) if axis == "x" else (-P[0], P[1])
    px, py = plane(c)
    glow_axis(c, px, py, axis, km if show_axis else (kf if kf > 0 else -1))
    pop_dot(c, px(P[0]), py(P[1]), 12, D.NEG, kp)
    if kp > 0.3: T(c, lab, px(P[0]) + (-22 if P[0] < 0 else 22), py(P[1]) - 22, 24, D.NEG, alpha=ease((kp - 0.3) * 3))
    if kf > 0:
        p = ease(kf * 0.9)
        c.set_source_rgb(*DARK); c.set_line_width(5); c.set_dash([10, 7])
        c.move_to(px(P[0]), py(P[1])); c.line_to(px(P[0]) + (px(Q[0]) - px(P[0])) * p, py(P[1]) + (py(Q[1]) - py(P[1])) * p); c.stroke(); c.set_dash([])
        if kf > 1.1:
            pop_dot(c, px(Q[0]), py(Q[1]), 12, D.POS, kf - 1.1)
            T(c, lab + "'", px(Q[0]) + (-24 if Q[0] < 0 else 24), py(Q[1]) - 22, 24, D.POS, alpha=ease((kf - 1.1) * 3))
    if ka > 0:
        c.save(); scale_at(c, 680, 330, back(min(1, ka * 2.5)))
        for i, (s, col, size) in enumerate(ans_lines):
            T(c, s, 690, 225 + i * 56, size, col)
        c.restore()


def s_mirror(c, t, sc):
    heading(c, "A Point in a Mirror", t, sc)
    reflect_scene(c, t, sc, (-4, 0), "y", "A", [("A(−4, 0)", D.NEG, 30), ("becomes A'(4, 0)", INK, 30), ("x changes sign", GREEN, 36)])


def s_xaxis(c, t, sc):
    heading(c, "Example 1 · Across the x-axis", t, sc)
    reflect_scene(c, t, sc, (-3.5, 2), "x", "A", [("(x, y) becomes", INK, 30), ("(x, −y)", INK, 30), ("A'(−3 1/2, −2)", GREEN, 38)])


def s_yaxis(c, t, sc):
    heading(c, "Example 2 · Across the y-axis", t, sc)
    reflect_scene(c, t, sc, (-2, 2), "y", "S", [("(x, y) becomes", INK, 30), ("(−x, y)", INK, 30), ("S'(2, 2)", GREEN, 42)])


def s_which(c, t, sc):
    heading(c, "Example 3 · Which Axis?", t, sc)
    kp = since(t, cue_time(sc, "pt"))
    if kp > 0:
        T(c, "A(2 3/4, −4)", 680, 190, 30, D.NEG, alpha=ease(kp * 3))
        T(c, "A'(−2 3/4, −4)", 680, 235, 30, D.POS, alpha=ease(kp * 3))
    reflect_scene(c, t, sc, (2.75, -4), "y", "A", [("", INK, 30), ("", INK, 30), ("x changed sign", INK, 32), ("Mirror: y-axis", GREEN, 38)], show_axis=False)


SCENE_FN = {"mirror": s_mirror, "xaxis": s_xaxis, "yaxis": s_yaxis, "which": s_which}
