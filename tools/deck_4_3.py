"""Lesson 4-3 Compare and Order Integers — short web deck. Book pp. 205–214."""
from deckkit import *

OUT, IMG = setup("4-3", "Compare and Order Integers", module=4, pages="205–214")

# --- images
s, c = surf(1600, 260)
pos = D.number_line(c, 20, 1580, 110, -5, 5, (-3, 2), label_size=34)
D.text(c, "farther right = greater", 1180, 235, 34, D.DARK)
c.set_source_rgb(*D.DARK); c.set_line_width(6); c.move_to(820, 225); c.line_to(940, 225); c.stroke()
s.write_to_png(IMG + "/compare.png")

s, c = surf(1600, 230)
D.number_line(c, 20, 1580, 80, -6, 1, (-5, -3), label_size=34)
s.write_to_png(IMG + "/ex1.png")

D.png_number_line(IMG + "/order_set.png", -9, 7, (-8, 3, -1, 0, 6), label_size=30)

# continents: −105, −86, −50, −15 on a line from −110 to 0
s, c = surf(1600, 300)
pos = D.number_line(c, 140, 1560, 150, -110, 0, (), label_size=26, every=10)
for v, name, up in ((-105, "South America", True), (-86, "North America", False), (-50, "Antarctica", True), (-15, "Australia", False)):
    c.set_source_rgb(*D.NEG); c.new_sub_path(); c.arc(pos(v), 150, 13, 0, 6.2832); c.fill()
    D.text(c, f"{name} {str(v).replace('-', '−')}", pos(v), 80 if up else 280, 28, D.INK)
s.write_to_png(IMG + "/continents.png")

# scuba: vertical line, −25 and −30
s, c = surf(560, 700)
c.set_source_rgb(0.80, 0.90, 0.97); c.rectangle(0, 0, 560, 120); c.fill()
c.set_source_rgb(0.33, 0.62, 0.85); c.rectangle(0, 120, 560, 580); c.fill()
pos = D.vertical_line(c, 150, 60, 680, -35, 5, dots=(-25, -30), label_size=24, every=5)
D.text(c, "sea level", 175, 110, 26, D.INK, anchor="l")
D.text(c, "Kaito −25", 200, pos(-25) + 10, 30, (1, 1, 1), anchor="l")
D.text(c, "Ember −30 (deeper)", 200, pos(-30) + 10, 30, (1, 0.9, 0.4), anchor="l")
s.write_to_png(IMG + "/scuba.png")

D.png_number_line(IMG + "/ans_months.png", -160, 20, (-156, -45, 0, 12), label_size=22, every=20)

# --- slides
cover()
ican("compare and order integers. I can write an inequality using a number line.",
     ["Compare two integers with > or <.", "Order a set of integers.", "Use absolute value to compare size (depth, debt)."], 205)
words([("Compare", "قارن", "Find which number is greater or less."),
       ("Order", "رتّب", "Put numbers from least to greatest."),
       ("Inequality", "متباينة", "A statement with > or <.  −3 > −5"),
       ("Greater than  >", "أكبر من", "Farther right on the number line."),
       ("Less than  <", "أصغر من", "Farther left on the number line."),
       ("Absolute value", "القيمة المطلقة", "The distance from 0. |−30| = 30")], 205)

sl = frame("Compare Integers", 205, "On a number line, the number farther to the right is greater.", "Learn: Compare Integers, p. 205.")
pic(sl, IMG + "/compare.png", 0.65, 2.15, w=12.0)
card(sl, 0.6, 4.4, 5.95, 2.4, "FFFFFF", BLUE)
tx(sl, 0.85, 4.5, 5.5, 2.2, [[("Different signs", {"bold": True, "color": DARK})], "A positive is always greater than a negative.", [("2 > −3", {"bold": True, "color": BLUE, "size": 30})]], 22, anchor=MID, space=1.15)
card(sl, 6.8, 4.4, 5.95, 2.4, "FFFFFF", RED)
tx(sl, 7.05, 4.5, 5.5, 2.2, [[("Same signs", {"bold": True, "color": DARK})], "Use the number line. −2 is to the right of −3.", [("−2 > −3", {"bold": True, "color": RED, "size": 30})]], 22, anchor=MID, space=1.15)

sl = frame("Example 1 · Trivia Game", 206, "Justin's score is −5. Desiree's score is −3.", "Example 1, p. 206: −3 > −5, so Desiree has the greater score.")
pic(sl, IMG + "/ex1.png", 0.65, 2.2, w=12.0)
card(sl, 0.6, 4.4, 5.95, 2.4, "FFFFFF", TAN)
tx(sl, 0.85, 4.5, 5.5, 2.2, [[("Part A  Write an inequality.", {"bold": True, "color": DARK})], "−3 is farther to the right.", [("−3 > −5", {"bold": True, "color": RED, "size": 34})]], 22, anchor=MID, space=1.15)
card(sl, 6.8, 4.4, 5.95, 2.4, "FFFFFF", GREEN)
tx(sl, 7.05, 4.5, 5.5, 2.2, [[("Part B  What does it mean?", {"bold": True, "color": DARK})], "Desiree has the greater score."], 24, anchor=MID, space=1.15)

sl = frame("Order a Set of Integers", 207, "Graph the set {−8, 3, −1, 0, 6}. Read the dots from left to right.", "Learn: Order Sets of Integers, p. 207.")
pic(sl, IMG + "/order_set.png", 0.65, 2.3, w=12.0)
card(sl, 0.6, 4.4, 12.1, 2.4, "FFFFFF", GOLD)
tx(sl, 0.85, 4.5, 11.6, 2.2, [[("Least to greatest (left → right):  ", {"bold": True, "color": DARK}), ("−8, −1, 0, 3, 6", {"bold": True, "size": 28})],
   [("Greatest to least (right → left):  ", {"bold": True, "color": DARK}), ("6, 3, 0, −1, −8", {"bold": True, "size": 28})]], 22, anchor=MID, space=1.4)

sl = frame("Example 2 · Lowest Elevations", 207, "Order the continents from least to greatest lowest elevation.", "Example 2, p. 207.")
pic(sl, IMG + "/continents.png", 0.65, 2.1, w=12.0)
card(sl, 0.6, 4.6, 12.1, 2.2, "FFFFFF", GREEN)
tx(sl, 0.85, 4.7, 11.6, 2.0, [[("Least → greatest:", {"bold": True, "color": DARK})],
   [("South America (−105), North America (−86), Antarctica (−50), Australia (−15)", {"bold": True})]], 24, anchor=MID, space=1.3)

sl = frame("Order vs Absolute Value", 209, "Kaito dove to −25 feet. Ember dove to −30 feet. Who went deeper?", "Learn: Distinguish Absolute Value from Order, p. 209.")
pic(sl, IMG + "/scuba.png", 0.7, 2.1, h=4.75)
card(sl, 5.1, 2.3, 7.6, 2.05, "FFFFFF", TAN)
tx(sl, 5.35, 2.4, 7.2, 1.85, [[("Order:  ", {"bold": True, "color": DARK}), ("−25 > −30", {"bold": True, "size": 30})], "But this does NOT mean Kaito went deeper."], 22, anchor=MID, space=1.2)
card(sl, 5.1, 4.6, 7.6, 2.15, "FFFFFF", GREEN)
tx(sl, 5.35, 4.7, 7.2, 1.95, [[("Depth = absolute value:  ", {"bold": True, "color": DARK}), ("|−30| > |−25|", {"bold": True, "size": 30})], "So Ember went deeper."], 22, anchor=MID, space=1.2)

sl = frame("Example 3 · Debt", 210, "Why does a balance less than −$40 mean a debt greater than $40?", "Example 3, p. 210.")
card(sl, 0.6, 2.3, 12.1, 1.3, "FFFFFF", TAN)
tx(sl, 0.85, 2.35, 11.6, 1.2, [[("Try a balance less than −$40:  ", {}), ("−$50", {"bold": True, "color": RED, "size": 30})]], 24, anchor=MID)
for i, (a, b, col) in enumerate([("Order:  −$50 < −$40", "−$50 is the lower balance.", RED), ("Debt:  |−$50| > |−$40|", "A debt of $50 is more than a debt of $40.", GREEN)]):
    y = 3.85 + i * 1.5
    badge(sl, 0.8, y + 0.25, str(i + 1))
    tx(sl, 1.65, y, 11, 1.3, [[(a, {"bold": True, "color": col, "size": 28})], b], 24, anchor=MID)

keynotes([("Farther right", " on a number line = greater.", DARK),
          ("A positive", " is always greater than a negative: 2 > −3.", BLUE),
          ("Two negatives:", " the one closer to 0 is greater: −2 > −3.", RED),
          ("To order,", " graph the numbers and read left to right (least → greatest).", DARK),
          ("Depth, debt, distance:", " compare the absolute values. |−30| > |−25|.", TERRA)], 205)

sl = frame("Check Yourself", 206, "Try these in your notebook. Then look at the next slide.", "Checks, pp. 206 and 208.")
card(sl, 0.6, 2.2, 12.1, 1.9, "FFFFFF", TAN)
tx(sl, 0.85, 2.3, 11.6, 1.7, [[("1  ", {"bold": True, "color": TERRA}), ("Andrew is at −38 feet. Tackle Box Canyon is at −83 feet.", {})], "    Write an inequality to compare the elevations."], 23, anchor=MID, space=1.2)
card(sl, 0.6, 4.3, 12.1, 2.5, "FFFFFF", TAN)
tx(sl, 0.85, 4.4, 11.6, 2.3, [[("2  ", {"bold": True, "color": TERRA}), ("Kesha's phone minutes left each month:", {})],
   "    February −156,  March 12,  April 0,  May −45", "    Order the months from fewest to most minutes left."], 23, anchor=MID, space=1.25)

sl = frame("Check Yourself · Answers", 208, note="Answers.")
card(sl, 0.6, 1.7, 12.1, 1.6, "FFFFFF", GREEN)
tx(sl, 0.85, 1.8, 11.6, 1.4, [[("1  ", {"bold": True, "color": GREEN}), ("−38 > −83", {"bold": True, "color": RED, "size": 30}), ("   (or −83 < −38). Andrew is higher than the canyon.", {})]], 22, anchor=MID)
card(sl, 0.6, 3.55, 12.1, 3.2, "FFFFFF", GREEN)
tx(sl, 0.85, 3.65, 11.6, 0.8, [[("2  ", {"bold": True, "color": GREEN}), ("February (−156), May (−45), April (0), March (12)", {"bold": True})]], 23, anchor=MID)
pic(sl, IMG + "/ans_months.png", 1.0, 4.6, w=11.2)

finish()
