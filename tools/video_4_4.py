"""Lesson 4-4 Rational Numbers — video script + scenes. Book pp. 215–220."""
TAG = "Lesson 4-4 · Rational Numbers"
TITLE = ("Module 4 · Lesson 4-4", "Rational Numbers")

SCENES = [
    ("title", [
        ("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
        ("Today is lesson four four. Rational numbers. Let's go!", "Today: Lesson 4-4. Rational Numbers. Let's go!", None, 1.04),
    ]),
    ("what", [
        ("A rational number is any number you can write as a fraction.", "A rational number is any number you can write as a fraction.", "def", 1.0),
        ("So integers, fractions, and decimals are all rational numbers.", "Integers, fractions and decimals are all rational.", "kinds", 1.0),
    ]),
    ("graph", [
        ("Example one. Graph negative one fifth, negative zero point seven, two and three fifths, and negative one point eight.", "Example 1. Graph {−1/5, −0.7, 2 3/5, −1.8}.", None, 1.0),
        ("First, change the fractions to decimals. Negative one fifth is negative zero point two. Two and three fifths is two point six.", "Change fractions to decimals: −1/5 = −0.2 and 2 3/5 = 2.6.", "dec", 0.98),
        ("Now put a dot for each one!", "Now put a dot for each one!", "dots", 1.02),
    ]),
    ("cave", [
        ("Example two. The lowest point in a cave is negative fifty three point four meters.", "Example 2. The lowest point in a cave is −53.4 m.", "dot", 1.0),
        ("How far down is that? The absolute value. Fifty three point four meters!", "How far down? |−53.4| = 53.4 meters!", "abs", 1.0),
    ]),
    ("compare", [
        ("Example three. Compare negative zero point five one, and negative twelve over twenty five.", "Example 3. Compare −0.51 and −12/25.", None, 1.0),
        ("Negative twelve over twenty five is negative zero point four eight.", "−12/25 = −0.48.", "dec", 1.0),
        ("Negative zero point five one is farther left. So it is less!", "−0.51 is farther left. So −0.51 < −12/25!", "ineq", 1.0),
    ]),
    ("turn", [
        ("Okay, your turn! A pool is negative nine point seven five feet deep.", "Your turn! The deepest point of a pool is −9.75 feet.", None, 1.02),
        ("How deep is the pool? Pause the video, and think!", "How deep is the pool? Pause the video and think!", "countdown", 1.0),
    ]),
    ("answer", [
        ("Is it negative nine point seven five? Nope! Depth is a distance. It is never negative.", "Is it −9.75? No! Depth is a distance. It is never negative.", "wrong", 1.02),
        ("It's nine point seven five feet! The absolute value.", "It's 9.75 feet! |−9.75| = 9.75.", "right", 1.02),
    ]),
    ("outro", [
        ("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
        ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04),
    ]),
]

TURN = {"q1": "The deepest point of a pool is −9.75 feet.", "q2": "How deep is the pool?",
        "opts": [("A", "−9.75"), ("B", "9.75"), ("C", "0")], "wrong": "A", "right": "B",
        "note": "Depth is never negative"}

from vkit import *
import vkit


def dline(c, y, lo, hi, step, label_every):
    x0, x1 = 80, 830
    pos = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(x0 - 25, y); c.line_to(x1 + 25, y); c.stroke()
    n = round((hi - lo) / step)
    for i in range(n + 1):
        v = lo + i * step
        big = abs(v / label_every - round(v / label_every)) < 1e-9
        c.set_line_width(4 if big else 2); c.move_to(pos(v), y - (16 if big else 8)); c.line_to(pos(v), y + (16 if big else 8)); c.stroke()
        if big:
            lab = (f"{v:.1f}" if label_every < 1 else str(int(round(v)))).replace("-", "−")
            T(c, lab, pos(v), y + 46, 24, D.col(v) if abs(v) > 1e-9 else D.GREY, False)
    return pos


def s_what(c, t, sc):
    heading(c, "What Is a Rational Number?", t, sc)
    k = since(t, cue_time(sc, "def"))
    if k > 0:
        c.save(); scale_at(c, 454, 250, back(min(1, k * 2))); T(c, "a / b", 454, 270, 80, TERRA); c.restore()
        T(c, "a fraction (b is not 0)", 454, 320, 30, INK, False, alpha=ease(k * 2))
    k = since(t, cue_time(sc, "kinds"))
    for i, (txt, col) in enumerate((("−3", D.NEG), ("3/4", D.POS), ("2.6", D.POS), ("−1/5", D.NEG), ("0", D.GREY))):
        kk = k - i * 0.35
        if kk > 0:
            x = 150 + i * 150
            c.save(); scale_at(c, x, 450, back(min(1, kk * 3)))
            c.set_source_rgb(0.98, 0.96, 0.92); rrect(c, x - 62, 405, 124, 90, 18); c.fill()
            c.set_source_rgb(*col); c.set_line_width(4); rrect(c, x - 62, 405, 124, 90, 18); c.stroke()
            T(c, txt, x, 465, 42, col); c.restore()


def s_graph(c, t, sc):
    heading(c, "Example 1 · Graph a Set", t, sc)
    T(c, "{−1/5, −0.7, 2 3/5, −1.8}", 454, 210, 42, INK, alpha=ease((t - sc["start"] - 0.3) * 2))
    y = 390
    pos = dline(c, y, -2, 3, 0.1, 1)
    k = since(t, cue_time(sc, "dec"))
    if k > 0:
        T(c, "−1/5 = −0.2      2 3/5 = 2.6", 454, 290, 34, TERRA, alpha=ease(k * 2))
    k = since(t, cue_time(sc, "dots"))
    for i, (v, lab, up) in enumerate(((-0.2, "−1/5", True), (-0.7, "−0.7", False), (2.6, "2 3/5", True), (-1.8, "−1.8", True))):
        kk = k - i * 0.4
        pop_dot(c, pos(v), y, 14, D.col(v), kk)
        if kk > 0: T(c, lab, pos(v), y - 34 if up else y + 90, 28, D.col(v), alpha=ease(kk * 3))


def s_cave(c, t, sc):
    heading(c, "Example 2 · The Cave", t, sc)
    ox, oy = 160, 165
    c.save(); c.rectangle(ox, oy, 600, 420); c.clip()
    c.set_source_rgb(0.82, 0.91, 0.98); c.rectangle(ox, oy, 600, 70); c.fill()
    c.set_source_rgb(0.55, 0.47, 0.40); c.rectangle(ox, oy + 70, 600, 360); c.fill()
    c.set_source_rgb(0.30, 0.24, 0.20); c.move_to(ox + 280, oy + 70); c.curve_to(ox + 240, oy + 250, ox + 380, oy + 330, ox + 350, oy + 420); c.line_to(ox + 470, oy + 420); c.curve_to(ox + 500, oy + 330, ox + 380, oy + 230, ox + 420, oy + 70); c.fill()
    c.restore()
    ax = ox + 110; ys, yd = oy + 70, oy + 360
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(ax, oy + 20); c.line_to(ax, oy + 410); c.stroke()
    c.set_line_width(4); c.move_to(ax - 16, ys); c.line_to(ax + 16, ys); c.stroke()
    T(c, "0", ax - 24, ys + 12, 32, D.GREY, anchor="r")
    k = since(t, cue_time(sc, "dot"))
    if k > 0:
        c.set_source_rgb(*INK); c.move_to(ax - 16, yd); c.line_to(ax + 16, yd); c.stroke()
        pop_dot(c, ax, yd, 16, D.NEG, k); T(c, "−53.4", ax - 24, yd + 12, 32, D.NEG, anchor="r", alpha=ease(k * 3))
    k = since(t, cue_time(sc, "abs"))
    if k > 0:
        p = ease(k * 1.2)
        c.set_source_rgb(1, 0.85, 0.35); c.set_line_width(8); c.move_to(ax + 40, ys); c.line_to(ax + 40, ys + (yd - ys) * p); c.stroke()
        T(c, "|−53.4| = 53.4 m", ax + 62, (ys + yd) / 2 + 10, 36, (1, 0.88, 0.4), anchor="l", alpha=p)


def s_compare(c, t, sc):
    heading(c, "Example 3 · Compare", t, sc)
    T(c, "−0.51  ?  −12/25", 454, 215, 46, INK, alpha=ease((t - sc["start"] - 0.3) * 2))
    y = 380
    pos = dline(c, y, -0.6, -0.4, 0.01, 0.1)
    k = since(t, cue_time(sc, "dec"))
    if k > 0:
        T(c, "−12/25 = −0.48", 454, 290, 34, TERRA, alpha=ease(k * 2))
        pop_dot(c, pos(-0.48), y, 14, D.NEG, k); T(c, "−0.48", pos(-0.48), y - 32, 26, D.NEG, alpha=ease(k * 3))
    k = since(t, cue_time(sc, "ineq"))
    if k > 0:
        pop_dot(c, pos(-0.51), y, 14, D.NEG, k); T(c, "−0.51", pos(-0.51), y - 32, 26, D.NEG, alpha=ease(k * 3))
        c.save(); scale_at(c, 454, 520, back(min(1, (k - 0.8) * 2.5) if k > 0.8 else 0.01)); T(c, "−0.51 < −12/25", 454, 535, 50, D.NEG); c.restore()


SCENE_FN = {"what": s_what, "graph": s_graph, "cave": s_cave, "compare": s_compare}
