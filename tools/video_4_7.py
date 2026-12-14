"""Lesson 4-7 Absolute Value and Distance — video script + scenes. Book pp. 245–250."""
TAG = "Lesson 4-7 · Absolute Value and Distance"
TITLE = ("Module 4 · Lesson 4-7", "Absolute Value and Distance")

SCENES = [
    ("title", [
        ("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
        ("Today is lesson four seven. Absolute value and distance. Let's go!", "Today: Lesson 4-7. Absolute Value and Distance. Let's go!", None, 1.04),
    ]),
    ("diff", [
        ("How far apart are these points? Negative four, two. And one, two.", "How far apart are (−4, 2) and (1, 2)?", "pt", 1.0),
        ("The y is the same. So, we look at x. Find each absolute value.", "Same y, so look at x. Find each absolute value.", "abs", 1.0),
        ("Four and one. The points are in different quadrants, so we add!", "|−4| = 4 and |1| = 1. Different quadrants: ADD!", "op", 1.0),
        ("Four plus one is five. They are five units apart!", "4 + 1 = 5 units!", "ans", 1.0),
    ]),
    ("same", [
        ("Now these points. Negative five, negative four. And negative one, negative four.", "Now (−5, −4) and (−1, −4).", "pt", 1.0),
        ("Same y again. The absolute values are five and one.", "Same y. |−5| = 5 and |−1| = 1.", "abs", 1.0),
        ("This time, both points are in the same quadrant. So, we subtract!", "Same quadrant: SUBTRACT!", "op", 1.0),
        ("Five minus one is four. Four units!", "5 − 1 = 4 units!", "ans", 1.0),
    ]),
    ("vert", [
        ("This works up and down too. Two, one. And two, negative four.", "Up and down too: (2, 1) and (2, −4).", "pt", 1.0),
        ("Now x is the same. So, we look at y. One and four.", "Same x, so look at y. |1| = 1 and |−4| = 4.", "abs", 1.0),
        ("Different quadrants, so we add.", "Different quadrants: ADD.", "op", 1.0),
        ("One plus four is five units. And remember, distance is never negative!", "1 + 4 = 5 units. Distance is never negative!", "ans", 1.0),
    ]),
    ("turn", [
        ("Okay, your turn! How far apart are three, four, and three, negative two?", "Your turn! How far apart are (3, 4) and (3, −2)?", None, 1.02),
        ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0),
    ]),
    ("answer", [
        ("Is it two? Nope! Those points are in different quadrants. Don't subtract.", "Is it 2? No! Different quadrants. Don't subtract.", "wrong", 1.02),
        ("The answer is six! Four plus two is six units.", "It's 6! 4 + 2 = 6 units.", "right", 1.02),
    ]),
    ("outro", [
        ("Amazing work, everyone! That's the end of module four!", "Amazing work, everyone! That's the end of Module 4!", "cheer", 1.06),
        ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04),
    ]),
]

TURN = {"q1": "How far apart are", "q2": "(3, 4) and (3, −2)?",
        "opts": [("A", "2"), ("B", "6"), ("C", "7")], "wrong": "A", "right": "B",
        "note": "different quadrants: 4 + 2 = 6"}

from vkit import *
import vkit

CX, CY, U = 300, 378, 37


def n(v): return ("−" if v < 0 else "") + str(abs(v))


def dist_scene(c, t, sc, P, Q, op_text, ans_text):
    kp = since(t, cue_time(sc, "pt")); ka = since(t, cue_time(sc, "abs"))
    ko = since(t, cue_time(sc, "op")); kr = since(t, cue_time(sc, "ans"))
    px, py = D.coord_plane(c, CX, CY, U, -5, 5, label_size=17)
    horiz = P[1] == Q[1]
    if kr > 0:  # distance bar grows
        p = ease(kr * 1.3)
        c.set_source_rgba(*GREEN, 0.85); c.set_line_width(11)
        c.move_to(px(P[0]), py(P[1])); c.line_to(px(P[0]) + (px(Q[0]) - px(P[0])) * p, py(P[1]) + (py(Q[1]) - py(P[1])) * p); c.stroke()
    if ka > 0:
        for i, (R, col_) in enumerate(((P, D.NEG), (Q, D.POS))):
            k = ka - i * 0.6
            if k <= 0: continue
            p = ease(k * 1.5); c.set_source_rgb(*col_); c.set_line_width(5); c.set_dash([9, 6])
            if horiz:
                y = py(R[1]) + (22 if i == 0 else -22)
                c.move_to(px(0), y); c.line_to(px(0) + (px(R[0]) - px(0)) * p, y); c.stroke(); c.set_dash([])
                if k > 0.6: T(c, "|" + n(R[0]) + "|", (px(0) + px(R[0])) / 2, y + (28 if i == 0 else -10), 22, col_, alpha=ease((k - 0.6) * 3))
            else:
                x = px(R[0]) + (22 if i == 0 else -22)
                c.move_to(x, py(0)); c.line_to(x, py(0) + (py(R[1]) - py(0)) * p); c.stroke(); c.set_dash([])
                if k > 0.6: T(c, "|" + n(R[1]) + "|", x + (12 if i == 0 else -12), (py(0) + py(R[1])) / 2 + 8, 22, col_, anchor="l" if i == 0 else "r", alpha=ease((k - 0.6) * 3))
    for i, (R, col_) in enumerate(((P, D.NEG), (Q, D.POS))):
        pop_dot(c, px(R[0]), py(R[1]), 12, col_, kp - i * 0.4)
    if kp > 0:
        T(c, f"({n(P[0])}, {n(P[1])})", 690, 200, 30, D.NEG, alpha=ease(kp * 3))
        T(c, f"({n(Q[0])}, {n(Q[1])})", 690, 245, 30, D.POS, alpha=ease((kp - 0.4) * 3) if kp > 0.4 else 0)
    if ko > 0:
        c.save(); scale_at(c, 690, 310, back(min(1, ko * 2.5))); T(c, op_text, 690, 315, 34, DARK); c.restore()
    if kr > 0:
        c.save(); scale_at(c, 690, 380, back(min(1, kr * 2.5))); T(c, ans_text, 690, 385, 40, GREEN); c.restore()


def s_diff(c, t, sc):
    heading(c, "Different Quadrants: ADD", t, sc)
    dist_scene(c, t, sc, (-4, 2), (1, 2), "4 + 1", "= 5 units")


def s_same(c, t, sc):
    heading(c, "Same Quadrant: SUBTRACT", t, sc)
    dist_scene(c, t, sc, (-5, -4), (-1, -4), "5 − 1", "= 4 units")


def s_vert(c, t, sc):
    heading(c, "Vertical Distance · Same x", t, sc)
    dist_scene(c, t, sc, (2, 1), (2, -4), "1 + 4", "= 5 units")


SCENE_FN = {"diff": s_diff, "same": s_same, "vert": s_vert}
