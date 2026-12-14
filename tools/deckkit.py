"""Deck kit: shared builder for the short web decks (Grade 6 HBZ palette, Josefin Sans).
Usage in a lesson script:
    from deckkit import *
    setup("4-2", "Opposites and Absolute Value", module=4, pages="199–204")
    cover(); ican(text, criteria, page); words([...], page); ... ; finish()
"""
import os, sys, subprocess, glob, re
sys.path.insert(0, os.path.dirname(__file__))
import cairocffi as cairo
import draw as D
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

LOGO = "/home/claude/g6site/assets/logo.png"
TERRA, DARK, TAN, LTAN = "A55F34", "8A4E2B", "D8B898", "E2CDB0"
BG, BOX, GOLD, GREY, INK = "F5F0EA", "FBF4E9", "C9A227", "5A5957", "332B26"
BLUE, RED, GREEN = "1E6FB8", "C62828", "2E7D32"
FONT, AR = "Josefin Sans", "Noto Naskh Arabic"
BOOK = "Reveal Math Course 1"
CENTER, LEFT = PP_ALIGN.CENTER, PP_ALIGN.LEFT
MID = MSO_ANCHOR.MIDDLE

SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
prs = None; BLANK = None; L = {}; OUT = IMG = ""; NOTES = {}


def setup(lid, title, module, pages):
    global prs, BLANK, OUT, IMG
    L.update(id=lid, title=title, module=module, pages=pages)
    OUT = f"/home/claude/g6site/out/{lid}"; IMG = OUT + "/img"; os.makedirs(IMG, exist_ok=True)
    prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    BLANK = prs.slide_layouts[6]
    return OUT, IMG


def surf(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)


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


def tx(sl, x, y, w, h, runs, size=24, color=INK, bold=False, align=LEFT, anchor=MSO_ANCHOR.TOP, font=FONT, space=1.0):
    """runs: str or list of paragraphs; each paragraph str or list of (text, {opts})."""
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08)
    paras = runs if isinstance(runs, list) else [runs]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align; para.line_spacing = space
        parts = p if isinstance(p, list) else [(p, {})]
        for t0, o in parts:
            t0 = re.sub("[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m.group(0).translate(SUP), t0)
            for k, t in enumerate(re.split(r"\^(\d+)", t0)):  # "7^5" -> 7 with superscript 5
                if not t: continue
                r = para.add_run(); r.text = t
                f = r.font; f.name = o.get("font", font); f.size = Pt(o.get("size", size))
                f.bold = o.get("bold", bold); f.color.rgb = rgb(o.get("color", color))
                if k % 2: r.font._element.set("baseline", "30000")
    return tb


def frame(title, page=None, sub=None, note=None):
    sl = prs.slides.add_slide(BLANK)
    bg = sl.background.fill; bg.solid(); bg.fore_color.rgb = rgb(BG)
    box(sl, 0, 0, 13.333, 1.3, TERRA); box(sl, 0, 1.3, 13.333, 0.08, GOLD)
    tx(sl, 0.45, 0.17, 10.5, 1.0, title, 36, "FFFFFF", True, anchor=MID)
    box(sl, 11.95, 0.12, 1.06, 1.06, "FFFFFF", shape=MSO_SHAPE.OVAL)
    sl.shapes.add_picture(LOGO, Inches(12.03), Inches(0.18), height=Inches(0.94))
    foot = f"Grade 6 Math · Lesson {L['id']} {L['title']}"
    if page: foot += f"  ·  {BOOK}, p. {page}"
    tx(sl, 0.45, 7.02, 12.4, 0.4, foot, 13, GREY)
    if sub: tx(sl, 0.45, 1.42 if len(sub) > 80 else 1.5, 12.4, 0.7, sub, 22 if len(sub) <= 80 else 17, DARK, True, space=0.95)
    if note: NOTES[len(prs.slides)] = note
    return sl


def card(sl, x, y, w, h, fill=BOX, line=TAN):
    return box(sl, x, y, w, h, fill, line, MSO_SHAPE.ROUNDED_RECTANGLE, 0.06)


def pic(sl, path, x, y, w=None, h=None):
    return sl.shapes.add_picture(path, Inches(x), Inches(y), Inches(w) if w else None, Inches(h) if h else None)


def badge(sl, x, y, label, fill=TERRA, d=0.65, size=24):
    box(sl, x, y, d, d, fill, shape=MSO_SHAPE.OVAL)
    tx(sl, x, y, d, d, label, size, "FFFFFF", True, CENTER, MID)


# ------------------------------------------------------------------ standard slides
def cover():
    sl = prs.slides.add_slide(BLANK)
    bg = sl.background.fill; bg.solid(); bg.fore_color.rgb = rgb(BG)
    box(sl, 0, 5.55, 13.333, 1.95, TERRA); box(sl, 0, 5.47, 13.333, 0.08, GOLD)
    sl.shapes.add_picture(LOGO, Inches(5.27), Inches(0.35), height=Inches(2.9))
    tx(sl, 0.5, 3.35, 12.33, 0.6, f"Module {L['module']} · Lesson {L['id']}", 28, DARK, True, CENTER)
    tx(sl, 0.5, 3.9, 12.33, 1.1, L["title"], 60 if len(L["title"]) < 24 else 48, INK, True, CENTER)
    tx(sl, 0.5, 5.85, 12.33, 0.6, "Grade 6 Math · Hamdan Bin Zayed School", 28, "FFFFFF", True, CENTER)
    tx(sl, 0.5, 6.45, 12.33, 0.5, f"{BOOK}, pages {L['pages']}", 20, "FFFFFF", False, CENTER)
    NOTES[len(prs.slides)] = f"Cover. Book: {BOOK}, Lesson {L['id']}, pp. {L['pages']}."


def ican(text, criteria, page):
    sl = frame("Today I Can", page, note=f"I Can statement from the book, p. {page}, simplified for EAL learners.")
    card(sl, 0.6, 1.75, 12.1, 1.7, "FFFFFF", GOLD)
    tx(sl, 0.9, 1.9, 11.5, 1.45, [[("I can ", {"bold": True, "color": TERRA}), (text, {})]], 28, INK, anchor=MID)
    tx(sl, 0.6, 3.75, 12, 0.6, "Success Looks Like", 26, DARK, True)
    for i, cr in enumerate(criteria):
        y = 4.4 + i * 0.82
        badge(sl, 0.7, y, "✓", GREEN, 0.6)
        tx(sl, 1.5, y, 11, 0.6, cr, 26, INK, anchor=MID)


def words(rows, page):
    """rows: (English, Arabic, meaning[, color])"""
    sl = frame("Key Words", page, note=f"Vocabulary from the book, p. {page}.")
    for x, w, t in ((0.5, 3.4, "Word"), (3.95, 2.9, "Arabic"), (6.9, 5.95, "Meaning")):
        box(sl, x, 1.6, w, 0.55, DARK); tx(sl, x, 1.6, w, 0.55, t, 20, "FFFFFF", True, CENTER, MID)
    hh = min(0.95, 4.7 / len(rows))
    for i, r in enumerate(rows):
        en, ar, m = r[:3]; c = r[3] if len(r) > 3 else INK
        y = 2.22 + i * hh
        fill = "FFFFFF" if i % 2 == 0 else BOX
        for x, w in ((0.5, 3.4), (3.95, 2.9), (6.9, 5.95)): box(sl, x, y, w, hh - 0.07, fill, LTAN)
        tx(sl, 0.6, y, 3.2, hh - 0.07, en, 24, c, True, anchor=MID)
        tx(sl, 3.95, y, 2.9, hh - 0.07, ar, 24, INK, True, CENTER, MID, font=AR)
        tx(sl, 7.0, y, 5.8, hh - 0.07, m, 19, INK, anchor=MID)


def keynotes(points, page):
    """points: (bold lead, rest, color)"""
    sl = frame("Key Notes · Copy These", page, note="Summary of the lesson.")
    card(sl, 0.6, 1.65, 12.1, 5.2, "FFFFFF", GOLD)
    step = min(0.82, 5.0 / len(points))
    for i, (b, r, c) in enumerate(points):
        tx(sl, 0.95, 1.85 + i * step, 11.5, step - 0.05, [[("• ", {"color": GOLD, "bold": True}), (b, {"bold": True, "color": c}), (r, {})]], 23, anchor=MID)


def finish():
    for i, sl in enumerate(prs.slides, 1):
        if i in NOTES: sl.notes_slide.notes_text_frame.text = NOTES[i]
    name = f"Lesson_{L['id']}_{L['title'].replace(' ', '_')}_Web_Slides"
    path = f"{OUT}/{name}.pptx"; prs.save(path)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", OUT, path], capture_output=True, timeout=240)
    sd = OUT + "/slides"; os.makedirs(sd, exist_ok=True)
    for f in glob.glob(sd + "/*"): os.remove(f)
    subprocess.run(["pdftoppm", "-r", "96", "-jpeg", "-jpegopt", "quality=85", f"{OUT}/{name}.pdf", sd + "/s"], check=True)
    for f in glob.glob(sd + "/s-*.jpg"):  # normalise names to s-01.jpg
        n = int(f.rsplit("-", 1)[1].split(".")[0]); os.rename(f, f"{sd}/s-{n:02d}.jpg")
    print("saved", len(prs.slides), "slides ->", path)
    return path
