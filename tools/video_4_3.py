"""Lesson 4-3 Compare and Order Integers — video script + scenes. Book pp. 205–210."""
TAG = "Lesson 4-3 · Compare and Order Integers"
TITLE = ("Module 4 · Lesson 4-3", "Compare and Order Integers")

SCENES = [
    ("title", [
        ("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
        ("Today is lesson four three. Compare, and order integers. Let's go!", "Today: Lesson 4-3. Compare and Order Integers. Let's go!", None, 1.04),
    ]),
    ("compare", [
        ("Here's the big rule. On a number line, the number farther to the right is greater.", "Big rule: the number farther to the right is greater.", "line", 1.0),
        ("Two, or negative three? Two is farther right. So, two is greater than negative three.", "2 or −3? 2 is farther right. So 2 > −3.", "diff", 1.0),
        ("Negative two, or negative three? Negative two is farther right. So, negative two is greater!", "−2 or −3? −2 is farther right. So −2 > −3!", "same", 1.0),
    ]),
    ("trivia", [
        ("Example one. Justin has negative five points. Desiree has negative three.", "Example 1. Justin has −5 points. Desiree has −3.", "dots", 1.0),
        ("Negative three is farther right. So, negative three is greater than negative five.", "−3 is farther right. So −3 > −5.", "ineq", 0.98),
        ("Desiree has the greater score!", "Desiree has the greater score!", "winner", 1.04),
    ]),
    ("order", [
        ("Now, let's order a set. Negative eight, three, negative one, zero, and six.", "Order the set {−8, 3, −1, 0, 6}.", None, 1.0),
        ("Graph them on a number line.", "Graph them on a number line.", "graph", 1.0),
        ("Now read the dots from left to right. That's least, to greatest!", "Read the dots from left to right: least to greatest!", "read", 1.0),
    ]),
    ("scuba", [
        ("Careful with depth! Kaito dove to negative twenty five feet. Ember dove to negative thirty feet.", "Kaito dove to −25 feet. Ember dove to −30 feet.", "dots", 1.0),
        ("Negative twenty five is greater. But who went deeper?", "−25 > −30. But who went deeper?", "ineq", 1.0),
        ("For depth, compare the absolute values. Thirty is more than twenty five, so Ember went deeper!", "For depth, compare absolute values: |−30| > |−25|. Ember went deeper!", "abs", 1.0),
    ]),
    ("turn", [
        ("Okay, your turn! Andrew is at negative thirty eight feet. The canyon is at negative eighty three feet.", "Your turn! Andrew: −38 feet. Canyon: −83 feet.", None, 1.02),
        ("Which number is greater? Pause the video, and think!", "Which number is greater? Pause the video and think!", "countdown", 1.0),
    ]),
    ("answer", [
        ("Is it negative eighty three? Nope! It is farther left.", "Is it −83? No! It is farther left.", "wrong", 1.02),
        ("It's negative thirty eight! It is closer to zero, so it's greater.", "It's −38! It is closer to 0, so −38 > −83.", "right", 1.02),
    ]),
    ("outro", [
        ("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
        ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04),
    ]),
]

TURN = {"q1": "Andrew: −38 feet.  Canyon: −83 feet.", "q2": "Which number is greater?",
        "opts": [("A", "−83"), ("B", "−38"), ("C", "same")], "wrong": "A", "right": "B",
        "note": "Closer to 0 means greater"}

# ------------------------------------------------------------------ scenes
from vkit import *
import vkit


def s_compare(c, t, sc):
    heading(c, "Compare Integers", t, sc)
    y = 330
    reveal = ease((t - cue_time(sc, "line")) * 1.2)
    c.save(); c.rectangle(BX0, 0, 60 + reveal * 800, H); c.clip()
    pos = D.number_line(c, 60, 850, y, -5, 5, label_size=30); c.restore()
    k = since(t, cue_time(sc, "line"))
    if k > 0.6:
        a = ease((k - 0.6) * 2)
        c.set_source_rgba(*DARK, a); c.set_line_width(7); c.move_to(300, 228); c.line_to(600, 228); c.stroke()
        c.move_to(618, 228); c.line_to(596, 214); c.line_to(596, 242); c.close_path(); c.fill()
        T(c, "greater", 454, 212, 30, DARK, alpha=a)
    k = since(t, cue_time(sc, "diff"))
    if k > 0:
        pop_dot(c, pos(2), y, 16, D.POS, k); pop_dot(c, pos(-3), y, 16, D.NEG, k - 0.2)
        T(c, "2 > −3", 250, 500, 54, D.POS, alpha=ease((k - 1.5) * 2))
    k = since(t, cue_time(sc, "same"))
    if k > 0:
        c.set_source_rgba(*D.NEG, ease(k * 2)); c.set_line_width(5); c.new_sub_path(); c.arc(pos(-2), y, 26, 0, 6.2832); c.stroke()
        T(c, "−2 > −3", 660, 500, 54, D.NEG, alpha=ease((k - 1.8) * 2))


def s_trivia(c, t, sc):
    heading(c, "Example 1 · Trivia Game", t, sc)
    y = 360
    pos = D.number_line(c, 60, 850, y, -6, 1, label_size=30)
    k = since(t, cue_time(sc, "dots"))
    if k > 0:
        pop_dot(c, pos(-5), y, 17, D.NEG, k); T(c, "Justin", pos(-5), y - 40, 30, INK, alpha=ease(k * 2))
        pop_dot(c, pos(-3), y, 17, D.NEG, k - 1.2); T(c, "Desiree", pos(-3), y - 40, 30, INK, alpha=ease((k - 1.2) * 2))
    k = since(t, cue_time(sc, "ineq"))
    if k > 0:
        c.save(); scale_at(c, 454, 500, back(min(1, k * 2.5))); T(c, "−3 > −5", 454, 515, 60, D.NEG); c.restore()
    k = since(t, cue_time(sc, "winner"))
    if k > 0:
        T(c, "Desiree wins!", pos(-3), y - 95, 34, GREEN, alpha=ease(k * 3))


def s_order(c, t, sc):
    heading(c, "Order a Set of Integers", t, sc)
    T(c, "{−8, 3, −1, 0, 6}", 454, 215, 48, INK, alpha=ease((t - sc["start"] - 0.3) * 2))
    y = 360
    pos = D.number_line(c, 60, 850, y, -9, 7, label_size=24)
    k = since(t, cue_time(sc, "graph"))
    for i, n in enumerate((-8, 3, -1, 0, 6)):
        pop_dot(c, pos(n), y, 15, D.col(n), k - i * 0.3)
    k = since(t, cue_time(sc, "read"))
    if k > 0:
        p = ease(k * 0.6)
        c.set_source_rgba(*DARK, 0.9); c.set_line_width(6)
        x0, x1 = pos(-9), pos(-9) + (pos(7) - pos(-9)) * p
        c.move_to(x0, y + 90); c.line_to(x1, y + 90); c.stroke()
        c.move_to(x1 + 16, y + 90); c.line_to(x1 - 4, y + 78); c.line_to(x1 - 4, y + 102); c.close_path(); c.fill()
        shown = [n for n in (-8, -1, 0, 3, 6) if pos(n) <= x1 + 5]
        T(c, ",  ".join(str(n).replace("-", "−") for n in shown), 454, 530, 46, INK)


def s_scuba(c, t, sc):
    heading(c, "Order vs. Depth", t, sc)
    ox, oy = 70, 160
    c.save(); c.rectangle(ox, oy, 380, 430); c.clip()
    c.set_source_rgb(0.80, 0.90, 0.97); c.rectangle(ox, oy, 380, 60); c.fill()
    c.set_source_rgb(0.33, 0.62, 0.85); c.rectangle(ox, oy + 60, 380, 400); c.fill()
    c.restore()
    ax = ox + 110
    ys = oy + 60; scale = 11
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(ax, oy + 20); c.line_to(ax, oy + 425); c.stroke()
    T(c, "0", ax - 22, ys + 10, 28, D.GREY, anchor="r")
    k = since(t, cue_time(sc, "dots"))
    for i, (v, name) in enumerate(((-25, "Kaito"), (-30, "Ember"))):
        kk = k - i * 1.6
        if kk <= 0: continue
        yy = ys - v * scale
        c.set_source_rgb(*INK); c.set_line_width(4); c.move_to(ax - 14, yy); c.line_to(ax + 14, yy); c.stroke()
        T(c, str(v).replace("-", "−"), ax - 22, yy + 10, 28, D.NEG, anchor="r")
        pop_dot(c, ax, yy, 15, D.NEG, kk)
        T(c, name, ax + 28, yy + 10, 30, (1, 1, 1), anchor="l", alpha=ease(kk * 2))
    k = since(t, cue_time(sc, "ineq"))
    if k > 0:
        T(c, "Order:", 660, 250, 32, DARK, alpha=ease(k * 2)); T(c, "−25 > −30", 660, 310, 50, D.NEG, alpha=ease(k * 2))
    k = since(t, cue_time(sc, "abs"))
    if k > 0:
        T(c, "Depth:", 660, 400, 32, DARK, alpha=ease(k * 2))
        c.save(); scale_at(c, 660, 445, back(min(1, k * 2.5))); T(c, "|−30| > |−25|", 660, 460, 48, GREEN); c.restore()
        T(c, "Ember went deeper", 660, 530, 30, GREEN, alpha=ease((k - 1.2) * 2))


SCENE_FN = {"compare": s_compare, "trivia": s_trivia, "order": s_order, "scuba": s_scuba}
