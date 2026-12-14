"""Lesson 4-5 The Coordinate Plane — short web deck. Book pp. 225–236."""
from deckkit import *

OUT, IMG = setup("4-5", "The Coordinate Plane", module=4, pages="225–236")


def plane(path, pts, quads=False, unit=64, lo=-5, hi=5, size=800, path_steps=None):
    s, c = surf(size, size)
    c.set_source_rgb(1, 1, 1); c.paint()
    px, py = D.coord_plane(c, size / 2, size / 2, unit, lo, hi, points=pts, quad_labels=quads, label_size=26)
    if path_steps:  # list of (x0,y0,x1,y1,color)
        for x0, y0, x1, y1, col in path_steps:
            c.set_source_rgb(*col); c.set_line_width(6); c.set_dash([14, 8])
            c.move_to(px(x0), py(y0)); c.line_to(px(x1), py(y1)); c.stroke(); c.set_dash([])
    s.write_to_png(path)


plane(IMG + "/quads.png", [], quads=True)
plane(IMG + "/ex1.png", [(-0.75, 1.5, "(−3/4, 1 1/2)", D.NEG, 1, "l")], quads=True)
plane(IMG + "/ex2.png", [(0, 0.4, "(0, 2/5)", D.POS), (-3, 0, "(−3, 0)", D.DARK, 1, "l")])
plane(IMG + "/ex3.png", [(1.5, -1, "D", D.POS)], path_steps=[(0, 0, 1.5, 0, D.DARK), (1.5, 0, 1.5, -1, D.NEG)])
plane(IMG + "/ex5.png", [(-2.5, -3.5, "N", D.NEG, 1, "l"), (-4, 3, "A", D.DARK, 1, "l")], path_steps=[(0, 0, -2.5, 0, D.DARK), (-2.5, 0, -2.5, -3.5, D.NEG)])
plane(IMG + "/map.png", [(0, -0.75, "Library", D.DARK), (-3, 4.25, "Dry cleaner", D.NEG)], path_steps=[(0, -0.75, -3, -0.75, D.DARK), (-3, -0.75, -3, 4.25, D.NEG)])
plane(IMG + "/ans.png", [(4.5, -1, "M", D.POS, 1, "l"), (-2.5, -2.5, "P", D.NEG, 1, "l")], quads=True)

cover()
ican("name and graph points with fractions and decimals on the coordinate plane.",
     ["Name the quadrant of a point.", "Write the ordered pair for a point.", "Graph a point: x first, then y."], 225)
words([("Coordinate plane", "المستوى الإحداثي", "Two number lines that cross at 0."),
       ("x-axis", "المحور السيني", "The horizontal number line (left and right)."),
       ("y-axis", "المحور الصادي", "The vertical number line (up and down)."),
       ("Origin", "نقطة الأصل", "Where the axes cross: (0, 0)."),
       ("Ordered pair", "زوج مرتب", "(x, y). x first, then y."),
       ("Quadrant", "الربع", "One of the 4 parts: I, II, III, IV.")], 225)

sl = frame("The Four Quadrants", 225, note="Learn: The Coordinate Plane, p. 225.")
pic(sl, IMG + "/quads.png", 0.5, 1.5, h=5.4)
rows = [("I", "+", "+", BLUE), ("II", "−", "+", DARK), ("III", "−", "−", RED), ("IV", "+", "−", DARK)]
for x, w, t in ((6.6, 2.0, "Quadrant"), (8.65, 2.0, "x"), (10.7, 2.0, "y")):
    box(sl, x, 1.7, w - 0.05, 0.6, DARK); tx(sl, x, 1.7, w - 0.05, 0.6, t, 22, "FFFFFF", True, CENTER, MID)
for i, (q, xs, ys, col) in enumerate(rows):
    y = 2.4 + i * 0.75
    for x, val in ((6.6, q), (8.65, xs), (10.7, ys)):
        box(sl, x, y, 1.95, 0.68, "FFFFFF", LTAN); tx(sl, x, y, 1.95, 0.68, val, 28, col if x > 7 else INK, True, CENTER, MID)
card(sl, 6.6, 5.55, 6.1, 1.3, "FFFFFF", GOLD)
tx(sl, 6.8, 5.6, 5.8, 1.2, "Points on an axis, like (−3, 0) or (0, 0.5), are not in any quadrant.", 20, INK, anchor=MID)

sl = frame("Example 1 · Which Quadrant?", 226, "In which quadrant is the point (−3/4, 1 1/2)?", "Example 1, p. 226: Quadrant II.")
pic(sl, IMG + "/ex1.png", 0.5, 2.0, h=4.9)
card(sl, 6.0, 2.3, 6.7, 2.2, "FFFFFF", TAN)
tx(sl, 6.25, 2.4, 6.3, 2.0, [[("x = −3/4 ", {"bold": True, "color": RED}), ("is negative.", {})], [("y = 1 1/2 ", {"bold": True, "color": BLUE}), ("is positive.", {})]], 26, anchor=MID, space=1.3)
card(sl, 6.0, 4.8, 6.7, 1.9, "FFFFFF", GREEN)
tx(sl, 6.25, 4.9, 6.3, 1.7, [[("(−, +)  →  ", {}), ("Quadrant II", {"bold": True, "color": GREEN, "size": 34})]], 28, anchor=MID)

sl = frame("Example 2 · Which Axis?", 226, "On which axis is the point (0, 2/5)?", "Example 2, p. 226: the y-axis.")
pic(sl, IMG + "/ex2.png", 0.5, 2.0, h=4.9)
card(sl, 6.0, 2.3, 6.7, 2.2, "FFFFFF", TAN)
tx(sl, 6.25, 2.4, 6.3, 2.0, ["x = 0, so you do not move left or right.", "You only move up 2/5."], 24, anchor=MID, space=1.3)
card(sl, 6.0, 4.8, 6.7, 1.9, "FFFFFF", GREEN)
tx(sl, 6.25, 4.9, 6.3, 1.7, [[("The point is on the ", {}), ("y-axis", {"bold": True, "color": GREEN, "size": 34})], "x = 0 → y-axis.   y = 0 → x-axis."], 24, anchor=MID, space=1.3)

sl = frame("Example 3 · Name the Point", 228, "What ordered pair names point D?", "Example 3, p. 228: D(1 1/2, −1).")
pic(sl, IMG + "/ex3.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["Start at the origin (0, 0).", "Move right 1 1/2. So x = 1 1/2.", "Move down 1. So y = −1."]):
    y = 2.3 + i * 0.95; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.7, s_, 24, anchor=MID)
card(sl, 6.0, 5.3, 6.7, 1.4, "FFFFFF", GREEN)
tx(sl, 6.0, 5.3, 6.7, 1.4, [[("D(1 1/2, −1)", {"bold": True, "color": GREEN, "size": 36})]], 28, align=CENTER, anchor=MID)

sl = frame("Example 5 · Graph a Point", 232, "Graph N(−2 1/2, −3 1/2).", "Learn p. 231 (A(−4, 3)) and Example 5, p. 232.")
pic(sl, IMG + "/ex5.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["Start at the origin.", "x is negative: move LEFT 2 1/2.", "y is negative: move DOWN 3 1/2.", "Put a dot. Label it N."]):
    y = 2.2 + i * 0.9; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.7, s_, 24, anchor=MID)
card(sl, 6.0, 5.95, 6.7, 0.85, "FFFFFF", GOLD)
tx(sl, 6.2, 5.95, 6.4, 0.85, "Same steps for A(−4, 3): left 4, up 3.", 22, anchor=MID)

sl = frame("Apply · The Town Map", 233, "The library is at (0, −3/4). The dry cleaner is 3 blocks west and 5 blocks north of it.", "Apply, p. 233: the dry cleaner is at (−3, 4 1/4).")
pic(sl, IMG + "/map.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["West = left: x goes from 0 to −3.", "North = up: y goes from −3/4 to 4 1/4."]):
    y = 2.4 + i * 1.0; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.8, s_, 24, anchor=MID)
card(sl, 6.0, 4.7, 6.7, 1.9, "FFFFFF", GREEN)
tx(sl, 6.0, 4.7, 6.7, 1.9, [[("Dry cleaner:", {"bold": True, "color": DARK})], [("(−3, 4 1/4)", {"bold": True, "color": GREEN, "size": 36})]], 26, align=CENTER, anchor=MID)

keynotes([("Ordered pair (x, y):", " x first (left/right), then y (up/down).", DARK),
          ("Quadrant I (+, +)", "   Quadrant II (−, +)", BLUE),
          ("Quadrant III (−, −)", "   Quadrant IV (+, −)", RED),
          ("x = 0", " → on the y-axis.   y = 0 → on the x-axis.", DARK),
          ("To graph:", " start at the origin, move x, then move y, then put a dot.", TERRA)], 225)

sl = frame("Check Yourself", 226, "Try these in your notebook. Then look at the next slide.", "Checks, pp. 226 and 232.")
card(sl, 0.6, 2.2, 12.1, 2.0, "FFFFFF", TAN)
tx(sl, 0.85, 2.3, 11.6, 1.8, [[("1  ", {"bold": True, "color": TERRA}), ("In which quadrant is (−2 1/2, −2 1/2)?", {})]], 26, anchor=MID)
card(sl, 0.6, 4.45, 12.1, 2.3, "FFFFFF", TAN)
tx(sl, 0.85, 4.55, 11.6, 2.1, [[("2  ", {"bold": True, "color": TERRA}), ("Graph M(4.5, −1).", {})], "    Which quadrant is it in?"], 26, anchor=MID, space=1.2)

sl = frame("Check Yourself · Answers", 232, note="Answers.")
pic(sl, IMG + "/ans.png", 0.5, 1.6, h=5.3)
card(sl, 6.0, 1.9, 6.7, 2.3, "FFFFFF", GREEN)
tx(sl, 6.25, 2.0, 6.3, 2.1, [[("1  ", {"bold": True, "color": GREEN}), ("P(−2 1/2, −2 1/2) is (−, −) → ", {}), ("Quadrant III", {"bold": True, "color": GREEN, "size": 30})]], 24, anchor=MID)
card(sl, 6.0, 4.45, 6.7, 2.3, "FFFFFF", GREEN)
tx(sl, 6.25, 4.55, 6.3, 2.1, [[("2  ", {"bold": True, "color": GREEN}), ("Right 4.5, down 1.", {})], [("(+, −) → ", {}), ("Quadrant IV", {"bold": True, "color": GREEN, "size": 30})]], 24, anchor=MID, space=1.3)

finish()
