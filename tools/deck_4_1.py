"""Lesson 4-1 Represent Integers — short web deck (self-study). Grade 6 HBZ palette."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import cairocffi as cairo
import draw as D
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

OUT = "/home/claude/g6site/out/4-1"
IMG = OUT + "/img"
os.makedirs(IMG, exist_ok=True)
LOGO = "/home/claude/g6site/assets/logo.png"

TERRA, DARK, TAN, LTAN = "A55F34", "8A4E2B", "D8B898", "E2CDB0"
BG, BOX, GOLD, GREY, INK = "F5F0EA", "FBF4E9", "C9A227", "5A5957", "332B26"
BLUE, RED, GREEN = "1E6FB8", "C62828", "2E7D32"
FONT, AR = "Josefin Sans", "Noto Naskh Arabic"
PAGES = "Reveal Math Course 1"

# ------------------------------------------------------------------ images
def surf(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)

D.png_number_line(IMG + "/line_blank.png", -5, 5)
D.png_number_line(IMG + "/line_set_2_-3_0.png", -5, 5, (2, -3, 0))
D.png_number_line(IMG + "/line_ex2.png", -5, 5, (-4, 2, -1))
D.png_number_line(IMG + "/line_check.png", -5, 5, (-3, 1, 0))

# coloured big-idea line with braces
s, c = surf(1600, 330)
pos = D.number_line(c, 20, 1580, 170, -5, 5, label_size=36)
D.text(c, "Negative integers", (pos(-5) + pos(-1)) / 2, 70, 44, D.NEG)
D.text(c, "Positive integers", (pos(1) + pos(5)) / 2, 70, 44, D.POS)
D.text(c, "Zero", pos(0), 70, 40, D.ZERO)
D.text(c, "less than 0", (pos(-5) + pos(-1)) / 2, 300, 32, D.NEG, bold=False)
D.text(c, "greater than 0", (pos(1) + pos(5)) / 2, 300, 32, D.POS, bold=False)
D.text(c, "neither", pos(0), 300, 32, D.ZERO, bold=False)
s.write_to_png(IMG + "/big_idea.png")

# vertical line {2, -3, 0}
s, c = surf(360, 760)
D.vertical_line(c, 230, 20, 740, -5, 5, dots=(2, -3, 0), label_size=30)
s.write_to_png(IMG + "/vert_set.png")

# Death Valley: sea level vs -282 ft
s, c = surf(700, 760)
c.set_source_rgb(0.80, 0.90, 0.97); c.rectangle(0, 0, 700, 190); c.fill()  # sky
c.set_source_rgb(0.86, 0.72, 0.55); c.move_to(0, 190); c.line_to(700, 190); c.line_to(700, 760); c.line_to(0, 760); c.fill()
c.set_source_rgb(0.74, 0.58, 0.41)
c.move_to(330, 190); c.curve_to(380, 640, 560, 640, 640, 190); c.fill()  # valley
c.set_source_rgb(*D.INK); c.set_line_width(5); c.move_to(170, 30); c.line_to(170, 730); c.stroke()
for yy, lab, colr in ((190, "0", D.ZERO), (600, "−282", D.NEG)):
    c.set_line_width(4); c.move_to(150, yy); c.line_to(190, yy); c.stroke()
    D.text(c, lab, 130, yy + 12, 38, colr, anchor="r")
D.text(c, "sea level", 205, 175, 30, D.INK, anchor="l")
c.set_source_rgb(*D.NEG); c.arc(170, 600, 15, 0, 6.2832); c.fill()
c.set_dash([10, 8]); c.set_line_width(3); c.move_to(185, 600); c.line_to(470, 600); c.stroke(); c.set_dash([])
D.text(c, "282 ft below", 480, 660, 30, D.NEG, anchor="l")
s.write_to_png(IMG + "/death_valley.png")

# football: 10-yard loss arrow
s, c = surf(1600, 330)
pos = D.number_line(c, 20, 1580, 200, -12, 4, label_size=26)
c.set_source_rgb(*D.NEG); c.set_line_width(9)
c.move_to(pos(0), 110); c.line_to(pos(-10) + 26, 110); c.stroke()
c.move_to(pos(-10), 110); c.line_to(pos(-10) + 34, 90); c.line_to(pos(-10) + 34, 130); c.close_path(); c.fill()
D.text(c, "lose 10 yards", (pos(0) + pos(-10)) / 2, 80, 40, D.NEG)
c.arc(pos(-10), 200, 16, 0, 6.2832); c.fill()
s.write_to_png(IMG + "/football.png")

# ------------------------------------------------------------------ deck
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def rgb(h): return RGBColor.from_string(h)


def box(sl, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE, radius=None):
    sh = sl.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(2)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    return sh


def tx(sl, x, y, w, h, runs, size=24, color=INK, bold=False, align=PP_ALIGN.LEFT,
       anchor=MSO_ANCHOR.TOP, font=FONT, space=1.0):
    """runs: str or list of paragraphs; each paragraph str or list of (text, {opts})."""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08)
    paras = runs if isinstance(runs, list) else [runs]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align; para.line_spacing = space
        parts = p if isinstance(p, list) else [(p, {})]
        for t, o in parts:
            r = para.add_run(); r.text = t
            f = r.font; f.name = o.get("font", font); f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold); f.color.rgb = rgb(o.get("color", color))
    return tb


def frame(title, page=None, sub=None):
    sl = prs.slides.add_slide(BLANK)
    bg = sl.background.fill; bg.solid(); bg.fore_color.rgb = rgb(BG)
    box(sl, 0, 0, 13.333, 1.3, TERRA)
    box(sl, 0, 1.3, 13.333, 0.08, GOLD)
    tx(sl, 0.45, 0.17, 10.5, 1.0, title, 36, "FFFFFF", True, anchor=MSO_ANCHOR.MIDDLE)
    box(sl, 11.95, 0.12, 1.06, 1.06, "FFFFFF", shape=MSO_SHAPE.OVAL)
    sl.shapes.add_picture(LOGO, Inches(12.03), Inches(0.18), height=Inches(0.94))
    foot = "Grade 6 Math · Lesson 4-1 Represent Integers"
    if page: foot += f"  ·  {PAGES}, p. {page}"
    tx(sl, 0.45, 7.02, 12.4, 0.4, foot, 13, GREY)
    if sub:
        tx(sl, 0.45, 1.5, 12.4, 0.6, sub, 22, DARK, True)
    return sl


def card(sl, x, y, w, h, fill=BOX, line=TAN):
    return box(sl, x, y, w, h, fill, line, MSO_SHAPE.ROUNDED_RECTANGLE, 0.06)


def pic(sl, path, x, y, w=None, h=None):
    return sl.shapes.add_picture(path, Inches(x), Inches(y),
                                 Inches(w) if w else None, Inches(h) if h else None)


notes = {}

# 1 Cover --------------------------------------------------------------
sl = prs.slides.add_slide(BLANK)
bg = sl.background.fill; bg.solid(); bg.fore_color.rgb = rgb(BG)
box(sl, 0, 0, 13.333, 7.5, BG)
box(sl, 0, 5.55, 13.333, 1.95, TERRA); box(sl, 0, 5.47, 13.333, 0.08, GOLD)
sl.shapes.add_picture(LOGO, Inches(5.27), Inches(0.35), height=Inches(2.9))
tx(sl, 0.5, 3.35, 12.33, 0.6, "Module 4 · Lesson 4-1", 28, DARK, True, PP_ALIGN.CENTER)
tx(sl, 0.5, 3.9, 12.33, 1.1, "Represent Integers", 60, INK, True, PP_ALIGN.CENTER)
tx(sl, 0.5, 5.85, 12.33, 0.6, "Grade 6 Math · Hamdan Bin Zayed School", 28, "FFFFFF", True, PP_ALIGN.CENTER)
tx(sl, 0.5, 6.45, 12.33, 0.5, f"{PAGES}, pages 193–198", 20, "FFFFFF", False, PP_ALIGN.CENTER)
notes[1] = "Cover. Book: Reveal Math Course 1, Lesson 4-1, pp. 193–198."

# 2 I Can -----------------------------------------------------------------
sl = frame("Today I Can", 193)
card(sl, 0.6, 1.75, 12.1, 1.7, "FFFFFF", GOLD)
tx(sl, 0.9, 1.9, 11.5, 1.45,
   [[("I can ", {"bold": True, "color": TERRA}),
     ("use positive and negative numbers, and 0, to show amounts in real life. "
      "I can show them on a number line.", {})]], 28, INK, anchor=MSO_ANCHOR.MIDDLE)
tx(sl, 0.6, 3.75, 12, 0.6, "Success Looks Like", 26, DARK, True)
crit = ["Write an integer for a real-life situation.",
        "Explain what 0 means in the situation.",
        "Graph a set of integers on a number line."]
for i, cr in enumerate(crit):
    y = 4.4 + i * 0.82
    box(sl, 0.7, y, 0.6, 0.6, GREEN, shape=MSO_SHAPE.OVAL)
    tx(sl, 0.7, y, 0.6, 0.6, "✓", 24, "FFFFFF", True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    tx(sl, 1.5, y, 11, 0.6, cr, 26, INK, anchor=MSO_ANCHOR.MIDDLE)
notes[2] = "I Can statement from the book, p. 193, simplified for EAL learners."

# 3 Key words -------------------------------------------------------------
sl = frame("Key Words", 193)
words = [("Integer", "عدد صحيح", "Whole numbers and their opposites: … −1, 0, 1 …"),
         ("Positive Integer", "عدد صحيح موجب", "An integer greater than 0.  Example: 7"),
         ("Negative Integer", "عدد صحيح سالب", "An integer less than 0. It has a − sign.  Example: −7"),
         ("Number Line", "خط الأعداد", "A line that shows numbers in order."),
         ("Sea Level", "مستوى سطح البحر", "The height of the sea. We call it 0.")]
hdr_y = 1.6
for x, w, t in ((0.5, 3.4, "Word"), (3.95, 2.9, "Arabic"), (6.9, 5.95, "Meaning")):
    box(sl, x, hdr_y, w, 0.55, DARK)
    tx(sl, x, hdr_y, w, 0.55, t, 20, "FFFFFF", True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
for i, (en, ar, m) in enumerate(words):
    y = 2.22 + i * 0.95
    fill = "FFFFFF" if i % 2 == 0 else BOX
    for x, w in ((0.5, 3.4), (3.95, 2.9), (6.9, 5.95)):
        box(sl, x, y, w, 0.88, fill, LTAN)
    c = BLUE if "Positive" in en else RED if "Negative" in en else INK
    tx(sl, 0.6, y, 3.2, 0.88, en, 24, c, True, anchor=MSO_ANCHOR.MIDDLE)
    tx(sl, 3.95, y, 2.9, 0.88, ar, 24, INK, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, font=AR)
    tx(sl, 7.0, y, 5.8, 0.88, m, 19, INK, anchor=MSO_ANCHOR.MIDDLE)
notes[3] = "Vocabulary from p. 193 (integer, positive integer, negative integer), plus number line and sea level used in the examples."

# 4 Big idea --------------------------------------------------------------
sl = frame("The Big Idea", 193, "Integers: … −3, −2, −1, 0, 1, 2, 3 …   The dots mean the numbers keep going.")
pic(sl, IMG + "/big_idea.png", 0.65, 2.35, w=12.0)
card(sl, 0.6, 5.0, 3.9, 1.8, "FDECEC", RED)
tx(sl, 0.75, 5.1, 3.6, 1.6, [[("Negative", {"bold": True, "color": RED})], "less than 0, has a − sign"], 22, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
card(sl, 4.72, 5.0, 3.9, 1.8, "EEEEEE", GREY)
tx(sl, 4.87, 5.1, 3.6, 1.6, [[("Zero", {"bold": True, "color": GREY})], "not negative, not positive"], 22, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
card(sl, 8.84, 5.0, 3.9, 1.8, "E8F0FA", BLUE)
tx(sl, 8.99, 5.1, 3.6, 1.6, [[("Positive", {"bold": True, "color": BLUE})], "greater than 0, + sign is optional"], 22, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
notes[4] = "Learn: Use Integers to Represent Quantities, p. 193."

# 5 Real life: temperatures ----------------------------------------------
sl = frame("Integers in Real Life", 194, "Anabeth writes down the temperature in two cities.")
card(sl, 0.8, 2.4, 5.6, 3.6, "FFF6E5", GOLD)
tx(sl, 0.8, 2.6, 5.6, 0.7, "Miami, Florida", 28, INK, True, PP_ALIGN.CENTER)
tx(sl, 0.8, 3.4, 5.6, 1.4, "80°", 88, BLUE, True, PP_ALIGN.CENTER)
tx(sl, 0.8, 4.95, 5.6, 0.7, "warm: above 0 → positive", 22, BLUE, False, PP_ALIGN.CENTER)
card(sl, 6.95, 2.4, 5.6, 3.6, "EAF3FB", BLUE)
tx(sl, 6.95, 2.6, 5.6, 0.7, "Caribou, Maine", 28, INK, True, PP_ALIGN.CENTER)
tx(sl, 6.95, 3.4, 5.6, 1.4, "−10°", 88, RED, True, PP_ALIGN.CENTER)
tx(sl, 6.95, 4.95, 5.6, 0.7, "very cold: below 0 → negative", 22, RED, False, PP_ALIGN.CENTER)
tx(sl, 0.8, 6.25, 11.8, 0.6, "Words like below, loss, owe, withdraw usually mean a negative integer.", 22, DARK, True, PP_ALIGN.CENTER)
notes[5] = "Opening situation, p. 194 (Miami 80 degrees, Caribou −10 degrees)."

# 6 Example 1: football --------------------------------------------------
sl = frame("Example 1 · Football", 194, "A football team has a 10-yard loss in one play.")
pic(sl, IMG + "/football.png", 0.65, 2.2, w=12.0)
card(sl, 0.6, 4.85, 5.95, 1.95, "FFFFFF", RED)
tx(sl, 0.8, 4.95, 5.6, 1.8, [[("Part A  Write an integer.", {"bold": True, "color": DARK})],
   [("Loss means negative.  ", {}), ("−10", {"bold": True, "color": RED, "size": 34})]], 24, anchor=MSO_ANCHOR.MIDDLE)
card(sl, 6.8, 4.85, 5.95, 1.95, "FFFFFF", GREY)
tx(sl, 7.0, 4.95, 5.6, 1.8, [[("Part B  What does 0 mean?", {"bold": True, "color": DARK})],
   "0 means no yards gained and no yards lost."], 24, anchor=MSO_ANCHOR.MIDDLE)
notes[6] = "Example 1, p. 194: a 10-yard loss is −10; 0 means no yards gained or lost."

# 7 Check: Death Valley --------------------------------------------------
sl = frame("Example · Death Valley", 195, "Death Valley is 282 feet below sea level.")
pic(sl, IMG + "/death_valley.png", 0.7, 2.1, h=4.75)
card(sl, 5.6, 2.3, 7.1, 2.0, "FFFFFF", RED)
tx(sl, 5.85, 2.4, 6.7, 1.8, [[("Part A  Write an integer.", {"bold": True, "color": DARK})],
   [("Below means negative.  ", {}), ("−282", {"bold": True, "color": RED, "size": 34})]], 24, anchor=MSO_ANCHOR.MIDDLE)
card(sl, 5.6, 4.6, 7.1, 2.0, "FFFFFF", GREY)
tx(sl, 5.85, 4.7, 6.7, 1.8, [[("Part B  What does 0 mean?", {"bold": True, "color": DARK})],
   "0 means sea level."], 24, anchor=MSO_ANCHOR.MIDDLE)
notes[7] = "Check, p. 195: Death Valley, 282 feet below sea level, is −282; 0 is sea level."

# 8 Graph integers rule ---------------------------------------------------
sl = frame("Graph Integers on a Number Line", 195, "To graph an integer, put a dot on the number line.")
pic(sl, IMG + "/line_set_2_-3_0.png", 0.5, 2.3, w=8.6)
pic(sl, IMG + "/vert_set.png", 10.2, 1.55, h=5.35)
tx(sl, 0.6, 3.75, 8.4, 0.6, "The set {2, −3, 0} on two number lines.", 22, DARK, True)
card(sl, 0.6, 4.45, 8.4, 2.4, "FFFFFF", TAN)
tx(sl, 0.85, 4.55, 8.0, 2.2, [
    [("Positive: ", {"bold": True, "color": BLUE}), ("right of 0, or above 0", {})],
    [("Negative: ", {"bold": True, "color": RED}), ("left of 0, or below 0", {})],
    [("Braces { } ", {"bold": True, "color": DARK}), ("show a set of numbers.", {})]], 24, space=1.25, anchor=MSO_ANCHOR.MIDDLE)
notes[8] = "Learn: Graph Integers on a Number Line, p. 195 — the set {2, −3, 0} on horizontal and vertical number lines."

# 9 Example 2 -------------------------------------------------------------
sl = frame("Example 2 · Graph a Set", 196, "Graph the set of integers {−4, 2, −1} on the number line.")
pic(sl, IMG + "/line_ex2.png", 0.65, 2.3, w=12.0)
steps = [("1", "Find −4. It is 4 to the left of 0. Put a dot."),
         ("2", "Find 2. It is 2 to the right of 0. Put a dot."),
         ("3", "Find −1. It is 1 to the left of 0. Put a dot.")]
for i, (n, s_) in enumerate(steps):
    y = 4.3 + i * 0.85
    box(sl, 0.8, y, 0.65, 0.65, TERRA, shape=MSO_SHAPE.OVAL)
    tx(sl, 0.8, y, 0.65, 0.65, n, 24, "FFFFFF", True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    tx(sl, 1.65, y, 11, 0.65, s_, 26, INK, anchor=MSO_ANCHOR.MIDDLE)
notes[9] = "Example 2, p. 196: graph {−4, 2, −1}."

# 10 Key notes ------------------------------------------------------------
sl = frame("Key Notes · Copy These", 193)
pts = [("Integers", " are … −3, −2, −1, 0, 1, 2, 3 …"),
       ("Negative", " integers are less than 0. Write them with a − sign."),
       ("Positive", " integers are greater than 0."),
       ("Zero", " is neither negative nor positive."),
       ("Below, loss, owe, withdraw", " → negative.   Above, gain, rise, deposit → positive."),
       ("To graph", ", put a dot on the number line.")]
card(sl, 0.6, 1.65, 12.1, 5.2, "FFFFFF", GOLD)
for i, (b, r) in enumerate(pts):
    c = RED if b == "Negative" else BLUE if b == "Positive" else DARK
    tx(sl, 0.95, 1.85 + i * 0.82, 11.5, 0.75, [[("• ", {"color": GOLD, "bold": True}), (b, {"bold": True, "color": c}), (r, {})]], 24, anchor=MSO_ANCHOR.MIDDLE)
notes[10] = "Summary of pp. 193–196."

# 11 Check yourself -------------------------------------------------------
sl = frame("Check Yourself", 196, "Try these in your notebook. Then look at the next slide.")
card(sl, 0.6, 2.25, 12.1, 2.2, "FFFFFF", TAN)
tx(sl, 0.85, 2.35, 11.6, 0.6, [[("1  ", {"bold": True, "color": TERRA}), ("Graph the set {−3, 1, 0} on a number line.", {})]], 24)
pic(sl, IMG + "/line_blank.png", 1.2, 3.05, w=10.8)
card(sl, 0.6, 4.75, 12.1, 2.0, "FFFFFF", TAN)
tx(sl, 0.85, 4.85, 11.6, 1.8, [[("2  ", {"bold": True, "color": TERRA}), ("A dolphin is 20 feet below sea level.", {})],
   [("    a) Write an integer.     b) What does 0 mean?", {})]], 24, space=1.3)
notes[11] = "Check, p. 196 ({−3, 1, 0}) and Practice 6, p. 197 (dolphin)."

# 12 Answers --------------------------------------------------------------
sl = frame("Check Yourself · Answers", 197)
card(sl, 0.6, 1.7, 12.1, 2.6, "FFFFFF", GREEN)
tx(sl, 0.85, 1.8, 11.6, 0.6, [[("1  ", {"bold": True, "color": GREEN}), ("Dots at −3, 0 and 1:", {})]], 24)
pic(sl, IMG + "/line_check.png", 1.2, 2.5, w=10.8)
card(sl, 0.6, 4.6, 12.1, 2.15, "FFFFFF", GREEN)
tx(sl, 0.85, 4.7, 11.6, 1.95, [[("2  a) ", {"bold": True, "color": GREEN}), ("−20", {"bold": True, "color": RED, "size": 30}), ("   (below means negative)", {})],
   [("    b) ", {"bold": True, "color": GREEN}), ("0 means sea level.", {})]], 24, space=1.3)
notes[12] = "Answers."

for i, sl in enumerate(prs.slides, 1):
    if i in notes:
        sl.notes_slide.notes_text_frame.text = notes[i]

prs.save(OUT + "/Lesson_4-1_Represent_Integers_Web_Slides.pptx")
print("saved", len(prs.slides), "slides")
