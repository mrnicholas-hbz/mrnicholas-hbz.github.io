"""Lesson 6-6 Inequalities. Book pp. 377–390."""
import os
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"
GRN = (0x2E / 255, 0x7D / 255, 0x32 / 255)


def ineq(c, x0, x1, y, lo, hi, v, d, closed, k=1.0, label_size=28, lw=5):
    """Number line with an inequality graph; k (0..1) grows the arrow."""
    import draw as D
    pos = D.number_line(c, x0, x1, y, lo, hi, label_size=label_size, color_labels=False, lw=lw)
    if k <= 0: return pos
    end = (x1 - 8) if d == "r" else (x0 + 8)
    xe = pos(v) + (end - pos(v)) * min(1, k)
    c.set_source_rgb(*GRN); c.set_line_width(lw * 2.5)
    c.move_to(pos(v), y); c.line_to(xe, y); c.stroke()
    if k >= 1:
        s = 1 if d == "r" else -1
        c.move_to(end + s * 6, y); c.line_to(end - s * lw * 5, y - lw * 4); c.line_to(end - s * lw * 5, y + lw * 4); c.close_path(); c.fill()
    c.arc(pos(v), y, lw * 3.4, 0, 6.2832)
    if closed: c.fill()
    else:
        c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(*GRN); c.set_line_width(lw * 1.3); c.stroke()
    return pos


def img(path, lo, hi, v, d, closed, label):
    import cairocffi as cairo, draw as D
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 330); c = cairo.Context(s)
    c.set_source_rgb(1, 1, 1); c.paint()
    D.text(c, label, 450, 70, 60, D.INK)
    ineq(c, 20, 880, 170, lo, hi, v, d, closed, label_size=40, lw=8)
    s.write_to_png(path)


if __name__ == "__main__" or os.environ.get("MAKE_DECK"):
    pass

IMGDIR = "/home/claude/g6site/out/6-6/img"
os.makedirs(IMGDIR, exist_ok=True)
for name, args in {"g1": (-1, 6, 3, "r", False, "x > 3"), "g2": (-3, 4, 2, "l", True, "x ≤ 2"),
                   "g3": (-8, 0, -5.75, "l", False, "x < −5.75"), "g4": (-1, 6, 3, "r", False, "")}.items():
    if not os.path.exists(f"{IMGDIR}/{name}.png"):
        import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        img(f"{IMGDIR}/{name}.png", *args)

DECK = {
    "id": "6-6", "title": "Inequalities", "module": 6, "pages": "377–390",
    "ican": ("write inequalities, find their solutions and graph them on a number line.",
             ["Match words to <, >, ≤ and ≥.", "Test values to find solutions.", "Graph with an open or closed dot."], 377),
    "words": [("Inequality", "المتباينة", "A math sentence with <, >, ≤ or ≥."),
              ("Solution", "الحل", "A value that makes the inequality true."),
              ("Open dot", "نقطة مفرغة", "The number is NOT included (< or >)."),
              ("Closed dot", "نقطة مظللة", "The number IS included (≤ or ≥)."),
              ("At least / at most", "على الأقل / على الأكثر", "≥ and ≤")], "wpage": 377,
    "slides": [
        {"type": "learn", "title": "Inequality Symbols", "page": 377, "sub": "An equation has one solution. An inequality has many solutions.",
         "note": "Learn: Inequalities, p. 377.",
         "cards": [("<", ["less than", "fewer than"], R), ("≤", ["at most", "no more than"], R), (">", ["greater than", "more than"], B), ("≥", ["at least", "no less than"], B)],
         "bsize": 24, "hsize": 44, "h": 3.2},
        {"type": "example", "title": "Example 1 · Write an Inequality", "page": 379, "prompt": "In some states, you must be at least 16 years old to drive. Write an inequality.",
         "note": "Example 1, p. 379: a ≥ 16.",
         "work": [("age is at least 16", D_), "", "Let a = age.", "\"at least\" means ≥", ("a ≥ 16", G)], "wsize": 28,
         "steps": ["Find the key words: at least.", "Define the variable: a = age.", "16 is allowed, so use ≥."], "answer": "a ≥ 16"},
        {"type": "example", "title": "Graph an Inequality", "page": 380, "prompt": "Open dot: the number is not a solution. Closed dot: it is a solution.",
         "note": "Learn: Graph Inequalities, pp. 380–381.", "img": None,
         "steps": ["x > 3: open dot at 3, arrow right.", "x ≤ 2: closed dot at 2, arrow left.", "The arrow shows all the solutions."], "answer": ["< >  open dot", "≤ ≥  closed dot"], "asize": 28},
        {"type": "example", "title": "Example 2 · Graph x < −5.75", "page": 381, "prompt": "Graph the inequality x < −5.75.",
         "note": "Example 2, p. 381.", "img": None,
         "steps": ["< means open dot at −5.75.", "Less than means arrow to the LEFT.", "Every number on the arrow is a solution."], "answer": "open dot, arrow left"},
        {"type": "example", "title": "Example 4 · Find Solutions", "page": 383, "prompt": "Which of 6, 7 and 8 are solutions of a + 4 ≤ 11?",
         "note": "Example 4, p. 383: 6 and 7.",
         "work": ["a = 6:  10 ≤ 11   ✓", "a = 7:  11 ≤ 11   ✓", "a = 8:  12 ≤ 11   ✗"], "wsize": 28,
         "steps": ["Substitute each value.", "Is the sentence true?", "11 ≤ 11 is true: equal is allowed."], "answer": "6 and 7"},
        {"type": "example", "title": "Example 6 · T-Shirts", "page": 385, "prompt": "Raven has $60. T-shirts cost $8.40 each. 60 ≥ 8.40t. How many T-shirts can she buy?",
         "note": "Example 6, p. 385: at most 7.",
         "work": ["t = 9:  60 ≥ 75.60   ✗", "t = 8:  60 ≥ 67.20   ✗", ("t = 7:  60 ≥ 58.80   ✓", G)], "wsize": 26,
         "steps": ["Try 9, the number of teammates.", "Too much? Try fewer.", "7 works, so 7 or fewer."], "answer": "no more than 7"},
    ],
    "keynotes": [("<", " less than, fewer than.   ≤  at most, no more than.", R), (">", " greater than, more than.   ≥  at least, no less than.", B),
                 ("Open dot:", " < or >. Closed dot: ≤ or ≥.", G), ("Arrow:", " left for less, right for greater.", T_),
                 ("Solutions:", " substitute. True? It is a solution.", D_)], "kpage": 377,
    "check": {"page": 379, "note": "Checks and Practice, pp. 379–389.",
              "qs": ["A hotel allows dogs that weigh less than 50 pounds. Write an inequality.", "Which of 4, 5 and 6 are solutions of t + 7 ≤ 12?"],
              "ans": [("Let w = weight. \"less than\" means <", "w < 50"), ("4 + 7 = 11 ≤ 12 ✓, 5 + 7 = 12 ≤ 12 ✓, 6 + 7 = 13 ✗", "4 and 5")]},
}
# the two graph slides use pictures instead of work lines
DECK["slides"][2]["img"] = None
DECK["slides"][2]["work"] = ["x > 3", "", "x ≤ 2"]
DECK["slides"][3]["work"] = ["x < −5.75"]
DECK["slides"][2]["pics"] = [IMGDIR + "/g1.png", IMGDIR + "/g2.png"]
DECK["slides"][3]["pics"] = [IMGDIR + "/g3.png"]

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson six six. Inequalities. Our last lesson of term two. Let's go!", "Today: Lesson 6-6. Inequalities. The last lesson of Term 2! Let's go!", None, 1.04)]),
    ("words", [("An inequality compares numbers. It uses these signs.", "An inequality uses these signs.", None, 1.0),
               ("At least, means greater than or equal to.", "\"at least\" means ≥", "l1", 1.0),
               ("At most, means less than or equal to.", "\"at most\" means ≤", "l2", 1.0),
               ("You must be at least eighteen to vote. So, a is greater than or equal to eighteen.", "At least 18 to vote: a ≥ 18.", "ans", 0.98)]),
    ("graph", [("Let's graph x is greater than three.", "Graph x > 3.", None, 1.0),
               ("Three is not included, so we draw an open dot at three.", "3 is not included: open dot at 3.", "l1", 1.0),
               ("Greater means the arrow goes to the right!", "Greater: the arrow goes right!", "l2", 1.0),
               ("For x is less than or equal to two, three is gone. Two is included. Closed dot, arrow left.", "x ≤ 2: closed dot at 2, arrow left.", "l3", 0.98)]),
    ("turn", [("Okay, your turn! Which number is a solution of a plus four, is less than or equal to eleven?", "Your turn! Which number is a solution of a + 4 ≤ 11?", None, 1.0),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it eight? Nope! Eight plus four is twelve. That's more than eleven.", "Is it 8? No! 8 + 4 = 12, more than 11.", "wrong", 1.02),
                ("The answer is seven! Seven plus four is eleven. Equal is allowed!", "It's 7! 7 + 4 = 11, and equal is allowed.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone! You finished term two!", "Amazing work, everyone! You finished Term 2!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 6-6 · Inequalities"
TITLE = ("Module 6 · Lesson 6-6", "Inequalities")
TURN = {"q1": "Which number is a solution of", "q2": "a + 4 ≤ 11?", "opts": [("A", "8"), ("B", "7"), ("C", "9")], "wrong": "A", "right": "B", "note": "7 + 4 = 11, and 11 ≤ 11"}

from vwork import *


def draw_graph(c, t, sc):
    k1 = since(t, cue_time(sc, "l1")); k2 = since(t, cue_time(sc, "l2")); k3 = since(t, cue_time(sc, "l3"))
    T(c, "x > 3", CXB, 230, 44, INK, alpha=ease((t - sc["start"]) * 3))
    if k1 > 0: ineq(c, 70, 840, 300, -1, 6, 3, "r", False, k=ease(k2 * 1.2) if k2 > 0 else 0.001, label_size=22, lw=4)
    else: D.number_line(c, 70, 840, 300, -1, 6, label_size=22, color_labels=False, lw=4)
    if k3 > 0:
        T(c, "x ≤ 2", CXB, 430, 44, INK, alpha=ease(k3 * 3))
        ineq(c, 70, 840, 500, -3, 4, 2, "l", True, k=ease((k3 - 1.5) * 1.2) if k3 > 1.5 else 0.001, label_size=22, lw=4)


WORK = {
    "words": {"head": "Inequality Words", "prob": ["<     >     ≤     ≥"], "psize": 52, "gap": 66,
              "lines": [("l1", "at least  =  ≥", "blue", 42), ("l2", "at most  =  ≤", "red", 42)], "ans": ("ans", "a ≥ 18"), "asize": 52},
    "graph": {"head": "Graph an Inequality", "prob": [], "draw": draw_graph},
}
SCENE_FN = make(WORK)

F = lambda lo, hi, v, d, cl: {"fig": [lo, hi, [], [v, d, cl]]}
DATA = {
    "ican": "I can write inequalities, find their solutions and graph them on a number line.",
    "words": [["Inequality", "المتباينة", "A math sentence with <, >, ≤ or ≥."], ["Solution", "الحل", "A value that makes the inequality true."],
              ["Open dot", "نقطة مفرغة", "The number is NOT included (< or >)."], ["Closed dot", "نقطة مظللة", "The number IS included (≤ or ≥)."],
              ["At least / at most", "على الأقل / على الأكثر", "≥ and ≤"]],
    "notes": ["< less than, fewer than. ≤ at most, no more than.", "> greater than, more than. ≥ at least, no less than.",
              "Open dot for < or >. Closed dot for ≤ or ≥.", "Arrow left for less, right for greater.", "To find solutions, substitute. True? It is a solution."],
    "quizzes": [
        [{"q": "You must be at least 16 years old to drive. Let a = age. Which inequality fits?", "o": ["a > 16", "a ≥ 16", "a < 16", "a ≤ 16"], "a": 1, "why": "\"At least 16\" means 16 or more: a ≥ 16.", "p": 379, "ex": [5, "Example 1 · p. 379"], "t": "words"},
         {"q": "A hotel allows dogs that weigh less than 50 pounds. Let w = weight. Which inequality fits?", "o": ["w ≤ 50", "w > 50", "w < 50", "w ≥ 50"], "a": 2, "why": "\"Less than 50\" means 50 is not allowed: w < 50.", "p": 379, "ex": [5, "Example 1 · p. 379"], "t": "words"},
         {"q": "Which graph shows x > 3?", "o": [F(-1, 6, 3, "r", True), F(-1, 6, 3, "r", False), F(-1, 6, 3, "l", False), F(-1, 6, 3, "l", True)], "a": 1, "why": "> means an open dot at 3 (3 is not included) and an arrow to the right.", "p": 380, "ex": [6, "Graph an Inequality · p. 380"], "t": "graph"},
         {"q": "Which graph shows x < −5.75?", "o": [F(-8, 0, -5.75, "r", False), F(-8, 0, -5.75, "l", True), F(-8, 0, -5.75, "l", False)], "a": 2, "why": "< means an open dot at −5.75 and an arrow to the left.", "p": 381, "ex": [7, "Example 2 · p. 381"], "t": "graph"},
         {"q": "Which values are solutions of a + 4 ≤ 11: 6, 7 or 8?", "o": ["6 only", "6 and 7", "7 and 8", "6, 7 and 8"], "a": 1, "why": "6 + 4 = 10 ≤ 11 and 7 + 4 = 11 ≤ 11 are true. 8 + 4 = 12 is not.", "p": 383, "ex": [8, "Example 4 · p. 383"], "t": "turn"}],
        [{"q": "The minimum deposit for a new account is $75. Let a = the deposit. Which inequality fits?", "o": ["a ≤ 75", "a ≥ 75", "a < 75", "a > 75"], "a": 1, "why": "Minimum $75 means $75 or more: a ≥ 75.", "p": 389, "ex": [5, "Example 1 · p. 379"], "t": "words"},
         {"q": "To win a medal, a runner's time must be less than 22 minutes. Let m = time. Which inequality fits?", "o": ["m < 22", "m ≤ 22", "m > 22", "m ≥ 22"], "a": 0, "why": "Less than 22: m < 22.", "p": 389, "ex": [5, "Example 1 · p. 379"], "t": "words"},
         {"q": "Which graph shows b < −1.5?", "o": [F(-4, 2, -1.5, "l", True), F(-4, 2, -1.5, "r", False), F(-4, 2, -1.5, "l", False)], "a": 2, "why": "< means an open dot at −1.5 and an arrow to the left.", "p": 389, "ex": [7, "Example 2 · p. 381"], "t": "graph"},
         {"q": "Which graph shows d ≥ 4.75?", "o": [F(1, 7, 4.75, "r", False), F(1, 7, 4.75, "l", True), F(1, 7, 4.75, "r", True)], "a": 2, "why": "≥ means a closed dot at 4.75 (it is included) and an arrow to the right.", "p": 389, "ex": [6, "Graph an Inequality · p. 380"], "t": "graph"},
         {"q": "Test Practice: Stanley has $18. Card packs cost $1.50 each. 18 ≥ 1.5p. What is the greatest number of packs he can buy?", "o": ["10", "12", "13", "15"], "a": 1, "why": "1.5 × 12 = 18 and 18 ≥ 18 is true. 1.5 × 13 = 19.5 is too much.", "p": 389, "ex": [9, "Example 6 · p. 385"], "t": "turn"}],
        [{"q": "Which values are solutions of t + 7 ≤ 12: 4, 5 or 6?", "o": ["4 and 5", "5 and 6", "4 only", "4, 5 and 6"], "a": 0, "why": "4 + 7 = 11 and 5 + 7 = 12 are ≤ 12. 6 + 7 = 13 is not.", "p": 389, "ex": [8, "Example 4 · p. 383"], "t": "turn"},
         {"q": "Which value is a solution of h − 4 > 9: 12, 13 or 14?", "o": ["12", "13", "14", "13 and 14"], "a": 2, "why": "14 − 4 = 10 > 9. 13 − 4 = 9 is not greater than 9.", "p": 389, "ex": [8, "Example 4 · p. 383"], "t": "turn"},
         {"q": "Jessica has $32. Movie tickets cost $5.25 each. 32 ≥ 5.25t. What is the greatest number of tickets she can buy?", "o": ["5", "6", "7", "8"], "a": 1, "why": "5.25 × 6 = 31.50 ≤ 32. 5.25 × 7 = 36.75 is too much.", "p": 389, "ex": [9, "Example 6 · p. 385"], "t": "turn"},
         {"q": "Mr. Otey has $55. Frames cost $12.75 each. 12.75f < 55. What is the greatest number of frames he can buy?", "o": ["4", "3", "5", "43"], "a": 0, "why": "12.75 × 4 = 51 < 55. 12.75 × 5 = 63.75 is too much.", "p": 386, "ex": [9, "Example 6 · p. 385"], "t": "turn"},
         {"q": "Find the error. For \"a minimum donation of $25\", a student wrote d ≤ 25. What is correct?", "o": ["d ≤ 25 is correct", "d ≥ 25, because minimum means at least", "d < 25", "d > 25"], "a": 1, "why": "Minimum $25 means $25 or more: d ≥ 25.", "p": 390, "ex": [4, "Inequality Symbols · p. 377"], "t": "words"}],
    ],
}
