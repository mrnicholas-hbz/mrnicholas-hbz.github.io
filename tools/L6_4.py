"""Lesson 6-4 One-Step Multiplication Equations. Book pp. 359–368."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "6-4", "title": "One-Step Multiplication Equations", "module": 6, "pages": "359–368",
    "ican": ("write and solve multiplication equations by dividing each side by the same number.",
             ["Write a multiplication equation for a story.", "Divide to undo multiplication.", "Check the solution."], 359),
    "words": [("Multiplication equation", "معادلة ضرب", "An equation like 4x = 12."),
              ("Inverse operations", "العمليات العكسية", "Operations that undo each other: × and ÷."),
              ("Division Property of Equality", "خاصية القسمة للمساواة", "Divide each side by the same number. It stays equal."),
              ("Coefficient", "المعامل", "The number in front of x. In 4x, it is 4.")], "wpage": 359,
    "slides": [
        {"type": "example", "title": "Write a Multiplication Equation", "page": 360, "prompt": "Kosumi saves the same amount each week for 4 weeks. She saves $55. Write an equation.",
         "note": "Learn: Write Multiplication Equations, p. 360.",
         "work": [("weeks × amount each week = total", D_), "", "Let a = amount each week.", ("4a = 55", G)], "wsize": 24,
         "steps": ["Words: 4 weeks times a = $55.", "Define the variable: a.", "Write: 4a = 55."], "answer": "4a = 55"},
        {"type": "example", "title": "Example 1 · Write It", "page": 360, "prompt": "A ticket package cost $745. Each friend paid $186.25. Write an equation for the number of friends.",
         "note": "Example 1, p. 360: 186.25f = 745.",
         "work": [("friends × each pays = total", D_), "", "Let f = number of friends.", ("186.25f = 745", G)], "wsize": 24,
         "steps": ["Number of friends times $186.25 is $745.", "Let f = number of friends.", "Write: 186.25f = 745."], "answer": "186.25f = 745"},
        {"type": "learn", "title": "Undo Multiplication", "page": 362, "sub": "Divide EACH side by the same number. The two sides stay equal.",
         "note": "Learn: Solve Multiplication Equations, pp. 361–362.",
         "cards": [("Equation", ["4x = 12"], D_), ("Divide each side by 4", ["4x ÷ 4 = 12 ÷ 4"], B), ("Solution", [("x = 3", G), "", "Check: 4(3) = 12 ✓"], G)], "bsize": 28},
        {"type": "example", "title": "Example 2 · Solve and Check", "page": 362, "prompt": "Solve 2x = 10. Check your solution.",
         "note": "Example 2, pp. 362–363: x = 5.",
         "work": ["2x = 10", "2x ÷ 2 = 10 ÷ 2", ("x = 5", G), "", "Check: 2(5) = 10  ✓"], "wsize": 30,
         "steps": ["x is multiplied by 2.", "Divide each side by 2.", "Check by substituting 5."], "answer": "x = 5"},
        {"type": "example", "title": "Example 3 · Fractions", "page": 364, "prompt": "Solve 2/3 m = 5/8.",
         "note": "Example 3, p. 364: m = 15/16.",
         "work": ["2/3 m = 5/8", "m = 5/8 ÷ 2/3", "m = 5/8 × 3/2", ("m = 15/16", G)], "wsize": 30,
         "steps": ["Divide each side by 2/3.", "Dividing by 2/3 = multiplying by 3/2.", "5 × 3 = 15 and 8 × 2 = 16."], "answer": "m = 15/16"},
        {"type": "example", "title": "Apply · Sugar in Iced Tea", "page": 365, "prompt": "Brand A: 63 g of sugar in 3 servings. Brand B: 74 g in 4 servings. Which has more sugar per serving?",
         "note": "Apply, p. 365: Brand A (Aunt Maggie's) has 2.5 g more.",
         "work": ["A:  3s = 63,  s = 21 g", "B:  4s = 74,  s = 18.5 g", "", ("21 − 18.5 = 2.5", G)], "wsize": 26,
         "steps": ["Write 3s = 63 and 4s = 74.", "Divide to find one serving.", "Compare: 21 g and 18.5 g."], "answer": "Brand A, 2.5 g more"},
    ],
    "keynotes": [("Multiplication equation:", " 4x = 12.", D_), ("Undo × with ÷:", " divide EACH side by the coefficient.", B),
                 ("Careful:", " 3x = 9 means DIVIDE by 3, so x = 3.", R), ("Fractions:", " divide by 2/3 = multiply by 3/2.", T_), ("Check:", " 4(3) = 12 ✓", G)], "kpage": 359,
    "check": {"page": 363, "note": "Checks, pp. 361–364.",
              "qs": ["Solve 84 = 7x.", "A lake path is 2.6 miles around. Doug biked 18.2 miles. Solve 2.6t = 18.2 to find how many times he went around."],
              "ans": [("84 ÷ 7 = 7x ÷ 7", "x = 12"), ("t = 18.2 ÷ 2.6", "t = 7 times")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson six four. One step multiplication equations. Let's go!", "Today: Lesson 6-4. One-Step Multiplication Equations. Let's go!", None, 1.04)]),
    ("write", [("Kosumi saves the same amount each week, for four weeks. She saves fifty five dollars.", "Kosumi saves the same amount for 4 weeks. Total: $55.", None, 0.98),
               ("Let a be the amount each week. Four times a, equals fifty five.", "Let a = amount each week. 4 × a = 55.", "l1", 1.0),
               ("So, four a equals fifty five.", "4a = 55", "ans", 1.0)]),
    ("solve", [("Now solve four x, equals twelve.", "Now solve 4x = 12.", None, 1.0),
               ("Division undoes multiplication. Divide each side by four.", "Division undoes multiplication. Divide each side by 4.", "l1", 1.0),
               ("Twelve divided by four is three. So, x equals three!", "12 ÷ 4 = 3. So, x = 3!", "ans", 1.0)]),
    ("ex2", [("Example two. Solve two x equals ten.", "Example 2. Solve 2x = 10.", None, 1.0),
             ("Divide each side by two. X equals five.", "Divide each side by 2: x = 5.", "l1", 1.0),
             ("Check it. Two times five is ten. True!", "Check: 2 × 5 = 10. True!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Solve three x, equals nine.", "Your turn! Solve 3x = 9.", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it twenty seven? Nope! Don't multiply. Divide by three.", "Is it 27? No! Don't multiply. Divide by 3.", "wrong", 1.02),
                ("The answer is three! Nine divided by three is three.", "It's 3! 9 ÷ 3 = 3.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 6-4 · One-Step Multiplication Equations"
TITLE = ("Module 6 · Lesson 6-4", "Multiplication Equations")
TURN = {"q1": "Solve", "q2": "3x = 9", "opts": [("A", "27"), ("B", "3"), ("C", "6")], "wrong": "A", "right": "B", "note": "9 ÷ 3 = 3"}

from vwork import *
WORK = {
    "write": {"head": "Write an Equation", "prob": ["Same amount each week, 4 weeks", "Total saved: $55"], "psize": 32, "gap": 62,
              "lines": [("l1", "Let a = amount each week", "blue", 36)], "ans": ("ans", "4a = 55"), "asize": 54},
    "solve": {"head": "Undo Multiplication", "prob": "4x = 12", "psize": 52, "gap": 64,
              "lines": [("l1", "4x ÷ 4 = 12 ÷ 4", "blue", 42)], "ans": ("ans", "x = 3"), "asize": 56},
    "ex2": {"head": "Example 2 · Solve and Check", "prob": "2x = 10", "psize": 52, "gap": 64,
            "lines": [("l1", "2x ÷ 2 = 10 ÷ 2", "blue", 40), ("l1", "x = 5", "green", 46)], "ans": ("ans", "Check: 2(5) = 10"), "asize": 42},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can write and solve multiplication equations by dividing each side by the same number.",
    "words": [["Multiplication equation", "معادلة ضرب", "An equation like 4x = 12."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: × and ÷."],
              ["Division Property of Equality", "خاصية القسمة للمساواة", "Divide each side by the same number. It stays equal."], ["Coefficient", "المعامل", "The number in front of x. In 4x, it is 4."]],
    "notes": ["Multiplication equation: 4x = 12.", "Undo × with ÷: divide EACH side by the coefficient.", "3x = 9 means divide by 3: x = 3, not 27.",
              "Fractions: dividing by 2/3 is the same as multiplying by 3/2.", "Check: put your answer back in."],
    "quizzes": [
        [{"q": "Kosumi saves the same amount each week for 4 weeks. She saves $55 in all. Let a = amount each week. Which equation fits?", "o": ["a + 4 = 55", "4a = 55", "a ÷ 4 = 55", "55a = 4"], "a": 1, "why": "4 weeks times a equals 55: 4a = 55.", "p": 360, "ex": [4, "Write a Multiplication Equation · p. 360"], "t": "write"},
         {"q": "A ticket package cost $745. Each friend paid $186.25. Let f = number of friends. Which equation fits?", "o": ["186.25f = 745", "f + 186.25 = 745", "745f = 186.25", "f ÷ 186.25 = 745"], "a": 0, "why": "Number of friends times $186.25 equals $745.", "p": 360, "ex": [5, "Example 1 · p. 360"], "t": "write"},
         {"q": "Solve 4x = 12.", "o": ["48", "8", "3", "16"], "a": 2, "why": "Divide each side by 4: x = 12 ÷ 4 = 3.", "p": 361, "ex": [6, "Undo Multiplication · p. 362"], "t": "solve"},
         {"q": "Solve 84 = 7x.", "o": ["12", "77", "588", "91"], "a": 0, "why": "Divide each side by 7: x = 84 ÷ 7 = 12.", "p": 363, "ex": [7, "Example 2 · p. 362"], "t": "ex2"},
         {"q": "Solve 2/3 m = 5/8.", "o": ["5/12", "15/16", "10/24", "1 1/3"], "a": 1, "why": "m = 5/8 ÷ 2/3 = 5/8 × 3/2 = 15/16.", "p": 364, "ex": [8, "Example 3 · p. 364"], "t": "ex2"}],
        [{"q": "Solve 12 = 6x.", "o": ["72", "6", "2", "18"], "a": 2, "why": "Divide each side by 6: x = 2.", "p": 367, "ex": [7, "Example 2 · p. 362"], "t": "ex2"},
         {"q": "Solve 3z = 15.", "o": ["5", "45", "12", "18"], "a": 0, "why": "Divide each side by 3: z = 5.", "p": 367, "ex": [7, "Example 2 · p. 362"], "t": "solve"},
         {"q": "Tickets cost $374 in all. Each person paid $46.75. Solve 46.75p = 374 to find the number of people.", "o": ["6", "7", "8", "9"], "a": 2, "why": "p = 374 ÷ 46.75 = 8.", "p": 367, "ex": [5, "Example 1 · p. 360"], "t": "write"},
         {"q": "Mailing costs $3.25 per pound. Georgia paid $9.75. Solve 3.25w = 9.75 to find the weight.", "o": ["13 pounds", "6.5 pounds", "3 pounds", "31.7 pounds"], "a": 2, "why": "w = 9.75 ÷ 3.25 = 3 pounds.", "p": 367, "ex": [5, "Example 1 · p. 360"], "t": "write"},
         {"q": "Test Practice: Solve 3.9x = 16.068.", "o": ["4.12", "62.67", "12.168", "41.2"], "a": 0, "why": "x = 16.068 ÷ 3.9 = 4.12.", "p": 367, "ex": [7, "Example 2 · p. 362"], "t": "ex2"}],
        [{"q": "Brand A iced tea has 63 g of sugar in 3 servings. Brand B has 74 g in 4 servings. Which has more sugar per serving, and how much more?", "o": ["Brand B, 11 g more", "Brand A, 2.5 g more", "Brand A, 21 g more", "They are the same"], "a": 1, "why": "A: 63 ÷ 3 = 21 g. B: 74 ÷ 4 = 18.5 g. 21 − 18.5 = 2.5 g.", "p": 365, "ex": [9, "Apply · p. 365"], "t": "solve"},
         {"q": "Chips: Northern has 1,530 mg of sodium in 9 servings. Heartland has 1,211 mg in 7 servings. Which has more sodium per serving?", "o": ["Northern, 170 mg more", "Heartland, 3 mg more", "Northern, 319 mg more", "They are the same"], "a": 1, "why": "Northern: 1,530 ÷ 9 = 170 mg. Heartland: 1,211 ÷ 7 = 173 mg. Heartland has 3 mg more.", "p": 366, "ex": [9, "Apply · p. 365"], "t": "solve"},
         {"q": "Juice: Brand A has 120 g of carbohydrates in 4 servings. Brand B has 87 g in 3 servings. Which has more per serving?", "o": ["Brand B, 1 g more", "Brand A, 33 g more", "Brand A, 1 g more", "They are the same"], "a": 2, "why": "A: 120 ÷ 4 = 30 g. B: 87 ÷ 3 = 29 g. Brand A has 1 g more.", "p": 368, "ex": [9, "Apply · p. 365"], "t": "solve"},
         {"q": "Earline needs $367.50. She saves $52.50 each week. Will she have enough in 6 weeks?", "o": ["Yes, she will have $367.50", "No, she will have $315. She needs 7 weeks.", "Yes, she will have $420"], "a": 1, "why": "52.50 × 6 = $315. 52.5w = 367.5 gives w = 7 weeks.", "p": 368, "ex": [7, "Example 2 · p. 362"], "t": "ex2"},
         {"q": "Find the error. A student solved 3x = 9 by multiplying each side by 3 and got x = 27. What is the correct answer?", "o": ["27", "6", "3", "12"], "a": 2, "why": "To undo × 3, divide each side by 3: x = 9 ÷ 3 = 3.", "p": 368, "ex": [6, "Undo Multiplication · p. 362"], "t": "turn"}],
    ],
}
