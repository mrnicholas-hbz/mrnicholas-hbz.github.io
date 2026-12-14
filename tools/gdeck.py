"""Generic short web deck from a lesson spec (used for Modules 5 and 6).
In text, "7^5" prints 7 with a superscript 5."""
from deckkit import *


def _lines(sl, x, y, w, h, lines, size=30, align=CENTER, space=1.25):
    paras = []
    for ln in lines:
        if isinstance(ln, tuple): paras.append([(ln[0], {"color": ln[1], "bold": True})])
        else: paras.append([(ln, {})])
    tx(sl, x, y, w, h, paras, size, INK, False, align, MID, space=space)


def example(sp):
    sl = frame(sp["title"], sp["page"], sp.get("prompt"), sp.get("note"))
    if sp.get("pics"):
        card(sl, 0.5, 2.15, 5.3, 4.6, "FFFFFF", TAN)
        n = len(sp["pics"])
        for i, p_ in enumerate(sp["pics"]): pic(sl, p_, 0.6, 2.25 + (4.4 - n * 1.0) / (n + 1) * (i + 1) + i * 1.0, w=5.1)
    elif sp.get("img"):
        pic(sl, sp["img"], 0.5, 2.0, h=4.9)
    else:
        card(sl, 0.5, 2.15, 5.3, 4.6, "FFFFFF", TAN)
        _lines(sl, 0.6, 2.2, 5.1, 4.5, sp["work"], sp.get("wsize", 28))
    steps = sp.get("steps", [])
    st = sp.get("sstep", 0.95 if len(steps) <= 3 else 0.8)
    for i, s_ in enumerate(steps):
        y = 2.25 + i * st; badge(sl, 6.1, y, str(i + 1)); tx(sl, 6.95, y - 0.05, 5.85, 0.8, s_, sp.get("ssize", 22), anchor=MID)
    ay = 2.25 + len(steps) * st + 0.2
    card(sl, 6.1, ay, 6.7, 6.75 - ay, "FFFFFF", GREEN)
    ans = sp["answer"]
    paras = [[(a, {"bold": True, "color": GREEN, "size": sp.get("asize", 32)})] if i == len(ans) - 1 else [(a, {})] for i, a in enumerate(ans)] if isinstance(ans, list) \
        else [[(ans, {"bold": True, "color": GREEN, "size": sp.get("asize", 32)})]]
    tx(sl, 6.1, ay, 6.7, 6.75 - ay, paras, 24, align=CENTER, anchor=MID, space=1.2)


def learn(sp):
    sl = frame(sp["title"], sp["page"], sp.get("sub"), sp.get("note"))
    cards = sp["cards"]; n = len(cards); gap = 0.3
    w = (12.1 - gap * (n - 1)) / n
    top = sp.get("top", 2.1); h = sp.get("h", 4.7)
    for i, cd in enumerate(cards):
        head, body = cd[0], cd[1]; colr = cd[2] if len(cd) > 2 else DARK
        x = 0.6 + i * (w + gap)
        card(sl, x, top, w, h, "FFFFFF", TAN)
        tx(sl, x, top + 0.1, w, 0.7, head, sp.get("hsize", 26), colr, True, CENTER, MID)
        _lines(sl, x + 0.1, top + 0.8, w - 0.2, h - 0.9, body, sp.get("bsize", 24), space=sp.get("space", 1.3))


def check(sp):
    sl = frame("Check Yourself", sp["page"], "Try these in your notebook. Then look at the next slide.", sp.get("note"))
    for i, q in enumerate(sp["qs"]):
        y = 2.2 + i * 2.3
        card(sl, 0.6, y, 12.1, 2.05, "FFFFFF", TAN)
        tx(sl, 0.85, y + 0.05, 11.6, 1.95, [[(f"{i + 1}  ", {"bold": True, "color": TERRA}), (q, {})]], 26, anchor=MID)
    sl = frame("Check Yourself · Answers", sp["page"], note="Answers.")
    for i, (work, ans) in enumerate(sp["ans"]):
        y = 1.75 + i * 2.6
        card(sl, 0.6, y, 12.1, 2.35, "FFFFFF", GREEN)
        tx(sl, 0.85, y + 0.05, 11.6, 2.25, [[(f"{i + 1}  ", {"bold": True, "color": GREEN}), (work, {})], [("    " + ans, {"bold": True, "color": GREEN, "size": 30})]], 24, anchor=MID, space=1.3)


def build(S):
    global OUT, IMG
    setup(S["id"], S["title"], S["module"], S["pages"])
    cover()
    ican(*S["ican"])
    words(S["words"], S["wpage"])
    for sp in S["slides"]:
        {"example": example, "learn": learn}[sp["type"]](sp)
    keynotes(S["keynotes"], S["kpage"])
    check(S["check"])
    finish()
