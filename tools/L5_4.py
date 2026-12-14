"""Lesson 5-4 Evaluate Algebraic Expressions. Book pp. 287–294."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "5-4", "title": "Evaluate Algebraic Expressions", "module": 5, "pages": "287–294",
    "ican": ("evaluate an algebraic expression when I know the value of the variable.",
             ["Replace each variable with its value.", "Use the order of operations.", "Use expressions to solve real problems."], 287),
    "words": [("Evaluate", "يحسب القيمة", "Find the value."),
              ("Variable", "المتغير", "A letter that stands for a number."),
              ("Replace", "يستبدل", "Put the number where the letter is."),
              ("Algebraic expression", "عبارة جبرية", "Variables, numbers and operations, like 4x + 2.")], "wpage": 287,
    "slides": [
        {"type": "example", "title": "Replace, Then Evaluate", "page": 287, "prompt": "Evaluate 4x + 2 when x = 5.",
         "note": "Learn: Evaluate Algebraic Expressions, p. 287.",
         "work": ["4x + 2", "= 4(5) + 2", "= 20 + 2", ("= 22", G)], "wsize": 32,
         "steps": ["Replace x with 5. Use ( ).", "Multiply: 4 × 5 = 20.", "Add: 20 + 2 = 22."], "answer": "22"},
        {"type": "example", "title": "Example 1 · One Step", "page": 288, "prompt": "Evaluate 6b when b = 1/2.",
         "note": "Example 1, p. 288: 3.",
         "work": ["6b", "= 6 · 1/2", ("= 3", G)], "wsize": 34,
         "steps": ["Replace b with 1/2.", "6b means 6 × b.", "6 × 1/2 = 3. It is NOT 6 1/2!"], "answer": "3"},
        {"type": "example", "title": "Example 2 · Fractions", "page": 288, "prompt": "Evaluate x + y when x = 3/4 and y = 2/3.",
         "note": "Example 2, p. 288: 1 5/12.",
         "work": ["x + y", "= 3/4 + 2/3", "= 9/12 + 8/12", "= 17/12", ("= 1 5/12", G)], "wsize": 30,
         "steps": ["Replace x and y.", "Use a common denominator: 12.", "Add. Write as a mixed number."], "answer": "1 5/12"},
        {"type": "example", "title": "Example 3 · More Steps", "page": 289, "prompt": "Evaluate (5x − 4y) ÷ z² when x = 4, y = 1/2 and z = 3.",
         "note": "Example 3, p. 289: 2.",
         "work": ["(5x − 4y) ÷ z²", "= (5 · 4 − 4 · 1/2) ÷ 3²", "= (20 − 2) ÷ 9", "= 18 ÷ 9", ("= 2", G)], "wsize": 26,
         "steps": ["Replace every variable.", "Inside ( ): multiply, then subtract.", "Power: 3² = 9. Then divide."], "answer": "2"},
        {"type": "example", "title": "Example 4 · Trapezoid Area", "page": 290, "prompt": "Area = 1/2 a(b + c). Find the area when a = 9.8, b = 12 and c = 7.",
         "note": "Example 4, p. 290: 93.1 square inches.",
         "work": ["1/2 a(b + c)", "= 1/2 · 9.8(12 + 7)", "= 1/2 · 9.8(19)", "= 4.9(19)", ("= 93.1", G)], "wsize": 26,
         "steps": ["Replace a, b and c.", "Parentheses: 12 + 7 = 19.", "Multiply: 1/2 · 9.8 = 4.9, then × 19."], "answer": "93.1 in²"},
        {"type": "example", "title": "Apply · Picture Frames", "page": 291, "prompt": "Perimeter = 2 × length + 2 × width. Small frame: 3 by 5 in. Large: 8 by 10 in. Wood for 2 small and 3 large?",
         "note": "Apply, p. 291: 140 inches.",
         "work": ["small: 2(3) + 2(5) = 16", "large: 2(8) + 2(10) = 36", "", "2 × 16 + 3 × 36", "= 32 + 108", ("= 140", G)], "wsize": 24,
         "steps": ["Find the perimeter of each frame.", "Multiply by how many frames.", "Add."], "answer": "140 inches"},
    ],
    "keynotes": [("Evaluate:", " find the value.", D_), ("Step 1:", " replace each variable with its number. Use ( ).", B),
                 ("Step 2:", " use the order of operations.", R), ("3n means 3 × n.", " If n = 4, 3n = 12, not 34!", G),
                 ("Formulas", " like 1/2 a(b + c) work the same way.", T_)], "kpage": 287,
    "check": {"page": 288, "note": "Checks, pp. 288–290.",
              "qs": ["Evaluate x/6 when x = 33.", "Area = 1/2 a(b + c). Find the area when a = 3.7, b = 6.4 and c = 3.6."],
              "ans": [("33 ÷ 6 = 5.5", "5 1/2"), ("1/2 · 3.7(6.4 + 3.6) = 1/2 · 3.7(10) = 1.85 × 10", "18.5")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson five four. Evaluate algebraic expressions. Let's go!", "Today: Lesson 5-4. Evaluate Algebraic Expressions. Let's go!", None, 1.04)]),
    ("learn", [("Evaluate four x, plus two, when x is five.", "Evaluate 4x + 2 when x = 5.", None, 1.0),
               ("Replace x with five. Four times five, plus two.", "Replace x with 5: 4(5) + 2.", "l1", 1.0),
               ("Multiply first. Twenty, plus two.", "Multiply first: 20 + 2.", "l2", 1.0),
               ("That's twenty two!", "That's 22!", "ans", 1.0)]),
    ("ex1", [("Example one. Evaluate six b, when b is one half.", "Example 1. Evaluate 6b when b = 1/2.", None, 1.0),
             ("Six b means six times b. Six, times one half.", "6b means 6 × b: 6 × 1/2.", "l1", 1.0),
             ("Half of six is three!", "Half of 6 is 3!", "ans", 1.0)]),
    ("ex3", [("Example three. Five x, minus four y, divided by z squared.", "Example 3. Evaluate (5x − 4y) ÷ z².", None, 1.0),
             ("X is four, y is one half, and z is three.", "x = 4, y = 1/2, z = 3", "l1", 1.0),
             ("Inside the parentheses. Twenty, minus two, is eighteen.", "Inside ( ): 20 − 2 = 18.", "l2", 1.0),
             ("Three squared is nine. Eighteen divided by nine is two!", "3² = 9. 18 ÷ 9 = 2!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Evaluate three n, plus two, when n is four.", "Your turn! Evaluate 3n + 2 when n = 4.", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it thirty six? Nope! Three n is not thirty four. It means three times four.", "Is it 36? No! 3n is not 34. It means 3 × 4.", "wrong", 1.0),
                ("The answer is fourteen! Twelve plus two.", "It's 14! 12 + 2 = 14.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 5-4 · Evaluate Algebraic Expressions"
TITLE = ("Module 5 · Lesson 5-4", "Evaluate Algebraic Expressions")
TURN = {"q1": "Evaluate 3n + 2 when", "q2": "n = 4", "opts": [("A", "36"), ("B", "14"), ("C", "9")], "wrong": "A", "right": "B", "note": "3 × 4 + 2 = 14"}

from vwork import *
WORK = {
    "learn": {"head": "Replace, Then Evaluate", "prob": ["4x + 2", "when x = 5"], "psize": 40, "gap": 64,
              "lines": [("l1", "= 4(5) + 2", "ink", 40), ("l2", "= 20 + 2", "ink", 40)], "ans": ("ans", "= 22"), "asize": 50},
    "ex1": {"head": "Example 1 · One Step", "prob": ["6b  when  b = 1/2"], "psize": 42, "gap": 64,
            "lines": [("l1", "= 6 × 1/2", "ink", 42)], "ans": ("ans", "= 3"), "asize": 56},
    "ex3": {"head": "Example 3 · More Steps", "prob": ["(5x − 4y) ÷ z²"], "psize": 44, "gap": 60,
            "lines": [("l1", "x = 4,  y = 1/2,  z = 3", "blue", 32), ("l1", "= (5 · 4 − 4 · 1/2) ÷ 3²", "ink", 34), ("l2", "= (20 − 2) ÷ 9", "ink", 34)],
            "ans": ("ans", "= 18 ÷ 9 = 2"), "asize": 44},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can evaluate an algebraic expression when I know the value of the variable.",
    "words": [["Evaluate", "يحسب القيمة", "Find the value."], ["Variable", "المتغير", "A letter that stands for a number."],
              ["Replace", "يستبدل", "Put the number where the letter is."], ["Algebraic expression", "عبارة جبرية", "Variables, numbers and operations, like 4x + 2."]],
    "notes": ["Step 1: replace each variable with its number. Use ( ).", "Step 2: use the order of operations.",
              "3n means 3 × n. If n = 4, 3n = 12, not 34!", "Formulas like 2ℓ + 2w and 1/2 a(b + c) work the same way."],
    "quizzes": [
        [{"q": "Evaluate 4x + 2 when x = 5.", "o": ["47", "22", "11", "30"], "a": 1, "why": "4(5) + 2 = 20 + 2 = 22.", "p": 287, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": "learn"},
         {"q": "Evaluate 6b when b = 1/2.", "o": ["6 1/2", "12", "3", "61/2"], "a": 2, "why": "6b means 6 × b. 6 × 1/2 = 3.", "p": 288, "ex": [5, "Example 1 · p. 288"], "t": "ex1"},
         {"q": "Evaluate x/6 when x = 33.", "o": ["5 1/2", "27", "198", "39"], "a": 0, "why": "x/6 means x ÷ 6. 33 ÷ 6 = 5 1/2.", "p": 288, "ex": [5, "Example 1 · p. 288"], "t": "ex1"},
         {"q": "Evaluate x + y when x = 3/4 and y = 2/3.", "o": ["5/7", "1 5/12", "5/12", "1/2"], "a": 1, "why": "3/4 + 2/3 = 9/12 + 8/12 = 17/12 = 1 5/12.", "p": 288, "ex": [6, "Example 2 · p. 288"], "t": "ex1"},
         {"q": "Evaluate (5x − 4y) ÷ z² when x = 4, y = 1/2 and z = 3.", "o": ["6", "18", "2", "1/2"], "a": 2, "why": "(20 − 2) ÷ 3² = 18 ÷ 9 = 2.", "p": 289, "ex": [7, "Example 3 · p. 289"], "t": "ex3"}],
        [{"q": "Evaluate a + b when a = 2/3 and b = 4/5.", "o": ["6/8", "1 7/15", "6/15", "2/15"], "a": 1, "why": "2/3 + 4/5 = 10/15 + 12/15 = 22/15 = 1 7/15.", "p": 293, "ex": [6, "Example 2 · p. 288"], "t": "ex1"},
         {"q": "Evaluate b − a when a = 2/3 and b = 4/5.", "o": ["2/15", "1/5", "2/2", "1 7/15"], "a": 0, "why": "4/5 − 2/3 = 12/15 − 10/15 = 2/15.", "p": 293, "ex": [6, "Example 2 · p. 288"], "t": "ex1"},
         {"q": "Evaluate (3a + 18c) ÷ b² when a = 4, b = 3 and c = 1/3.", "o": ["6", "2", "18", "4"], "a": 1, "why": "3(4) + 18(1/3) = 12 + 6 = 18. b² = 9. 18 ÷ 9 = 2.", "p": 293, "ex": [7, "Example 3 · p. 289"], "t": "ex3"},
         {"q": "The area of a trapezoid is 1/2 a(b + c). Find the area when a = 4.4, b = 8 and c = 3.", "o": ["48.4", "20.6", "24.2", "15.4"], "a": 2, "why": "1/2 · 4.4(8 + 3) = 2.2 × 11 = 24.2.", "p": 293, "ex": [8, "Example 4 · p. 290"], "t": "ex3"},
         {"q": "Test Practice: What is the value of (24y + 2x) ÷ (1/4 z) when x = 7, y = 1/2 and z = 8?", "o": ["13", "26", "6.5", "52"], "a": 0, "why": "24(1/2) + 2(7) = 12 + 14 = 26. 1/4 of 8 = 2. 26 ÷ 2 = 13.", "p": 293, "ex": [7, "Example 3 · p. 289"], "t": "ex3"}],
        [{"q": "Fencing: 2 rabbit pens are 3.5 ft by 4.5 ft. A garden is 12 ft by 10 ft. Perimeter = 2ℓ + 2w. How much fencing for 2 pens and the garden?", "o": ["60 ft", "76 ft", "44 ft", "92 ft"], "a": 1, "why": "Pen: 2(3.5) + 2(4.5) = 16 ft, two pens = 32 ft. Garden: 2(12) + 2(10) = 44 ft. 32 + 44 = 76 ft.", "p": 294, "ex": [9, "Apply · p. 291"], "t": "learn"},
         {"q": "Company A: 50 + 12x. Company B: 10 + 15x. For x = 40 shirts, what is the difference in cost?", "o": ["$80", "$530", "$610", "$40"], "a": 0, "why": "A: 50 + 480 = $530. B: 10 + 600 = $610. 610 − 530 = $80.", "p": 294, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": "learn"},
         {"q": "Find the error. For b = 2 and c = 3, a student wrote 4b + c = 4(3) + 2 = 14. What is the correct value?", "o": ["14", "11", "9", "24"], "a": 1, "why": "The student switched b and c. 4(2) + 3 = 8 + 3 = 11.", "p": 294, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": "turn"},
         {"q": "Frames: small 3 in. by 5 in., large 8 in. by 10 in. Perimeter = 2ℓ + 2w. How much wood for 2 small and 3 large frames?", "o": ["52 in.", "124 in.", "140 in.", "70 in."], "a": 2, "why": "Small: 16 in. Large: 36 in. 2(16) + 3(36) = 32 + 108 = 140 in.", "p": 291, "ex": [9, "Apply · p. 291"], "t": "learn"},
         {"q": "Which expression does NOT equal 13 when x = 3?", "o": ["5x − 2", "2x + 7", "x² + 4", "4x + 3"], "a": 3, "why": "4(3) + 3 = 15. The others: 15 − 2 = 13, 6 + 7 = 13, 9 + 4 = 13.", "p": 294, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": "learn"}],
    ],
}
