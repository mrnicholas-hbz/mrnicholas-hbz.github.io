"""Lesson 5-6 Use the Distributive Property. Book pp. 305–314."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "5-6", "title": "Use the Distributive Property", "module": 5, "pages": "305–314",
    "ican": ("use the Distributive Property to expand and to factor expressions.",
             ["Expand: multiply each term inside ( ).", "Use it for mental math.", "Factor with the GCF."], 305),
    "words": [("Distributive Property", "خاصية التوزيع", "a(b + c) = ab + ac"),
              ("Expand", "يفك", "Remove the ( ) by multiplying each term."),
              ("Factor", "يحلل", "Write as a product: 8 + 56 = 8(1 + 7)."),
              ("GCF", "القاسم المشترك الأكبر", "The greatest common factor.")], "wpage": 305,
    "slides": [
        {"type": "learn", "title": "The Distributive Property", "page": 305, "sub": "Multiply the number outside by EACH term inside the parentheses.",
         "note": "Learn: The Distributive Property, pp. 305–306.",
         "cards": [("Rule", [("a(b + c) = ab + ac", G)], G), ("Numbers", ["2(3 + 5)", "= 2 · 3 + 2 · 5", "= 6 + 10", ("= 16", G)], B),
                   ("Variables", ["3(x + 4)", "= 3 · x + 3 · 4", ("= 3x + 12", G)], R)], "bsize": 26},
        {"type": "example", "title": "Example 1 · Expand", "page": 307, "prompt": "Use the Distributive Property to expand 2(x + 3).",
         "note": "Example 1, p. 307: 2x + 6.", "work": ["2(x + 3)", "= 2(x) + 2(3)", ("= 2x + 6", G)], "wsize": 34,
         "steps": ["Multiply 2 by x.", "Multiply 2 by 3.", "Do not forget the second term!"], "answer": "2x + 6"},
        {"type": "example", "title": "Example 2 · Mental Math", "page": 307, "prompt": "Use the Distributive Property to find 8 · 3 1/2.",
         "note": "Example 2, p. 307: 28.", "work": ["8 · 3 1/2", "= 8(3 + 1/2)", "= 8(3) + 8(1/2)", "= 24 + 4", ("= 28", G)], "wsize": 30,
         "steps": ["Write 3 1/2 as 3 + 1/2.", "Multiply 8 by each part.", "Add: 24 + 4."], "answer": "28"},
        {"type": "example", "title": "Example 3 · Factor Numbers", "page": 309, "prompt": "Use the GCF to factor 45 + 72.",
         "note": "Example 3, p. 309: 9(5 + 8).", "work": ["45 + 72", "GCF of 45 and 72 = 9", "= 9(5) + 9(8)", ("= 9(5 + 8)", G)], "wsize": 30,
         "steps": ["Find the GCF: 9.", "Write each term as 9 × something.", "Put the GCF outside the ( )."], "answer": "9(5 + 8)"},
        {"type": "example", "title": "Example 4 · Factor with x", "page": 310, "prompt": "Use the GCF to factor 6x + 15.",
         "note": "Example 4, p. 310: 3(2x + 5).", "work": ["6x + 15", "GCF of 6x and 15 = 3", "= 3(2x) + 3(5)", ("= 3(2x + 5)", G)], "wsize": 30,
         "steps": ["Find the GCF: 3.", "6x = 3(2x) and 15 = 3(5).", "Check: expand 3(2x + 5) = 6x + 15."], "answer": "3(2x + 5)"},
        {"type": "example", "title": "Apply · Juice Bottles", "page": 311, "prompt": "Wen buys 5 bottles of juice at $2.15 each. How much change does he get from $20?",
         "note": "Apply, p. 311: $9.25.", "work": ["5 × 2.15", "= 5(2 + 0.15)", "= 10 + 0.75", "= 10.75", ("20 − 10.75 = 9.25", G)], "wsize": 28,
         "steps": ["Split $2.15 into 2 + 0.15.", "Multiply 5 by each part.", "Subtract from $20."], "answer": "$9.25 change"},
    ],
    "keynotes": [("Distributive Property:", " a(b + c) = ab + ac.", G), ("Expand:", " multiply EACH term inside the ( ).", B),
                 ("Mental math:", " 8 · 3 1/2 = 8(3) + 8(1/2) = 28.", T_), ("Factor:", " find the GCF, put it outside: 45 + 72 = 9(5 + 8).", R),
                 ("Check:", " expand your answer. You should get back where you started.", D_)], "kpage": 305,
    "check": {"page": 307, "note": "Checks, pp. 307–310.",
              "qs": ["Expand 8(x + 3).", "Use the GCF to factor 80 + 56."],
              "ans": [("8(x) + 8(3)", "8x + 24"), ("GCF of 80 and 56 is 8. 80 = 8(10), 56 = 8(7)", "8(10 + 7)")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson five six. The distributive property. Let's go!", "Today: Lesson 5-6. The Distributive Property. Let's go!", None, 1.04)]),
    ("dist", [("Look at three, times x plus four.", "Look at 3(x + 4).", None, 1.0),
              ("The three multiplies each term inside. Three times x, and three times four.", "3 multiplies EACH term: 3 · x and 3 · 4.", "l1", 1.0),
              ("So, we get three x, plus twelve!", "So, 3x + 12!", "ans", 1.0)]),
    ("mental", [("Example two. Find eight times three and one half, in your head.", "Example 2. Find 8 · 3 1/2 in your head.", None, 1.0),
                ("Split three and one half into three, plus one half.", "Split: 3 + 1/2.", "l1", 1.0),
                ("Eight times three is twenty four. Eight times one half is four.", "8 × 3 = 24. 8 × 1/2 = 4.", "l2", 1.0),
                ("Twenty four plus four is twenty eight!", "24 + 4 = 28!", "ans", 1.0)]),
    ("factor", [("Now let's go backwards. Factor forty five, plus seventy two.", "Now go backwards. Factor 45 + 72.", None, 1.0),
                ("The greatest common factor is nine.", "The GCF is 9.", "l1", 1.0),
                ("Forty five is nine times five. Seventy two is nine times eight.", "45 = 9 × 5. 72 = 9 × 8.", "l2", 1.0),
                ("So, it's nine, times five plus eight!", "So, 9(5 + 8)!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Expand four, times five plus x.", "Your turn! Expand 4(5 + x).", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it twenty plus x? Nope! The four must multiply x too.", "Is it 20 + x? No! The 4 must multiply x too.", "wrong", 1.02),
                ("The answer is twenty, plus four x!", "It's 20 + 4x!", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 5-6 · Use the Distributive Property"
TITLE = ("Module 5 · Lesson 5-6", "The Distributive Property")
TURN = {"q1": "Expand", "q2": "4(5 + x)", "opts": [("A", "20 + x"), ("B", "20 + 4x"), ("C", "9x")], "wrong": "A", "right": "B", "note": "4 · 5 + 4 · x = 20 + 4x"}

from vwork import *
WORK = {
    "dist": {"head": "Multiply Each Term", "prob": "3(x + 4)", "psize": 52, "gap": 66,
             "lines": [("l1", "= 3 · x  +  3 · 4", "blue", 44)], "ans": ("ans", "= 3x + 12"), "asize": 54},
    "mental": {"head": "Example 2 · Mental Math", "prob": "8 · 3 1/2", "psize": 48, "gap": 62,
               "lines": [("l1", "= 8(3 + 1/2)", "ink", 40), ("l2", "= 24 + 4", "ink", 40)], "ans": ("ans", "= 28"), "asize": 54},
    "factor": {"head": "Example 3 · Factor", "prob": "45 + 72", "psize": 52, "gap": 62,
               "lines": [("l1", "GCF = 9", "blue", 40), ("l2", "= 9(5) + 9(8)", "ink", 40)], "ans": ("ans", "= 9(5 + 8)"), "asize": 52},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can use the Distributive Property to expand and to factor expressions.",
    "words": [["Distributive Property", "خاصية التوزيع", "a(b + c) = ab + ac"], ["Expand", "يفك", "Remove the ( ) by multiplying each term."],
              ["Factor", "يحلل", "Write as a product: 8 + 56 = 8(1 + 7)."], ["GCF", "القاسم المشترك الأكبر", "The greatest common factor."]],
    "notes": ["Distributive Property: a(b + c) = ab + ac. Multiply EACH term inside the ( ).", "Mental math: 8 · 3 1/2 = 8(3) + 8(1/2) = 24 + 4 = 28.",
              "Factor: find the GCF and put it outside: 45 + 72 = 9(5 + 8).", "Check by expanding your answer."],
    "quizzes": [
        [{"q": "Expand 2(x + 3).", "o": ["2x + 3", "2x + 6", "x + 6", "5x"], "a": 1, "why": "2 · x + 2 · 3 = 2x + 6.", "p": 307, "ex": [5, "Example 1 · p. 307"], "t": "dist"},
         {"q": "Expand 8(x + 3).", "o": ["8x + 24", "8x + 3", "11x", "x + 24"], "a": 0, "why": "8 · x + 8 · 3 = 8x + 24.", "p": 307, "ex": [5, "Example 1 · p. 307"], "t": "dist"},
         {"q": "Use the Distributive Property to find 8 · 3 1/2.", "o": ["24 1/2", "28", "11 1/2", "32"], "a": 1, "why": "8(3 + 1/2) = 24 + 4 = 28.", "p": 307, "ex": [6, "Example 2 · p. 307"], "t": "mental"},
         {"q": "Use the GCF to factor 45 + 72.", "o": ["3(15 + 24)", "9(5 + 8)", "5(9 + 14)", "9(45 + 72)"], "a": 1, "why": "The GCF is 9. 45 = 9 × 5 and 72 = 9 × 8. So 9(5 + 8).", "p": 309, "ex": [7, "Example 3 · p. 309"], "t": "factor"},
         {"q": "Use the GCF to factor 6x + 15.", "o": ["6(x + 15)", "3(2x + 15)", "3(2x + 5)", "15(6x + 1)"], "a": 2, "why": "The GCF is 3. 6x = 3(2x) and 15 = 3(5). So 3(2x + 5).", "p": 310, "ex": [8, "Example 4 · p. 310"], "t": "factor"}],
        [{"q": "Expand 5(6 + x).", "o": ["30 + x", "30 + 5x", "11 + 5x", "6 + 5x"], "a": 1, "why": "5 · 6 + 5 · x = 30 + 5x.", "p": 313, "ex": [5, "Example 1 · p. 307"], "t": "dist"},
         {"q": "Use the Distributive Property to find 12 · 3 3/4.", "o": ["45", "36 3/4", "39", "48"], "a": 0, "why": "12(3 + 3/4) = 36 + 9 = 45.", "p": 313, "ex": [6, "Example 2 · p. 307"], "t": "mental"},
         {"q": "Use the GCF to factor 35 + 63.", "o": ["5(7 + 63)", "7(5 + 9)", "9(4 + 7)", "7(35 + 63)"], "a": 1, "why": "The GCF is 7. 35 = 7 × 5 and 63 = 7 × 9. So 7(5 + 9).", "p": 313, "ex": [7, "Example 3 · p. 309"], "t": "factor"},
         {"q": "Use the GCF to factor 8x + 16.", "o": ["2(4x + 8)", "8(x + 16)", "8(x + 2)", "16(x + 1)"], "a": 2, "why": "The GCF is 8. 8x = 8(x) and 16 = 8(2). So 8(x + 2).", "p": 313, "ex": [8, "Example 4 · p. 310"], "t": "factor"},
         {"q": "Test Practice: Which expression has the same value as 9 + 24?", "o": ["3(3 + 24)", "3(3 + 8)", "3(9 + 8)", "9(1 + 24)"], "a": 1, "why": "The GCF of 9 and 24 is 3. 9 = 3(3) and 24 = 3(8). 3(3 + 8) = 33.", "p": 313, "ex": [7, "Example 3 · p. 309"], "t": "factor"}],
        [{"q": "Wen buys 5 bottles of juice at $2.15 each. How much change does he get from $20?", "o": ["$10.75", "$9.25", "$9.75", "$8.25"], "a": 1, "why": "5(2 + 0.15) = 10 + 0.75 = $10.75. $20 − $10.75 = $9.25.", "p": 311, "ex": [9, "Apply · p. 311"], "t": "mental"},
         {"q": "Mrs. Cooper buys 6 nachos at $4.10 each. How much change does she get from $30?", "o": ["$5.90", "$24.60", "$6.00", "$5.40"], "a": 3, "why": "6(4 + 0.10) = 24 + 0.60 = $24.60. $30 − $24.60 = $5.40.", "p": 314, "ex": [9, "Apply · p. 311"], "t": "mental"},
         {"q": "Martin exercised 65 minutes a day for 4 days. His goal is 300 minutes in 5 days. How many minutes on day 5?", "o": ["40", "35", "60", "65"], "a": 0, "why": "4(60 + 5) = 240 + 20 = 260. 300 − 260 = 40 minutes.", "p": 312, "ex": [9, "Apply · p. 311"], "t": "mental"},
         {"q": "A student wrote 4(5 + x) = 20 + x. Is the student correct?", "o": ["Yes", "No, it should be 20 + 4x", "No, it should be 9 + x", "No, it should be 20x"], "a": 1, "why": "The 4 multiplies each term: 4 · 5 + 4 · x = 20 + 4x.", "p": 314, "ex": [4, "The Distributive Property · p. 305"], "t": "turn"},
         {"q": "Is 2(6x) the same as (2 · 6)(2 · x)?", "o": ["Yes, both are 24x", "No. 2(6x) = 12x, but (2 · 6)(2 · x) = 24x", "Yes, both are 12x", "No. 2(6x) = 8x"], "a": 1, "why": "6x is one term, not a sum. 2(6x) = 12x. The Distributive Property is for sums like 2(6 + x).", "p": 314, "ex": [4, "The Distributive Property · p. 305"], "t": "dist"}],
    ],
}
