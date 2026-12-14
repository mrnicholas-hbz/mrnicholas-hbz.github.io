"""Lesson 4-2 Opposites and Absolute Value — short web deck. Book pp. 199–204."""
from deckkit import *
import math

OUT, IMG = setup("4-2", "Opposites and Absolute Value", module=4, pages="199–204")


def arc_between(c, x0, x1, y, h, col, label=None, up=True):
    s = -1 if up else 1
    c.set_source_rgb(*col); c.set_line_width(5)
    c.move_to(x0, y); c.curve_to(x0, y + s * h, x1, y + s * h, x1, y); c.stroke()
    ax = x1; c.move_to(ax, y); c.line_to(ax - 10 if x1 > x0 else ax + 10, y + s * 18); c.line_to(ax + (8 if x1 > x0 else -8), y + s * 20); c.close_path(); c.fill()
    if label: D.text(c, label, (x0 + x1) / 2, y + s * (h * 0.75 + 12), 30, col)


# --- images
s, c = surf(1600, 330)
pos = D.number_line(c, 20, 1580, 210, -5, 5, (-2, 2), label_size=34)
c.set_source_rgb(*D.NEG); c.set_line_width(6); c.move_to(pos(0), 120); c.line_to(pos(-2), 120); c.stroke()
c.set_source_rgb(*D.POS); c.move_to(pos(0), 120); c.line_to(pos(2), 120); c.stroke()
D.text(c, "2 units", (pos(0) + pos(-2)) / 2, 100, 34, D.NEG); D.text(c, "2 units", (pos(0) + pos(2)) / 2, 100, 34, D.POS)
D.text(c, "same distance from 0, opposite directions", 800, 40, 34, D.INK, bold=False)
s.write_to_png(IMG + "/opposites.png")

s, c = surf(1600, 300)
pos = D.number_line(c, 20, 1580, 200, -6, 6, (-5, 5), label_size=32)
arc_between(c, pos(-5), pos(5), 180, 150, D.DARK, "opposite of −5", up=True)
s.write_to_png(IMG + "/ex1.png")

s, c = surf(1600, 400)
pos = D.number_line(c, 20, 1580, 320, -5, 5, (-3, 3), label_size=32)
arc_between(c, pos(-3), pos(3), 300, 110, D.POS, "step 1: −(−3) = 3", up=True)
arc_between(c, pos(3), pos(-3), 300, 260, D.NEG, "step 2: −(3) = −3", up=True)
s.write_to_png(IMG + "/ex3.png")

s, c = surf(1600, 330)
pos = D.number_line(c, 20, 1580, 200, -5, 5, (-4, 4), label_size=34)
for a, col in ((-4, D.NEG), (4, D.POS)):
    c.set_source_rgb(*col); c.set_line_width(6); c.move_to(pos(0), 120); c.line_to(pos(a), 120); c.stroke()
    D.text(c, "4 units", (pos(0) + pos(a)) / 2, 100, 34, col)
D.text(c, "|−4| = 4", pos(-4), 310, 40, D.NEG); D.text(c, "|4| = 4", pos(4), 310, 40, D.POS)
s.write_to_png(IMG + "/absval.png")

# sandcastle: height 17 above ground, moat depth −17
s, c = surf(760, 760)
c.set_source_rgb(0.82, 0.91, 0.98); c.rectangle(0, 0, 760, 380); c.fill()
c.set_source_rgb(0.93, 0.83, 0.62); c.rectangle(0, 380, 760, 380); c.fill()
c.set_source_rgb(0.84, 0.70, 0.45)  # castle
c.rectangle(330, 180, 170, 200); c.fill()
for i in range(4): c.rectangle(330 + i * 47, 150, 30, 32); c.fill()
c.set_source_rgb(0.55, 0.70, 0.88)  # moat (water)
c.rectangle(250, 380, 60, 200); c.fill(); c.rectangle(520, 380, 60, 200); c.fill()
ax = 150
c.set_source_rgb(*D.INK); c.set_line_width(5); c.move_to(ax, 110); c.line_to(ax, 650); c.stroke()
for y, lab, col in ((180, "17", D.POS), (380, "0", D.ZERO), (580, "−17", D.NEG)):
    c.set_line_width(4); c.set_source_rgb(*D.INK); c.move_to(ax - 16, y); c.line_to(ax + 16, y); c.stroke()
    D.text(c, lab, ax - 26, y + 12, 38, col, anchor="r")
D.text(c, "castle: 17 in tall", 520, 120, 30, D.POS)
D.text(c, "moat: 17 in deep", 560, 650, 30, D.NEG)
s.write_to_png(IMG + "/sandcastle.png")

# cave explorer −150
s, c = surf(700, 760)
c.set_source_rgb(0.82, 0.91, 0.98); c.rectangle(0, 0, 700, 170); c.fill()
c.set_source_rgb(0.55, 0.47, 0.40); c.rectangle(0, 170, 700, 590); c.fill()
c.set_source_rgb(0.30, 0.24, 0.20); c.move_to(300, 170); c.curve_to(260, 400, 420, 520, 380, 690); c.line_to(520, 690); c.curve_to(560, 520, 400, 380, 440, 170); c.fill()
ax = 170
c.set_source_rgb(*D.INK); c.set_line_width(5); c.move_to(ax, 60); c.line_to(ax, 720); c.stroke()
for y, lab, col in ((170, "0", D.ZERO), (620, "−150", D.NEG)):
    c.set_line_width(4); c.move_to(ax - 16, y); c.line_to(ax + 16, y); c.stroke()
    D.text(c, lab, ax - 26, y + 12, 38, col, anchor="r")
D.text(c, "sea level", ax + 30, 150, 28, D.INK, anchor="l")
c.set_source_rgb(*D.NEG); c.arc(ax, 620, 15, 0, 6.2832); c.fill()
c.set_source_rgb(1, 0.85, 0.35); c.set_line_width(6); c.move_to(ax + 40, 180); c.line_to(ax + 40, 610); c.stroke()
D.text(c, "150 ft", ax + 60, 420, 36, (1, 0.85, 0.35), anchor="l")
s.write_to_png(IMG + "/cave.png")

D.png_number_line(IMG + "/line_ans21.png", -25, 25, (-21, 21), label_size=26, every=5)

# --- slides
cover()
ican("find the opposite of an integer. I can find the absolute value of an integer.",
     ["Find the opposite of an integer.", "Find the opposite of an opposite.", "Find the absolute value: the distance from 0."], 199)
words([("Opposites", "الأعداد المتعاكسة", "Numbers the same distance from 0, on opposite sides. 2 and −2"),
       ("Absolute value", "القيمة المطلقة", "The distance from a number to 0. |−4| = 4"),
       ("Distance", "المسافة", "How far apart. Distance is never negative."),
       ("Integer", "عدد صحيح", "… −2, −1, 0, 1, 2 …"),
       ("Number line", "خط الأعداد", "A line that shows numbers in order.")], 199)

sl = frame("Opposites", 199, "Opposites are the same distance from 0, in opposite directions.", "Learn: Find Opposites, p. 199.")
pic(sl, IMG + "/opposites.png", 0.65, 2.2, w=12.0)
card(sl, 0.6, 4.85, 12.1, 1.95, "FFFFFF", TAN)
tx(sl, 0.85, 4.95, 11.6, 1.8, [[("−(2)", {"bold": True, "color": RED}), ("  is read “the opposite of 2”. It is −2.", {})],
   [("−(−2)", {"bold": True, "color": BLUE}), ("  is read “the opposite of negative 2”. It is 2.", {})],
   [("0", {"bold": True, "color": GREY}), ("  is its own opposite.", {})]], 24, space=1.2, anchor=MID)

sl = frame("Example 1 · Find −(−5)", 200, "Find the opposite of −5.", "Example 1, p. 200: −(−5) = 5.")
pic(sl, IMG + "/ex1.png", 0.65, 2.1, w=12.0)
for i, s_ in enumerate(["Graph −5. It is 5 units to the left of 0.", "Go 5 units to the right of 0. That is 5."]):
    y = 4.45 + i * 0.8; badge(sl, 0.8, y, str(i + 1)); tx(sl, 1.65, y, 11, 0.65, s_, 26, anchor=MID)
card(sl, 3.9, 6.05, 5.5, 0.8, "FFFFFF", GREEN)
tx(sl, 3.9, 6.05, 5.5, 0.8, [[("−(−5) = ", {}), ("5", {"bold": True, "color": BLUE, "size": 32})]], 28, align=CENTER, anchor=MID)

sl = frame("Example 2 · The Sandcastle", 200, "The sandcastle is 17 inches tall. The moat is as deep as the castle is tall.", "Example 2, p. 200: moat depth is −17, the opposite of 17.")
pic(sl, IMG + "/sandcastle.png", 0.6, 2.15, h=4.75)
card(sl, 5.6, 2.3, 7.1, 2.1, "FFFFFF", RED)
tx(sl, 5.85, 2.4, 6.7, 1.9, [[("What integer is the depth of the moat?", {"bold": True, "color": DARK})],
   [("Deep means below 0.  ", {}), ("−17", {"bold": True, "color": RED, "size": 34})]], 24, anchor=MID)
card(sl, 5.6, 4.7, 7.1, 2.0, "FFFFFF", BLUE)
tx(sl, 5.85, 4.8, 6.7, 1.8, [[("How do 17 and −17 compare?", {"bold": True, "color": DARK})], "They are opposites: the same distance from 0."], 24, anchor=MID)

sl = frame("Example 3 · Opposite of an Opposite", 201, "Find −[−(−3)].", "Example 3, p. 201: −[−(−3)] = −3.")
pic(sl, IMG + "/ex3.png", 2.15, 1.95, w=9.0)
for i, s_ in enumerate(["Work from the inside. The opposite of −3 is 3.", "Then the opposite of 3 is −3."]):
    y = 4.55 + i * 0.8; badge(sl, 0.8, y, str(i + 1)); tx(sl, 1.65, y, 11, 0.65, s_, 26, anchor=MID)
card(sl, 3.9, 6.12, 5.5, 0.75, "FFFFFF", GREEN)
tx(sl, 3.9, 6.12, 5.5, 0.75, [[("−[−(−3)] = ", {}), ("−3", {"bold": True, "color": RED, "size": 30})]], 26, align=CENTER, anchor=MID)

sl = frame("Absolute Value", 201, "Absolute value is the distance from a number to 0.", "Learn: Absolute Value of Integers, p. 201.")
pic(sl, IMG + "/absval.png", 0.65, 2.15, w=12.0)
card(sl, 0.6, 4.9, 12.1, 1.9, "FFFFFF", GOLD)
tx(sl, 0.85, 5.0, 11.6, 1.7, [[("| |", {"bold": True, "color": TERRA, "size": 30}), ("  means “absolute value”.", {})],
   [("Distance is never negative, so absolute value is ", {}), ("never negative", {"bold": True, "color": TERRA}), (".", {})]], 24, space=1.25, anchor=MID)

sl = frame("Example 4 · The Cave Explorer", 202, "A cave explorer is at −150 feet. How many feet did she travel?", "Example 4, p. 202: |−150| = 150 feet.")
pic(sl, IMG + "/cave.png", 0.7, 2.1, h=4.75)
card(sl, 5.6, 2.3, 7.1, 2.0, "FFFFFF", TAN)
tx(sl, 5.85, 2.4, 6.7, 1.8, [[("Distance traveled = absolute value", {"bold": True, "color": DARK})], "Find |−150|. How far is −150 from 0?"], 24, anchor=MID)
card(sl, 5.6, 4.6, 7.1, 2.0, "FFFFFF", GREEN)
tx(sl, 5.85, 4.7, 6.7, 1.8, [[("|−150| = ", {}), ("150", {"bold": True, "color": GREEN, "size": 34})], "She traveled 150 feet."], 26, anchor=MID)

keynotes([("Opposites", " are the same distance from 0, on opposite sides: 5 and −5.", DARK),
          ("−(−5) = 5.", " The opposite of a negative is positive.", BLUE),
          ("Opposite of an opposite", " is the number itself: −[−(−3)] = −3.", DARK),
          ("0", " is its own opposite.", GREY),
          ("Absolute value", " | | is the distance from 0: |−4| = 4 and |4| = 4.", TERRA),
          ("Absolute value", " is never negative.", TERRA)], 201)

sl = frame("Check Yourself", 202, "Try these in your notebook. Then look at the next slide.", "Checks, pp. 200 and 202.")
card(sl, 0.6, 2.25, 12.1, 1.6, "FFFFFF", TAN)
tx(sl, 0.85, 2.35, 11.6, 1.4, [[("1  ", {"bold": True, "color": TERRA}), ("Find −(−21).", {})]], 26, anchor=MID)
card(sl, 0.6, 4.1, 12.1, 2.7, "FFFFFF", TAN)
tx(sl, 0.85, 4.2, 11.6, 2.5, [[("2  ", {"bold": True, "color": TERRA}), ("Yixi dropped a coin in a wishing well.", {})],
   "    The top of the well is 0 feet. The coin is at −32 feet.", "    How many feet did the coin fall?"], 24, space=1.3, anchor=MID)

sl = frame("Check Yourself · Answers", 202, note="Answers.")
card(sl, 0.6, 1.7, 12.1, 2.6, "FFFFFF", GREEN)
tx(sl, 0.85, 1.8, 11.6, 0.6, [[("1  ", {"bold": True, "color": GREEN}), ("−(−21) = ", {}), ("21", {"bold": True, "color": BLUE, "size": 30}), ("   (the opposite of −21)", {})]], 24)
pic(sl, IMG + "/line_ans21.png", 1.0, 2.55, w=11.2)
card(sl, 0.6, 4.6, 12.1, 2.15, "FFFFFF", GREEN)
tx(sl, 0.85, 4.7, 11.6, 1.95, [[("2  ", {"bold": True, "color": GREEN}), ("|−32| = ", {}), ("32", {"bold": True, "color": GREEN, "size": 30})],
   "    The coin fell 32 feet."], 26, space=1.3, anchor=MID)

finish()
