"""Lesson 4-7 Absolute Value and Distance — short web deck. Book pp. 245–254."""
from deckkit import *

OUT, IMG = setup("4-7", "Absolute Value and Distance", module=4, pages="245–254")
GRN = (0x2E / 255, 0x7D / 255, 0x32 / 255)
GOLDC = (0xD9 / 255, 0xA5 / 255, 0x21 / 255)


def fmt(v):
    s = "−" if v < 0 else ""; v = abs(v)
    w = int(v); f = round(v - w, 4)
    fr = {0.5: "1/2", 0.25: "1/4", 0.75: "3/4"}.get(f)
    if f == 0: return s + str(w)
    if fr and not dec: return s + (f"{w} {fr}" if w else fr)
    return s + (f"{v:g}")


dec = False


def plane(path, P, Q, labels=("", ""), parts=True, unit=64, lo=-5, hi=5, size=800, dist=None):
    """Distance between P and Q (same x or same y). parts: show |a| and |b| from the axis."""
    s, c = surf(size, size)
    c.set_source_rgb(1, 1, 1); c.paint()
    m = size / 2
    px, py = D.coord_plane(c, m, m, unit, lo, hi, points=[], label_size=24)
    horiz = P[1] == Q[1]
    # distance bar
    c.set_source_rgba(*GRN, 0.85); c.set_line_width(12); c.set_line_cap(1)
    c.move_to(px(P[0]), py(P[1])); c.line_to(px(Q[0]), py(Q[1])); c.stroke()
    if parts:  # the two |values| measured from the axis, drawn beside the bar
        off = 30
        for R, colr in ((P, D.NEG), (Q, D.POS)):
            c.set_source_rgb(*colr); c.set_line_width(5); c.set_dash([10, 6])
            if horiz:
                y = py(R[1]) + (off if R is P else -off)
                c.move_to(px(0), y); c.line_to(px(R[0]), y); c.stroke(); c.set_dash([])
                D.text(c, "|" + fmt(R[0]) + "|", (px(0) + px(R[0])) / 2, y + (30 if R is P else -12), 24, colr)
            else:
                x = px(R[0]) + (off if R is P else -off)
                c.move_to(x, py(0)); c.line_to(x, py(R[1])); c.stroke(); c.set_dash([])
                D.text(c, "|" + fmt(R[1]) + "|", x + (14 if R is P else -14), (py(0) + py(R[1])) / 2 + 8, 24, colr, anchor="l" if R is P else "r")
    c.set_line_cap(0)
    for R, lab, colr in ((P, labels[0], D.NEG), (Q, labels[1], D.POS)):
        c.set_source_rgb(*colr); c.arc(px(R[0]), py(R[1]), 12, 0, 6.2832); c.fill()
        if lab:
            if horiz: D.text(c, lab, px(R[0]), py(R[1]) - 22 if R[1] >= 0 else py(R[1]) - 22, 26, colr)
            else: D.text(c, lab, px(R[0]) + (-20 if R[0] > 0 else 20), py(R[1]) + 9, 26, colr, anchor="r" if R[0] > 0 else "l")
    s.write_to_png(path)


plane(IMG + "/hsame.png", (-5, -4), (-1, -4), ("A", "B"), parts=False, unit=52, lo=-5, hi=5, size=640)
plane(IMG + "/hdiff.png", (-4, 2), (1, 2), ("A", "B"), parts=False, unit=52, lo=-5, hi=5, size=640)
plane(IMG + "/vsame.png", (3, -1), (3, -5), ("A", "B"), parts=False, unit=52, lo=-5, hi=5, size=640)
plane(IMG + "/vdiff.png", (2, 1), (2, -4), ("A", "B"), parts=False, unit=52, lo=-5, hi=5, size=640)
dec = True
plane(IMG + "/ex2.png", (-0.75, 1), (0.25, 1), ("E", "F"), unit=170, lo=-2, hi=2)
plane(IMG + "/ex4.png", (1, 0.5), (1, -0.5), ("S", "T"), unit=170, lo=-2, hi=2)
dec = False
plane(IMG + "/ex3.png", (-1, -0.5), (-1, -2), ("D", "C"), unit=150, lo=-2, hi=2, size=700)

# Apply map: Fritz (−2 1/2, 2), Manolo (3, −3 3/4), Park (3, 2)
s, c = surf(800, 800); c.set_source_rgb(1, 1, 1); c.paint()
px, py = D.coord_plane(c, 400, 400, 64, -5, 5, label_size=24)
for A, B, col_ in (((-2.5, 2), (3, 2), D.NEG), ((3, -3.75), (3, 2), D.POS)):
    c.set_source_rgba(*col_, 0.8); c.set_line_width(10); c.move_to(px(A[0]), py(A[1])); c.line_to(px(B[0]), py(B[1])); c.stroke()
for (x, y, lab, col_, side) in ((-2.5, 2, "Fritz", D.NEG, "l"), (3, -3.75, "Manolo", D.POS, "l"), (3, 2, "Park", GRN, "r")):
    c.set_source_rgb(*col_); c.arc(px(x), py(y), 13, 0, 6.2832); c.fill()
    D.text(c, lab, px(x) + (18 if side == "r" else -18), py(y) - 18, 28, col_, anchor="l" if side == "r" else "r")
s.write_to_png(IMG + "/apply.png")

dec = True
plane(IMG + "/ans1.png", (0.5, 1.5), (0.5, -2), ("E", "F"), unit=110, lo=-3, hi=3, size=760)
dec = False

cover()
ican("find the distance between two points with the same x or the same y.",
     ["Find horizontal distance (same y).", "Find vertical distance (same x).", "Add or subtract absolute values."], 245)
words([("Distance", "المسافة", "How far apart two points are. Never negative."),
       ("Absolute value", "القيمة المطلقة", "Distance from 0. |−4| = 4"),
       ("Horizontal", "أفقي", "Left and right (same y)."),
       ("Vertical", "رأسي", "Up and down (same x)."),
       ("Quadrant", "الربع", "One of the 4 parts of the coordinate plane.")], 245)


def two_cases(title, page, sub, note, imgs, heads, pts, sums):
    sl = frame(title, page, sub, note)
    for i, (img, head, pt, sm, colr) in enumerate(zip(imgs, heads, pts, sums, (DARK, TERRA))):
        x = 0.6 + i * 6.25
        card(sl, x, 2.0, 5.9, 4.9, "FFFFFF", TAN)
        tx(sl, x, 2.05, 5.9, 0.55, head, 24, colr, True, CENTER, MID)
        tx(sl, x, 2.55, 5.9, 0.45, pt, 20, INK, False, CENTER, MID)
        pic(sl, img, x + 1.5, 3.0, h=2.9)
        tx(sl, x, 5.95, 5.9, 0.8, sm, 24, GREEN, True, CENTER, MID)


two_cases("Horizontal Distance · Same y", 245, "Same y: find |x| of each point.", "Learn: Find Horizontal Distance, pp. 245–246.",
          [IMG + "/hsame.png", IMG + "/hdiff.png"], ["Same quadrant: SUBTRACT", "Different quadrants: ADD"],
          ["A(−5, −4) and B(−1, −4)", "A(−4, 2) and B(1, 2)"],
          ["|−5| − |−1| = 5 − 1 = 4 units", "|−4| + |1| = 4 + 1 = 5 units"])
two_cases("Vertical Distance · Same x", 248, "Same x: find |y| of each point.", "Learn: Find Vertical Distance, p. 248.",
          [IMG + "/vsame.png", IMG + "/vdiff.png"], ["Same quadrant: SUBTRACT", "Different quadrants: ADD"],
          ["A(3, −1) and B(3, −5)", "A(2, 1) and B(2, −4)"],
          ["|−5| − |−1| = 5 − 1 = 4 units", "|1| + |−4| = 1 + 4 = 5 units"])

sl = frame("Example 2 · Different Quadrants", 247, "Find the distance between E(−0.75, 1) and F(0.25, 1).", "Example 2, p. 247: 1 unit.")
pic(sl, IMG + "/ex2.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["Same y, so it is horizontal.", "|−0.75| = 0.75   |0.25| = 0.25", "Different quadrants: ADD."]):
    y = 2.3 + i * 0.95; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.7, s_, 24, anchor=MID)
card(sl, 6.0, 5.3, 6.7, 1.4, "FFFFFF", GREEN)
tx(sl, 6.0, 5.3, 6.7, 1.4, [[("0.75 + 0.25 = ", {}), ("1 unit", {"bold": True, "color": GREEN, "size": 36})]], 28, align=CENTER, anchor=MID)

sl = frame("Example 3 · Same Quadrant", 249, "Find the distance between D(−1, −1/2) and C(−1, −2).", "Example 3, p. 249: 1 1/2 units.")
pic(sl, IMG + "/ex3.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["Same x, so it is vertical.", "|−2| = 2   |−1/2| = 1/2", "Same quadrant (III): SUBTRACT."]):
    y = 2.3 + i * 0.95; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.7, s_, 24, anchor=MID)
card(sl, 6.0, 5.3, 6.7, 1.4, "FFFFFF", GREEN)
tx(sl, 6.0, 5.3, 6.7, 1.4, [[("2 − 1/2 = ", {}), ("1 1/2 units", {"bold": True, "color": GREEN, "size": 36})]], 28, align=CENTER, anchor=MID)

sl = frame("Example 4 · Different Quadrants", 250, "Find the distance between S(1, 0.5) and T(1, −0.5).", "Example 4, p. 250: 1 unit.")
pic(sl, IMG + "/ex4.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["Same x, so it is vertical.", "|0.5| = 0.5   |−0.5| = 0.5", "Different quadrants: ADD."]):
    y = 2.3 + i * 0.95; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.7, s_, 24, anchor=MID)
card(sl, 6.0, 5.3, 6.7, 1.4, "FFFFFF", GREEN)
tx(sl, 6.0, 5.3, 6.7, 1.4, [[("0.5 + 0.5 = ", {}), ("1 unit", {"bold": True, "color": GREEN, "size": 36})]], 28, align=CENTER, anchor=MID)

sl = frame("Apply · Who Walks Farther?", 251, "Fritz (−2 1/2, 2). Manolo (3, −3 3/4). The park is at (3, 2). 1 unit = 1 block.", "Apply, p. 251: Manolo walks farther.")
pic(sl, IMG + "/apply.png", 0.5, 2.0, h=4.9)
card(sl, 6.0, 2.1, 6.7, 1.45, "FFFFFF", RED)
tx(sl, 6.2, 2.15, 6.3, 1.35, [[("Fritz: ", {"bold": True, "color": RED}), ("same y, different quadrants", {})], "|−2 1/2| + |3| = 5 1/2 blocks"], 22, anchor=MID, space=1.2)
card(sl, 6.0, 3.75, 6.7, 1.45, "FFFFFF", BLUE)
tx(sl, 6.2, 3.8, 6.3, 1.35, [[("Manolo: ", {"bold": True, "color": BLUE}), ("same x, different quadrants", {})], "|2| + |−3 3/4| = 5 3/4 blocks"], 22, anchor=MID, space=1.2)
card(sl, 6.0, 5.4, 6.7, 1.3, "FFFFFF", GREEN)
tx(sl, 6.0, 5.4, 6.7, 1.3, [[("Manolo", {"bold": True, "color": GREEN, "size": 32}), (" walks farther.", {})]], 26, align=CENTER, anchor=MID)

keynotes([("Same y:", " horizontal distance. Use the x-coordinates.", DARK),
          ("Same x:", " vertical distance. Use the y-coordinates.", DARK),
          ("Same quadrant:", " SUBTRACT the absolute values.", BLUE),
          ("Different quadrants:", " ADD the absolute values.", RED),
          ("Distance", " is never negative.", TERRA)], 245)

sl = frame("Check Yourself", 249, "Try these in your notebook. Then look at the next slide.", "Checks, pp. 249–250.")
card(sl, 0.6, 2.2, 12.1, 2.0, "FFFFFF", TAN)
tx(sl, 0.85, 2.3, 11.6, 1.8, [[("1  ", {"bold": True, "color": TERRA}), ("Find the distance between E(0.5, 1.5) and F(0.5, −2).", {})]], 26, anchor=MID)
card(sl, 0.6, 4.45, 12.1, 2.3, "FFFFFF", TAN)
tx(sl, 0.85, 4.55, 11.6, 2.1, [[("2  ", {"bold": True, "color": TERRA}), ("Find the distance between X(−2, 3) and Y(−2, 1 1/4).", {})]], 26, anchor=MID)

sl = frame("Check Yourself · Answers", 250, note="Answers. Q2 is Practice 5, p. 253.")
pic(sl, IMG + "/ans1.png", 0.5, 1.6, h=5.3)
card(sl, 6.0, 1.9, 6.7, 2.3, "FFFFFF", GREEN)
tx(sl, 6.25, 2.0, 6.3, 2.1, [[("1  ", {"bold": True, "color": GREEN}), ("Same x, different quadrants: ADD", {})], [("1.5 + 2 = ", {}), ("3.5 units", {"bold": True, "color": GREEN, "size": 30})]], 22, anchor=MID, space=1.3)
card(sl, 6.0, 4.45, 6.7, 2.3, "FFFFFF", GREEN)
tx(sl, 6.25, 4.55, 6.3, 2.1, [[("2  ", {"bold": True, "color": GREEN}), ("Same x, same quadrant: SUBTRACT", {})], [("3 − 1 1/4 = ", {}), ("1 3/4 units", {"bold": True, "color": GREEN, "size": 30})]], 22, anchor=MID, space=1.3)

finish()
