"""Lesson 6-3 One-Step Subtraction Equations. Book pp. 351–358."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "6-3", "title": "One-Step Subtraction Equations", "module": 6, "pages": "351–358",
    "ican": ("write and solve subtraction equations by adding the same number to each side.",
             ["Write a subtraction equation for a story.", "Add to undo subtraction.", "Check the solution."], 351),
    "words": [("Subtraction equation", "معادلة طرح", "An equation like x − 15 = 11."),
              ("Inverse operations", "العمليات العكسية", "Operations that undo each other: − and +."),
              ("Addition Property of Equality", "خاصية الجمع للمساواة", "Add the same number to each side. It stays equal."),
              ("Check", "يتحقق", "Put the answer back in the equation.")], "wpage": 351,
    "slides": [
        {"type": "example", "title": "Write a Subtraction Equation", "page": 352, "prompt": "Caroline gave Everly 8 beads. She has 37 beads left. Write an equation for her total.",
         "note": "Learn: Write Subtraction Equations, p. 352.",
         "work": [("total − given away = left", D_), "", "Let t = total beads.", ("t − 8 = 37", G)], "wsize": 28,
         "steps": ["Words: total minus given away = left.", "Define the variable: t.", "Write the equation."], "answer": "t − 8 = 37"},
        {"type": "example", "title": "Example 1 · Write It", "page": 352, "prompt": "The youngest astronaut was 25. That is 52 years less than John Glenn's age. Write an equation.",
         "note": "Example 1, p. 352: a − 52 = 25.",
         "work": [("Glenn's age − 52 = 25", D_), "", "Let a = John Glenn's age.", ("a − 52 = 25", G)], "wsize": 28,
         "steps": ["\"52 years less than his age\"", "means his age − 52.", "That equals 25."], "answer": "a − 52 = 25"},
        {"type": "learn", "title": "Undo Subtraction", "page": 353, "sub": "Add the same number to EACH side. The two sides stay equal.",
         "note": "Learn: Solve Subtraction Equations, p. 353.",
         "cards": [("Equation", ["x − 15 = 11"], D_), ("Add 15 to each side", ["x − 15 + 15 = 11 + 15"], B), ("Solution", [("x = 26", G), "", "Check: 26 − 15 = 11 ✓"], G)], "bsize": 26},
        {"type": "example", "title": "Example 2 · Solve and Check", "page": 354, "prompt": "Solve 32 = x − 7. Check your solution.",
         "note": "Example 2, p. 354: x = 39.",
         "work": ["32 = x − 7", "32 + 7 = x − 7 + 7", ("39 = x", G), "", "Check: 39 − 7 = 32  ✓"], "wsize": 28,
         "steps": ["7 is subtracted from x.", "Add 7 to each side.", "Check by substituting 39."], "answer": "x = 39"},
        {"type": "example", "title": "Example 3 · Fractions", "page": 354, "prompt": "Solve m − 13 2/3 = 2 1/6.",
         "note": "Example 3, p. 354: m = 15 5/6.",
         "work": ["m − 13 2/3 = 2 1/6", "m − 13 4/6 = 2 1/6", "m = 2 1/6 + 13 4/6", ("m = 15 5/6", G)], "wsize": 28,
         "steps": ["Like denominators: 2/3 = 4/6.", "Add 13 4/6 to each side.", "2 1/6 + 13 4/6 = 15 5/6."], "answer": "m = 15 5/6"},
        {"type": "example", "title": "Apply · Golf Outing", "page": 357, "prompt": "Gus spent $94.50, $44.25 and $11.25. He has $517.92 left. How much did he have at first?",
         "note": "Practice 11, p. 357: $667.92.",
         "work": ["spent: 94.50 + 44.25 + 11.25 = 150", "", "x − 150 = 517.92", "x = 517.92 + 150", ("x = 667.92", G)], "wsize": 24,
         "steps": ["Add what he spent: $150.", "Start − spent = left.", "Add 150 to each side."], "answer": "$667.92"},
    ],
    "keynotes": [("Subtraction equation:", " x − 15 = 11.", D_), ("Undo − with +:", " add the same number to EACH side.", B),
                 ("Careful:", " x − 3.2 = 5.5 means ADD 3.2, so x = 8.7.", R), ("Check:", " 8.7 − 3.2 = 5.5 ✓", G)], "kpage": 351,
    "check": {"page": 354, "note": "Checks, pp. 353–356.",
              "qs": ["Solve 2,019 = x − 731.", "An e-book costs $14.95. That is $7.55 less than the hardback, h. Write and solve an equation."],
              "ans": [("2,019 + 731 = x", "x = 2,750"), ("h − 7.55 = 14.95, so h = 14.95 + 7.55", "h = $22.50")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson six three. One step subtraction equations. Let's go!", "Today: Lesson 6-3. One-Step Subtraction Equations. Let's go!", None, 1.04)]),
    ("write", [("Caroline gave away eight beads. She has thirty seven left.", "Caroline gave away 8 beads. She has 37 left.", None, 1.0),
               ("Let t be the total beads. The total, minus eight, equals thirty seven.", "Let t = total beads. Total − 8 = 37.", "l1", 1.0),
               ("So, t minus eight equals thirty seven.", "t − 8 = 37", "ans", 1.0)]),
    ("solve", [("Now solve x minus fifteen, equals eleven.", "Now solve x − 15 = 11.", None, 1.0),
               ("Addition undoes subtraction. Add fifteen, to each side.", "Addition undoes subtraction. Add 15 to each side.", "l1", 1.0),
               ("Eleven plus fifteen is twenty six. So, x equals twenty six!", "11 + 15 = 26. So, x = 26!", "ans", 1.0)]),
    ("ex2", [("Example two. Solve thirty two equals x, minus seven.", "Example 2. Solve 32 = x − 7.", None, 1.0),
             ("Add seven to each side. Thirty nine equals x.", "Add 7 to each side: 39 = x.", "l1", 1.0),
             ("Check it. Thirty nine minus seven is thirty two. True!", "Check: 39 − 7 = 32. True!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Solve x minus three point two, equals five point five.", "Your turn! Solve x − 3.2 = 5.5.", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it two point three? Nope! Don't subtract. Add three point two.", "Is it 2.3? No! Don't subtract. Add 3.2.", "wrong", 1.02),
                ("The answer is eight point seven!", "It's 8.7! 5.5 + 3.2 = 8.7.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 6-3 · One-Step Subtraction Equations"
TITLE = ("Module 6 · Lesson 6-3", "One-Step Subtraction Equations")
TURN = {"q1": "Solve", "q2": "x − 3.2 = 5.5", "opts": [("A", "2.3"), ("B", "8.7"), ("C", "5.5")], "wrong": "A", "right": "B", "note": "5.5 + 3.2 = 8.7"}

from vwork import *
WORK = {
    "write": {"head": "Write an Equation", "prob": ["Gave away 8 beads", "37 beads left"], "psize": 36, "gap": 62,
              "lines": [("l1", "Let t = total beads", "blue", 36)], "ans": ("ans", "t − 8 = 37"), "asize": 54},
    "solve": {"head": "Undo Subtraction", "prob": "x − 15 = 11", "psize": 52, "gap": 64,
              "lines": [("l1", "x − 15 + 15 = 11 + 15", "blue", 40)], "ans": ("ans", "x = 26"), "asize": 56},
    "ex2": {"head": "Example 2 · Solve and Check", "prob": "32 = x − 7", "psize": 52, "gap": 64,
            "lines": [("l1", "32 + 7 = x − 7 + 7", "blue", 40), ("l1", "39 = x", "green", 46)], "ans": ("ans", "Check: 39 − 7 = 32"), "asize": 40},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can write and solve subtraction equations by adding the same number to each side.",
    "words": [["Subtraction equation", "معادلة طرح", "An equation like x − 15 = 11."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: − and +."],
              ["Addition Property of Equality", "خاصية الجمع للمساواة", "Add the same number to each side. It stays equal."], ["Check", "يتحقق", "Put the answer back in the equation."]],
    "notes": ["Subtraction equation: x − 15 = 11.", "Undo − with +: add the same number to EACH side.", "x − 3.2 = 5.5 means add 3.2: x = 8.7.", "Check: put your answer back in. Is it true?"],
    "quizzes": [
        [{"q": "Caroline gave Everly 8 beads and has 37 left. Let t = her total beads. Which equation fits?", "o": ["t + 8 = 37", "t − 8 = 37", "8 − t = 37", "37 − t = 8"], "a": 1, "why": "Total minus 8 given away equals 37 left: t − 8 = 37.", "p": 352, "ex": [4, "Write a Subtraction Equation · p. 352"], "t": "write"},
         {"q": "The youngest astronaut was 25. That is 52 years less than John Glenn's age, a. Which equation fits?", "o": ["a − 52 = 25", "a + 52 = 25", "52 − a = 25", "25 − a = 52"], "a": 0, "why": "52 years less than Glenn's age is a − 52. That equals 25.", "p": 352, "ex": [5, "Example 1 · p. 352"], "t": "write"},
         {"q": "Solve x − 15 = 11.", "o": ["4", "26", "165", "−4"], "a": 1, "why": "Add 15 to each side: x = 11 + 15 = 26.", "p": 353, "ex": [6, "Undo Subtraction · p. 353"], "t": "solve"},
         {"q": "Solve 32 = x − 7.", "o": ["25", "224", "39", "32"], "a": 2, "why": "Add 7 to each side: 32 + 7 = 39, so x = 39.", "p": 354, "ex": [7, "Example 2 · p. 354"], "t": "ex2"},
         {"q": "Solve 2,019 = x − 731.", "o": ["1,288", "2,750", "2,740", "1,388"], "a": 1, "why": "Add 731 to each side: 2,019 + 731 = 2,750.", "p": 354, "ex": [7, "Example 2 · p. 354"], "t": "ex2"}],
        [{"q": "Solve 24 = x − 5.", "o": ["19", "29", "120", "30"], "a": 1, "why": "Add 5 to each side: x = 24 + 5 = 29.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": "ex2"},
         {"q": "Solve z − 7 = 19.", "o": ["26", "12", "133", "25"], "a": 0, "why": "Add 7 to each side: z = 19 + 7 = 26.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": "solve"},
         {"q": "Solve 67.9 = c − 4.45.", "o": ["63.45", "72.35", "71.35", "64.45"], "a": 1, "why": "Add 4.45 to each side: c = 67.90 + 4.45 = 72.35.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": "ex2"},
         {"q": "Izan's youngest relative is 5. That is 79 years less than his oldest relative's age. How old is the oldest relative?", "o": ["74", "395", "79", "84"], "a": 3, "why": "a − 79 = 5, so a = 5 + 79 = 84.", "p": 357, "ex": [5, "Example 1 · p. 352"], "t": "write"},
         {"q": "Test Practice: Solve x − 7.49 = 87.3.", "o": ["79.81", "94.79", "94.72", "80.81"], "a": 1, "why": "x = 87.30 + 7.49 = 94.79.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": "ex2"}],
        [{"q": "Gus spent $94.50, $44.25 and $11.25. He has $517.92 left. How much did he have at first?", "o": ["$367.92", "$667.92", "$517.92", "$150.00"], "a": 1, "why": "He spent $150. x − 150 = 517.92, so x = $667.92.", "p": 358, "ex": [9, "Apply · Golf Outing · p. 357"], "t": "solve"},
         {"q": "Nina used 12 1/3 yards of ribbon for bows and 5 2/3 yards for gifts. She has 17 2/3 yards left. How much did she have at the start?", "o": ["35 2/3 yards", "18 yards", "17 2/3 yards", "5 2/3 yards"], "a": 0, "why": "She used 12 1/3 + 5 2/3 = 18 yards. r − 18 = 17 2/3, so r = 35 2/3.", "p": 356, "ex": [9, "Apply · Golf Outing · p. 357"], "t": "solve"},
         {"q": "Find the error. A student solved x − 3.2 = 5.5 by subtracting 3.2 and got x = 2.3. What is the correct answer?", "o": ["2.3", "8.7", "5.5", "17.6"], "a": 1, "why": "To undo − 3.2, add 3.2 to each side: x = 5.5 + 3.2 = 8.7.", "p": 358, "ex": [6, "Undo Subtraction · p. 353"], "t": "turn"},
         {"q": "Jeri's rocket reached 18 yards. That is 7 yards less than Devon's rocket. Did Devon's rocket go higher than 23 yards?", "o": ["No, it reached 11 yards", "No, it reached exactly 23 yards", "Yes, it reached 25 yards"], "a": 2, "why": "d − 7 = 18, so d = 25 yards. 25 is greater than 23.", "p": 358, "ex": [5, "Example 1 · p. 352"], "t": "write"},
         {"q": "Rose needed 1 1/2 cups of sugar. That is 1 1/4 cups less than the flour, f. How much flour did she need?", "o": ["1/4 cup", "2 3/4 cups", "2 1/2 cups", "3 cups"], "a": 1, "why": "f − 1 1/4 = 1 1/2, so f = 1 1/2 + 1 1/4 = 2 3/4 cups.", "p": 357, "ex": [8, "Example 3 · p. 354"], "t": "ex2"}],
    ],
}
