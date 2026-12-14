"""Lesson 4-6 Graph Reflections of Points — short web deck. Book pp. 237–244."""
from deckkit import *

OUT, IMG = setup("4-6", "Graph Reflections of Points", module=4, pages="237–244")
GOLDC = (0xD9 / 255, 0xA5 / 255, 0x21 / 255)


def plane(path, pts, mirror=None, links=(), unit=64, lo=-5, hi=5, size=800):
    """mirror: 'x' or 'y' to glow that axis. links: (x0,y0,x1,y1) dashed connectors."""
    s, c = surf(size, size)
    c.set_source_rgb(1, 1, 1); c.paint()
    m = size / 2
    if mirror:  # soft gold band under the mirror axis
        c.set_source_rgba(*GOLDC, 0.30)
        if mirror == "x": c.rectangle(m - unit * (hi + 0.4), m - 9, unit * (hi - lo + 0.8), 18)
        else: c.rectangle(m - 9, m - unit * (hi + 0.4), 18, unit * (hi - lo + 0.8))
        c.fill()
    px, py = D.coord_plane(c, m, m, unit, lo, hi, points=pts, label_size=26)
    for x0, y0, x1, y1 in links:
        c.set_source_rgb(*D.DARK); c.set_line_width(4); c.set_dash([12, 8])
        c.move_to(px(x0), py(y0)); c.line_to(px(x1), py(y1)); c.stroke(); c.set_dash([])
    s.write_to_png(path)


plane(IMG + "/learn.png", [(-4, 0, "A(−4, 0)", D.NEG, 1, "l"), (4, 0, "A'(4, 0)", D.POS)], mirror="y")
plane(IMG + "/ruleX.png", [(3, 2, "P", D.NEG), (3, -2, "P'", D.POS)], mirror="x", links=[(3, 2, 3, -2)], unit=40, lo=-4, hi=4, size=420)
plane(IMG + "/ruleY.png", [(-3, 2, "P", D.NEG, 1, "l"), (3, 2, "P'", D.POS)], mirror="y", links=[(-3, 2, 3, 2)], unit=40, lo=-4, hi=4, size=420)
plane(IMG + "/ex1.png", [(-3.5, 2, "A", D.NEG, 1, "l"), (-3.5, -2, "A'", D.POS, 1, "l")], mirror="x", links=[(-3.5, 2, -3.5, -2)])
plane(IMG + "/ex2.png", [(-2, 2, "S", D.NEG, 1, "l"), (2, 2, "S'", D.POS), (-2, -2, "", D.DARK), (2, -2, "", D.DARK)], mirror="y", links=[(-2, 2, 2, 2)])
plane(IMG + "/ex3.png", [(2.75, -4, "A", D.NEG), (-2.75, -4, "A'", D.POS, 1, "l")], mirror="y", links=[(2.75, -4, -2.75, -4)])
plane(IMG + "/apply.png", [(-3.5, -3.5, "P", D.NEG, 1, "l"), (3.5, -3.5, "P'", D.DARK), (3.5, 3.5, "P''", D.POS)], links=[(-3.5, -3.5, 3.5, -3.5), (3.5, -3.5, 3.5, 3.5)])
plane(IMG + "/ans.png", [(1.5, 2.25, "Q", D.NEG), (1.5, -2.25, "Q'", D.POS), (-2.33, -1, "M", D.NEG, 1, "l"), (2.33, -1, "M'", D.POS)], links=[(1.5, 2.25, 1.5, -2.25), (-2.33, -1, 2.33, -1)])

cover()
ican("reflect a point across the x-axis or the y-axis.",
     ["Reflect a point across the x-axis.", "Reflect a point across the y-axis.", "Name the axis of a reflection."], 237)
words([("Reflection", "الانعكاس", "A mirror image. You flip a point across a line."),
       ("x-axis", "المحور السيني", "The horizontal number line."),
       ("y-axis", "المحور الصادي", "The vertical number line."),
       ("Opposites", "الأعداد المتعاكسة", "Same distance from 0, different sides: 4 and −4."),
       ("Prime ( ' )", "شرطة", "A' means \"the new A\" after the reflection.")], 237)

sl = frame("A Point in a Mirror", 237, "−4 and 4 are opposites. Now look at the coordinate plane.", "Learn, p. 237: A(−4, 0) reflected across the y-axis is A'(4, 0).")
pic(sl, IMG + "/learn.png", 0.5, 2.0, h=4.9)
card(sl, 6.0, 2.2, 6.7, 2.3, "FFFFFF", TAN)
tx(sl, 6.25, 2.3, 6.3, 2.1, ["The y-axis is the mirror.", "A and A' are the same distance from the mirror."], 24, anchor=MID, space=1.3)
card(sl, 6.0, 4.75, 6.7, 1.95, "FFFFFF", GREEN)
tx(sl, 6.25, 4.85, 6.3, 1.75, [[("A(−4, 0)  →  ", {}), ("A'(4, 0)", {"bold": True, "color": GREEN, "size": 32})], "x changed sign. y stayed the same."], 24, anchor=MID, space=1.3)

sl = frame("The Two Rules", 237, "One coordinate changes sign. The other stays the same.", "Learn, p. 237.")
for i, (img, head, rule, note, colr) in enumerate([
        ("/ruleX.png", "Across the x-axis", "(x, y) → (x, −y)", "y changes sign.", BLUE),
        ("/ruleY.png", "Across the y-axis", "(x, y) → (−x, y)", "x changes sign.", RED)]):
    x = 0.6 + i * 6.25
    card(sl, x, 2.0, 5.9, 4.9, "FFFFFF", TAN)
    tx(sl, x, 2.05, 5.9, 0.6, head, 26, DARK, True, CENTER, MID)
    pic(sl, IMG + img, x + 1.45, 2.7, h=3.0)
    tx(sl, x, 5.75, 5.9, 0.6, rule, 30, colr, True, CENTER, MID)
    tx(sl, x, 6.3, 5.9, 0.5, note, 22, INK, False, CENTER, MID)

sl = frame("Example 1 · Across the x-axis", 238, "Reflect A(−3 1/2, 2) across the x-axis.", "Example 1, p. 238: A'(−3 1/2, −2).")
pic(sl, IMG + "/ex1.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["The mirror is the x-axis.", "x stays the same: −3 1/2.", "y changes sign: 2 → −2."]):
    y = 2.3 + i * 0.95; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.7, s_, 24, anchor=MID)
card(sl, 6.0, 5.3, 6.7, 1.4, "FFFFFF", GREEN)
tx(sl, 6.0, 5.3, 6.7, 1.4, [[("A'(−3 1/2, −2)", {"bold": True, "color": GREEN, "size": 36})]], 28, align=CENTER, anchor=MID)

sl = frame("Example 2 · The Square Fence", 239, "A fence post is at S(−2, 2). Where is the post that reflects S across the y-axis?", "Example 2, p. 239: (2, 2).")
pic(sl, IMG + "/ex2.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate(["The mirror is the y-axis.", "x changes sign: −2 → 2.", "y stays the same: 2."]):
    y = 2.3 + i * 0.95; badge(sl, 6.0, y, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.7, s_, 24, anchor=MID)
card(sl, 6.0, 5.3, 6.7, 1.4, "FFFFFF", GREEN)
tx(sl, 6.0, 5.3, 6.7, 1.4, [[("The post is at ", {}), ("(2, 2)", {"bold": True, "color": GREEN, "size": 36})]], 28, align=CENTER, anchor=MID)

sl = frame("Example 3 · Which Axis?", 240, "A(2 3/4, −4) is reflected to A'(−2 3/4, −4). Which axis is the mirror?", "Example 3, p. 240: the y-axis.")
pic(sl, IMG + "/ex3.png", 0.5, 2.0, h=4.9)
heads = [("", 6.0, 1.9), ("x", 7.95, 2.3), ("y", 10.3, 2.3)]
for t_, x, w in heads:
    box(sl, x, 2.2, w - 0.05, 0.6, DARK); tx(sl, x, 2.2, w - 0.05, 0.6, t_, 22, "FFFFFF", True, CENTER, MID)
for r, (lab, xv, yv) in enumerate([("A", "2 3/4", "−4"), ("A'", "−2 3/4", "−4")]):
    y = 2.9 + r * 0.75
    for (x, w), v, colr in zip([(6.0, 1.9), (7.95, 2.3), (10.3, 2.3)], [lab, xv, yv], [INK, RED, INK]):
        box(sl, x, y, w - 0.05, 0.68, "FFFFFF", LTAN); tx(sl, x, y, w - 0.05, 0.68, v, 26, colr, True, CENTER, MID)
tx(sl, 6.0, 4.45, 6.6, 0.6, "x changed sign. y stayed the same.", 22, anchor=MID)
card(sl, 6.0, 5.2, 6.7, 1.5, "FFFFFF", GREEN)
tx(sl, 6.0, 5.2, 6.7, 1.5, [[("Mirror: the ", {}), ("y-axis", {"bold": True, "color": GREEN, "size": 36})]], 28, align=CENTER, anchor=MID)

sl = frame("Apply · Two Reflections", 241, "Reflect the playground P(−3.5, −3.5) across the y-axis. Then across the x-axis.", "Apply, p. 241: the picnic tables are at (3.5, 3.5).")
pic(sl, IMG + "/apply.png", 0.5, 2.0, h=4.9)
for i, s_ in enumerate([["Fountain: across the y-axis", "P'(3.5, −3.5)"], ["Picnic tables: across the x-axis", "P''(3.5, 3.5)"]]):
    y = 2.25 + i * 1.15; badge(sl, 6.0, y + 0.1, str(i + 1)); tx(sl, 6.85, y, 5.9, 0.9, s_, 22, anchor=MID)
card(sl, 6.0, 4.75, 6.7, 1.9, "FFFFFF", GREEN)
tx(sl, 6.0, 4.75, 6.7, 1.9, [[("Picnic tables:", {"bold": True, "color": DARK})], [("(3.5, 3.5)", {"bold": True, "color": GREEN, "size": 36})]], 26, align=CENTER, anchor=MID)

keynotes([("Reflection:", " a mirror image across a line.", DARK),
          ("Across the x-axis:", " (x, y) → (x, −y). y changes sign.", BLUE),
          ("Across the y-axis:", " (x, y) → (−x, y). x changes sign.", RED),
          ("Which axis?", " The coordinate that stays the same names the mirror.", DARK),
          ("Two reflections:", " do them one at a time, in order.", TERRA)], 237)

sl = frame("Check Yourself", 238, "Try these in your notebook. Then look at the next slide.", "Checks, pp. 238 and 240.")
card(sl, 0.6, 2.2, 12.1, 2.0, "FFFFFF", TAN)
tx(sl, 0.85, 2.3, 11.6, 1.8, [[("1  ", {"bold": True, "color": TERRA}), ("Reflect Q(1 1/2, 2 1/4) across the x-axis.", {})]], 26, anchor=MID)
card(sl, 0.6, 4.45, 12.1, 2.3, "FFFFFF", TAN)
tx(sl, 0.85, 4.55, 11.6, 2.1, [[("2  ", {"bold": True, "color": TERRA}), ("M(−2 1/3, −1) is reflected to M'(2 1/3, −1).", {})], "    Which axis is the mirror?"], 26, anchor=MID, space=1.2)

sl = frame("Check Yourself · Answers", 240, note="Answers.")
pic(sl, IMG + "/ans.png", 0.5, 1.6, h=5.3)
card(sl, 6.0, 1.9, 6.7, 2.3, "FFFFFF", GREEN)
tx(sl, 6.25, 2.0, 6.3, 2.1, [[("1  ", {"bold": True, "color": GREEN}), ("x stays, y changes sign.", {})], [("Q'(1 1/2, −2 1/4)", {"bold": True, "color": GREEN, "size": 30})]], 24, anchor=MID, space=1.3)
card(sl, 6.0, 4.45, 6.7, 2.3, "FFFFFF", GREEN)
tx(sl, 6.25, 4.55, 6.3, 2.1, [[("2  ", {"bold": True, "color": GREEN}), ("x changed sign, y stayed.", {})], [("Mirror: the ", {}), ("y-axis", {"bold": True, "color": GREEN, "size": 30})]], 24, anchor=MID, space=1.3)

finish()
