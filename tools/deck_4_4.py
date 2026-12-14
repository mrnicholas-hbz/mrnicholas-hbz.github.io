"""Lesson 4-4 Rational Numbers — short web deck. Book pp. 215–224."""
from deckkit import *

OUT, IMG = setup("4-4", "Rational Numbers", module=4, pages="215–224")


def labeled_line(path, lo, hi, pts, w=1600, h=300, every=1, step=1, label_size=30):
    """pts: (value, label, above?)"""
    s, c = surf(w, h)
    # number line with tenths ticks
    x0, x1, y = 60, w - 60, 170
    pos = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    c.set_source_rgb(*D.INK); c.set_line_width(5); c.move_to(x0 - 30, y); c.line_to(x1 + 30, y); c.stroke()
    n = round((hi - lo) / step)
    for i in range(n + 1):
        v = lo + i * step; big = abs(v - round(v)) < 1e-9
        c.set_line_width(4 if big else 2); c.move_to(pos(v), y - (18 if big else 10)); c.line_to(pos(v), y + (18 if big else 10)); c.stroke()
        if big and round(v) % every == 0:
            D.text(c, str(int(round(v))).replace("-", "−"), pos(v), y + 55, label_size, D.col(round(v)))
        elif step < 0.1 and abs(v * 10 - round(v * 10)) < 1e-9:
            c.set_line_width(4); c.move_to(pos(v), y - 18); c.line_to(pos(v), y + 18); c.stroke()
            D.text(c, f"{v:.1f}".replace("-", "−"), pos(v), y + 55, label_size, D.col(v))
    for v, lab, up in pts:
        c.set_source_rgb(*D.col(v)); c.new_sub_path(); c.arc(pos(v), y, 13, 0, 6.2832); c.fill()
        D.text(c, lab, pos(v), y - 40 if up else y + 100, label_size + 2, D.col(v))
    s.write_to_png(path)


labeled_line(IMG + "/ex1.png", -2, 3, [(-0.2, "−1/5", True), (-0.7, "−0.7", False), (2.6, "2 3/5", True), (-1.8, "−1.8", True)], step=0.1)
labeled_line(IMG + "/ex3.png", -0.6, -0.4, [(-0.51, "−0.51", True), (-0.48, "−12/25 = −0.48", False)], step=0.01, label_size=26)
labeled_line(IMG + "/ex4.png", -3, -2, [(-2.88, "−2 22/25", True), (-2.46, "−2.46", False), (-2.1, "−2 1/10", True)], step=0.1)
labeled_line(IMG + "/ans2.png", -0.5, -0.3, [(-0.413, "−0.413", True), (-0.375, "−3/8 = −0.375", False)], step=0.01, label_size=26)

# rational number families
s, c = surf(1500, 640)
for i, (txt, col, ex) in enumerate([("Rational numbers", D.TERRA, "fractions and decimals: −1/5, 2.6, 3/4"), ("Integers", D.DARK, "… −2, −1, 0, 1, 2 …"), ("Whole numbers", D.POS, "0, 1, 2, 3 …")]):
    x, y = 20 + i * 120, 20 + i * 150
    w, h = 1460 - 2 * i * 120, 600 - i * 150 - i * 30
    c.set_source_rgb(*[1 - (1 - v) * (0.10 + i * 0.06) for v in col]); c.rectangle(x, y, w, h); c.fill()
    c.set_source_rgb(*col); c.set_line_width(4); c.rectangle(x, y, w, h); c.stroke()
    D.text(c, txt, x + 40, y + 55, 42, col, anchor="l")
    D.text(c, ex, x + 40, y + 105, 32, D.INK, bold=False, anchor="l")
s.write_to_png(IMG + "/families.png")

cover()
ican("graph, compare and order rational numbers. I can find their absolute value.",
     ["Graph fractions and decimals on a number line.", "Compare and order rational numbers.", "Find the absolute value of a rational number."], 215)
words([("Rational number", "عدد نسبي", "A number you can write as a fraction a/b.  −0.7, 2 3/5"),
       ("Fraction", "كسر", "Part of a whole: 3/4"),
       ("Decimal", "عدد عشري", "A number with a point: 2.6"),
       ("Absolute value", "القيمة المطلقة", "The distance from 0. |−2.5| = 2.5"),
       ("Order", "رتّب", "Put numbers from least to greatest.")], 215)

sl = frame("Rational Numbers", 215, "A rational number can be written as a fraction a/b (b is not 0).", "Learn: Rational Numbers, p. 215.")
pic(sl, IMG + "/families.png", 2.0, 2.05, w=9.3)
tx(sl, 0.6, 6.0, 12.1, 0.8, "All integers, fractions and decimals like these are rational. Every rational number has a place on the number line.", 21, DARK, True, CENTER, MID)

sl = frame("Example 1 · Graph a Set", 216, "Graph {−1/5, −0.7, 2 3/5, −1.8} on the number line.", "Example 1, p. 216.")
pic(sl, IMG + "/ex1.png", 0.65, 2.1, w=12.0)
for i, s_ in enumerate(["The numbers are between −2 and 3.", "Write as decimals: −1/5 = −0.2 and 2 3/5 = 2.6.", "Put a dot at each one. Label it in its first form."]):
    y = 4.55 + i * 0.78; badge(sl, 0.8, y, str(i + 1)); tx(sl, 1.65, y, 11, 0.65, s_, 25, anchor=MID)

sl = frame("Example 2 · The Cave", 217, "The lowest point in a cave is −53.4 meters. How far does a hiker go down?", "Example 2, p. 217: |−53.4| = 53.4 m.")
card(sl, 0.6, 2.3, 12.1, 1.9, "FFFFFF", TAN)
tx(sl, 0.85, 2.4, 11.6, 1.7, [[("Distance = absolute value.", {"bold": True, "color": DARK})], "How far is −53.4 from 0?"], 26, anchor=MID, space=1.2)
card(sl, 0.6, 4.5, 12.1, 2.2, "FFFFFF", GREEN)
tx(sl, 0.85, 4.6, 11.6, 2.0, [[("|−53.4| = ", {}), ("53.4", {"bold": True, "color": GREEN, "size": 40})], "The hiker goes down 53.4 meters."], 28, anchor=MID, space=1.2)

sl = frame("Example 3 · Compare", 219, "Compare −0.51 and −12/25.", "Example 3, p. 219: −0.51 < −12/25.")
pic(sl, IMG + "/ex3.png", 0.65, 2.1, w=12.0)
for i, s_ in enumerate(["Write the fraction as a decimal: −12/25 = −0.48.", "Graph both. −0.51 is farther to the left."]):
    y = 4.5 + i * 0.8; badge(sl, 0.8, y, str(i + 1)); tx(sl, 1.65, y, 11, 0.65, s_, 25, anchor=MID)
card(sl, 3.9, 6.1, 5.5, 0.75, "FFFFFF", GREEN)
tx(sl, 3.9, 6.1, 5.5, 0.75, [[("−0.51 < −12/25", {"bold": True, "color": RED, "size": 30})]], 26, align=CENTER, anchor=MID)

sl = frame("Example 4 · Order", 220, "Order {−2.46, −2 22/25, −2 1/10} from least to greatest.", "Example 4, p. 220.")
pic(sl, IMG + "/ex4.png", 0.65, 2.1, w=12.0)
for i, s_ in enumerate(["Write as decimals: −2 22/25 = −2.88 and −2 1/10 = −2.1.", "Graph them. Read from left to right."]):
    y = 4.5 + i * 0.8; badge(sl, 0.8, y, str(i + 1)); tx(sl, 1.65, y, 11, 0.65, s_, 25, anchor=MID)
card(sl, 2.4, 6.1, 8.5, 0.75, "FFFFFF", GREEN)
tx(sl, 2.4, 6.1, 8.5, 0.75, [[("−2 22/25,  −2.46,  −2 1/10", {"bold": True, "color": RED, "size": 28})]], 26, align=CENTER, anchor=MID)

keynotes([("Rational number:", " any number you can write as a fraction. Integers, fractions and decimals.", TERRA),
          ("To graph,", " change fractions to decimals, then put a dot. Label it in its first form.", DARK),
          ("Absolute value", " is the distance from 0: |−53.4| = 53.4.", TERRA),
          ("To compare,", " write both as decimals. Farther right = greater.", DARK),
          ("To order,", " write all as decimals, graph, read left to right.", DARK)], 215)

sl = frame("Check Yourself", 217, "Try these in your notebook. Then look at the next slide.", "Checks, pp. 217 and 219.")
card(sl, 0.6, 2.2, 12.1, 2.0, "FFFFFF", TAN)
tx(sl, 0.85, 2.3, 11.6, 1.8, [[("1  ", {"bold": True, "color": TERRA}), ("The deepest point of a pool is −9.75 feet.", {})], "    How deep is the pool? Find |−9.75|."], 24, anchor=MID, space=1.2)
card(sl, 0.6, 4.45, 12.1, 2.3, "FFFFFF", TAN)
tx(sl, 0.85, 4.55, 11.6, 2.1, [[("2  ", {"bold": True, "color": TERRA}), ("Compare −3/8 and −0.413.", {})], "    Use < or >."], 24, anchor=MID, space=1.2)

sl = frame("Check Yourself · Answers", 219, note="Answers.")
card(sl, 0.6, 1.7, 12.1, 1.6, "FFFFFF", GREEN)
tx(sl, 0.85, 1.8, 11.6, 1.4, [[("1  ", {"bold": True, "color": GREEN}), ("|−9.75| = ", {}), ("9.75", {"bold": True, "color": GREEN, "size": 30}), ("   The pool is 9.75 feet deep.", {})]], 24, anchor=MID)
card(sl, 0.6, 3.55, 12.1, 3.2, "FFFFFF", GREEN)
tx(sl, 0.85, 3.65, 11.6, 0.8, [[("2  ", {"bold": True, "color": GREEN}), ("−3/8 = −0.375, so  ", {}), ("−0.413 < −3/8", {"bold": True, "color": RED, "size": 28})]], 24, anchor=MID)
pic(sl, IMG + "/ans2.png", 1.0, 4.45, w=11.2)

finish()
