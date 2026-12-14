"""Lesson 5-7 Equivalent Algebraic Expressions. Book pp. 315–328."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "5-7", "title": "Equivalent Algebraic Expressions", "module": 5, "pages": "315–328",
    "ican": ("write expressions in simplest form and check if two expressions are equivalent.",
             ["Use the properties of operations.", "Combine like terms.", "Test with substitution."], 315),
    "words": [("Equivalent expressions", "عبارات متكافئة", "Expressions that always have the same value."),
              ("Like terms", "الحدود المتشابهة", "Terms with the same variable: 3x and 5x."),
              ("Simplest form", "أبسط صورة", "No like terms and no parentheses."),
              ("Commutative Property", "خاصية الإبدال", "Order does not matter: a + b = b + a."),
              ("Associative Property", "خاصية التجميع", "Grouping does not matter: (a + b) + c = a + (b + c).")], "wpage": 315,
    "slides": [
        {"type": "learn", "title": "Properties of Operations", "page": 315, "sub": "These rules change how an expression looks, not its value.",
         "note": "Learn: Use Properties to Identify Equivalent Expressions, pp. 315–316.",
         "cards": [("Commutative", ["7 + 9 = 9 + 7", "8 · 4 = 4 · 8", ("order", B)], B), ("Associative", ["3 + (4 + 7)", "= (3 + 4) + 7", ("grouping", B)], B),
                   ("Distributive", ["2(7 + 9)", "= 2(7) + 2(9)"], G), ("Identity", ["13 + 0 = 13", "7 · 1 = 7"], T_)], "bsize": 22, "hsize": 22},
        {"type": "example", "title": "Example 1 · Equivalent?", "page": 317, "prompt": "Are 3(x + 7) + 2 and 5 + 3(x + 6) equivalent?",
         "note": "Example 1, p. 317: yes, both are 3x + 23.",
         "work": ["3(x + 7) + 2", "= 3x + 21 + 2", ("= 3x + 23", G), "", "5 + 3(x + 6)", "= 5 + 3x + 18", ("= 3x + 23", G)], "wsize": 24,
         "steps": ["Simplify the first expression.", "Simplify the second expression.", "Same terms? Then they are equivalent."], "answer": "Yes, equivalent"},
        {"type": "example", "title": "Not Equivalent", "page": 316, "prompt": "Are 4(2x + 3) + 5 and (4x + 3) + 5 equivalent?",
         "note": "Learn, p. 316: not equivalent.",
         "work": ["4(2x + 3) + 5", "= 8x + 12 + 5", ("= 8x + 17", R), "", "(4x + 3) + 5", ("= 4x + 8", R)], "wsize": 26,
         "steps": ["Simplify both.", "8x + 17 and 4x + 8 have different terms.", "So they are NOT equivalent."], "answer": "Not equivalent"},
        {"type": "example", "title": "Example 2 · Substitution", "page": 319, "prompt": "Use substitution. Are 2x + x + x and 4x equivalent?",
         "note": "Example 2, p. 319: equivalent.",
         "work": ["x = 0:   0 and 0", "x = 1:   4 and 4", "x = 2:   8 and 8", "", ("always the same", G)], "wsize": 28,
         "steps": ["Pick values: x = 0, 1, 2.", "Evaluate both expressions.", "Same every time: equivalent."], "answer": "Yes, equivalent"},
        {"type": "learn", "title": "Combine Like Terms", "page": 321, "sub": "Simplest form: no like terms and no parentheses.",
         "note": "Learn: Combine Like Terms, pp. 321–322.",
         "cards": [("Like terms", ["3x + 5x", ("= 8x", G), "", "x + 5x + x", ("= 7x", G)], B),
                   ("Like terms and a number", ["2x + 4 + 3x", "= 2x + 3x + 4", ("= 5x + 4", G)], T_),
                   ("Careful!", ["5x + 4 is NOT 9x.", "", "x and numbers are", "not like terms."], R)], "bsize": 24},
        {"type": "example", "title": "Example 4 · Simplify", "page": 323, "prompt": "Simplify 3x + 4 + 5x − 1.",
         "note": "Practice 5, p. 327: 8x + 3.",
         "work": ["3x + 4 + 5x − 1", "= 3x + 5x + 4 − 1", ("= 8x + 3", G)], "wsize": 32,
         "steps": ["Reorder: x terms together (Commutative).", "Combine: 3x + 5x = 8x.", "Combine: 4 − 1 = 3."], "answer": "8x + 3"},
    ],
    "keynotes": [("Equivalent:", " same value for every value of the variable.", G), ("Check 1:", " simplify both. Same terms? Equivalent.", B),
                 ("Check 2:", " substitute 2 or 3 values. Different once? Not equivalent.", R), ("Combine like terms:", " 2x + 4 + 3x = 5x + 4.", T_),
                 ("x terms and numbers", " are not like terms: 5x + 4 is not 9x.", D_)], "kpage": 315,
    "check": {"page": 320, "note": "Checks and Practice, pp. 319–327.",
              "qs": ["Simplify 10 + 7x − 5 + 4x.", "Are 5(x + 4) and 5x + 4 equivalent? Test x = 0."],
              "ans": [("7x + 4x = 11x and 10 − 5 = 5", "11x + 5"), ("5(0 + 4) = 20, but 5(0) + 4 = 4", "Not equivalent")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson five seven. Equivalent expressions. Let's go!", "Today: Lesson 5-7. Equivalent Algebraic Expressions. Let's go!", None, 1.04)]),
    ("like", [("Simplify two x, plus four, plus three x.", "Simplify 2x + 4 + 3x.", None, 1.0),
              ("Put the like terms together. Two x, plus three x.", "Put like terms together: 2x + 3x.", "l1", 1.0),
              ("That's five x. And the four stays. Five x, plus four!", "That's 5x. The 4 stays: 5x + 4!", "ans", 1.0)]),
    ("equiv", [("Example one. Are these two expressions equivalent?", "Example 1. Are these equivalent?", None, 1.0),
               ("Simplify the first one. Three x, plus twenty one, plus two. Three x, plus twenty three.", "First: 3x + 21 + 2 = 3x + 23.", "l1", 0.98),
               ("Simplify the second one. Five, plus three x, plus eighteen. Also three x, plus twenty three!", "Second: 5 + 3x + 18 = 3x + 23.", "l2", 0.98),
               ("Same terms. So, they are equivalent!", "Same terms. Equivalent!", "ans", 1.0)]),
    ("sub", [("You can also test with a number. Is five, times x plus four, the same as five x, plus four?", "Test with a number. Is 5(x + 4) the same as 5x + 4?", None, 0.98),
             ("Try x equals zero. The first one is twenty. The second one is four.", "Try x = 0: 20 and 4.", "l1", 1.0),
             ("They are different. So, not equivalent!", "Different, so NOT equivalent!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Simplify four x, plus three, plus two x.", "Your turn! Simplify 4x + 3 + 2x.", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it nine x? Nope! You can't add x terms and numbers.", "Is it 9x? No! x terms and numbers are not like terms.", "wrong", 1.02),
                ("The answer is six x, plus three!", "It's 6x + 3!", "right", 1.02)]),
    ("outro", [("Amazing work, everyone! That's the end of module five!", "Amazing work, everyone! That's the end of Module 5!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 5-7 · Equivalent Algebraic Expressions"
TITLE = ("Module 5 · Lesson 5-7", "Equivalent Expressions")
TURN = {"q1": "Simplify", "q2": "4x + 3 + 2x", "opts": [("A", "9x"), ("B", "6x + 3"), ("C", "4x + 5")], "wrong": "A", "right": "B", "note": "4x + 2x = 6x, then + 3"}

from vwork import *
WORK = {
    "like": {"head": "Combine Like Terms", "prob": "2x + 4 + 3x", "psize": 50, "gap": 66,
             "lines": [("l1", "= 2x + 3x + 4", "blue", 44)], "ans": ("ans", "= 5x + 4"), "asize": 54},
    "equiv": {"head": "Example 1 · Equivalent?", "prob": ["3(x + 7) + 2    and    5 + 3(x + 6)"], "psize": 32, "gap": 60,
              "lines": [("l1", "3(x + 7) + 2  =  3x + 23", "ink", 36), ("l2", "5 + 3(x + 6)  =  3x + 23", "ink", 36)], "ans": ("ans", "Equivalent!"), "asize": 48},
    "sub": {"head": "Test with a Number", "prob": ["5(x + 4)    and    5x + 4"], "psize": 38, "gap": 60,
            "lines": [("l1", "x = 0:    5(0 + 4) = 20", "ink", 36), ("l1", "5(0) + 4 = 4", "ink", 36)], "ans": ("ans", "NOT equivalent"), "asize": 46},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can write expressions in simplest form and check if two expressions are equivalent.",
    "words": [["Equivalent expressions", "عبارات متكافئة", "Expressions that always have the same value."], ["Like terms", "الحدود المتشابهة", "Terms with the same variable: 3x and 5x."],
              ["Simplest form", "أبسط صورة", "No like terms and no parentheses."], ["Commutative Property", "خاصية الإبدال", "Order does not matter: a + b = b + a."],
              ["Associative Property", "خاصية التجميع", "Grouping does not matter: (a + b) + c = a + (b + c)."]],
    "notes": ["Equivalent expressions have the same value for every value of the variable.", "Check 1: simplify both. Same terms? Equivalent.",
              "Check 2: substitute 2 or 3 values. Different even once? Not equivalent.", "Combine like terms: 2x + 4 + 3x = 5x + 4. x terms and numbers are not like terms."],
    "quizzes": [
        [{"q": "Are 3(x + 7) + 2 and 5 + 3(x + 6) equivalent?", "o": ["Yes, both are 3x + 23", "No: 3x + 23 and 3x + 11", "No: 3x + 9 and 3x + 11", "Yes, both are 3x + 9"], "a": 0, "why": "3x + 21 + 2 = 3x + 23. 5 + 3x + 18 = 3x + 23. Same terms, so equivalent.", "p": 317, "ex": [5, "Example 1 · p. 317"], "t": "equiv"},
         {"q": "Are 4(2x + 3) + 5 and (4x + 3) + 5 equivalent?", "o": ["Yes, both are 8x + 17", "No: 8x + 17 and 4x + 8"], "a": 1, "why": "4(2x + 3) + 5 = 8x + 17, but (4x + 3) + 5 = 4x + 8. Different terms.", "p": 316, "ex": [6, "Not Equivalent · p. 316"], "t": "equiv"},
         {"q": "Use substitution. Are 2x + x + x and 4x equivalent?", "o": ["Yes: both are 4 when x = 1 and 8 when x = 2", "No: 2x + x + x = 3x", "No: 4x is always greater", "Only when x = 0"], "a": 0, "why": "x = 0: 0 and 0. x = 1: 4 and 4. x = 2: 8 and 8. They are equivalent.", "p": 319, "ex": [7, "Example 2 · p. 319"], "t": "sub"},
         {"q": "Simplify 2x + 4 + 3x.", "o": ["9x", "5x + 4", "6x + 3", "5x + 4x"], "a": 1, "why": "2x + 3x = 5x. The 4 stays: 5x + 4.", "p": 321, "ex": [8, "Combine Like Terms · p. 321"], "t": "like"},
         {"q": "Are 5(x + 4) and 5x + 4 equivalent?", "o": ["Yes, always", "No: when x = 0, one is 20 and the other is 4", "Only when x = 1"], "a": 1, "why": "5(0 + 4) = 20 but 5(0) + 4 = 4. Different, so not equivalent.", "p": 318, "ex": [7, "Example 2 · p. 319"], "t": "sub"}],
        [{"q": "Are (x + 10) + x + 9 and 2(x + 7) + 5 equivalent?", "o": ["Yes, both are 2x + 19", "No: 2x + 19 and 2x + 12", "No: x + 19 and 2x + 19"], "a": 0, "why": "x + x + 10 + 9 = 2x + 19. 2x + 14 + 5 = 2x + 19. Equivalent.", "p": 327, "ex": [5, "Example 1 · p. 317"], "t": "equiv"},
         {"q": "Are 3x + 2x + x and 7x equivalent?", "o": ["Yes", "No: 3x + 2x + x = 6x, not 7x", "Only when x = 1"], "a": 1, "why": "3x + 2x + x = 6x. When x = 1: 6 and 7. Not equivalent.", "p": 327, "ex": [7, "Example 2 · p. 319"], "t": "sub"},
         {"q": "Simplify 3x + 4 + 5x − 1.", "o": ["8x + 5", "11x", "8x + 3", "2x + 3"], "a": 2, "why": "3x + 5x = 8x and 4 − 1 = 3. So 8x + 3.", "p": 327, "ex": [9, "Example 4 · p. 323"], "t": "like"},
         {"q": "Simplify 10 + 7x − 5 + 4x.", "o": ["11x + 5", "16x", "11x + 15", "3x + 5"], "a": 0, "why": "7x + 4x = 11x and 10 − 5 = 5. So 11x + 5.", "p": 327, "ex": [9, "Example 4 · p. 323"], "t": "like"},
         {"q": "Test Practice: Which is equivalent to 3/4(8x + 1) + 3x + 1/4?", "o": ["6x + 1", "9x + 1", "9x + 2", "11x + 1"], "a": 1, "why": "3/4(8x) = 6x and 3/4(1) = 3/4. 6x + 3x = 9x and 3/4 + 1/4 = 1. So 9x + 1.", "p": 327, "ex": [9, "Example 4 · p. 323"], "t": "like"}],
        [{"q": "A student says 1/2x + 2 + 1 1/2x and 2x + 2 are equivalent. Is the student correct?", "o": ["Yes: 1/2x + 1 1/2x = 2x", "No: they are never equal", "Only when x = 0"], "a": 0, "why": "1/2x + 1 1/2x = 2x. So the first expression is 2x + 2. Equivalent.", "p": 328, "ex": [8, "Combine Like Terms · p. 321"], "t": "like"},
         {"q": "Which expression is equivalent to 3(n + 1) + 7?", "o": ["3n + 8", "8 + 3n + 2", "3n + 4", "10n"], "a": 1, "why": "3(n + 1) + 7 = 3n + 3 + 7 = 3n + 10. And 8 + 3n + 2 = 3n + 10.", "p": 316, "ex": [5, "Example 1 · p. 317"], "t": "equiv"},
         {"q": "Are y + 2y + 3 and 1 + y + 2(y + 1) equivalent?", "o": ["No: 3y + 3 and 3y + 2", "No: 3y + 3 and 2y + 3", "Yes: both simplify to 3y + 3"], "a": 2, "why": "y + 2y + 3 = 3y + 3. 1 + y + 2y + 2 = 3y + 3. Equivalent.", "p": 320, "ex": [5, "Example 1 · p. 317"], "t": "equiv"},
         {"q": "Which expression is NOT equivalent to 6x + 12?", "o": ["6(x + 2)", "3(2x + 4)", "2x + 12 + 4x", "6x + 2"], "a": 3, "why": "6(x + 2), 3(2x + 4) and 2x + 12 + 4x all equal 6x + 12. 6x + 2 does not.", "p": 328, "ex": [6, "Not Equivalent · p. 316"], "t": "sub"},
         {"q": "Records cost $10.50 each (good), $19.95 each (like new) and $5 each (fair). Mrs. Watson buys 3 good, 2 like new and 1 fair. Shipping is $8. What is the total cost?", "o": ["$84.40", "$76.40", "$43.45", "$92.40"], "a": 0, "why": "3(10.50) + 2(19.95) + 1(5) + 8 = 31.50 + 39.90 + 5 + 8 = $84.40.", "p": 328, "ex": [9, "Example 4 · p. 323"], "t": "like"}],
    ],
}
