"""Lesson 6-2 One-Step Addition Equations. Book pp. 341–350."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "6-2", "title": "One-Step Addition Equations", "module": 6, "pages": "341–350",
    "ican": ("write and solve addition equations by subtracting the same number from each side.",
             ["Write an addition equation for a story.", "Subtract to undo addition.", "Check the solution."], 341),
    "words": [("Equation", "المعادلة", "A math sentence with an = sign."),
              ("Inverse operations", "العمليات العكسية", "Operations that undo each other: + and −."),
              ("Subtraction Property of Equality", "خاصية الطرح للمساواة", "Subtract the same number from each side. It stays equal."),
              ("Define the variable", "تحديد المتغير", "Say what the letter stands for.")], "wpage": 341,
    "slides": [
        {"type": "example", "title": "Write an Addition Equation", "page": 342, "prompt": "The U.S. won 23 more swimming medals than Australia. The U.S. won 33. Write an equation.",
         "note": "Learn: Write Addition Equations, p. 342.",
         "work": [("Australia's medals + 23 = 33", D_), "", "Let m = Australia's medals.", ("m + 23 = 33", G)], "wsize": 26,
         "steps": ["Words: what adds up to what?", "Define the variable.", "Write the equation."], "answer": "m + 23 = 33"},
        {"type": "example", "title": "Example 1 · Write It", "page": 342, "prompt": "Ruben and Tariq downloaded 245.5 MB. Ruben downloaded 132 MB. Write an equation for Tariq.",
         "note": "Example 1, p. 342.",
         "work": [("Ruben + Tariq = total", D_), "", "Let m = MB Tariq downloaded.", ("132 + m = 245.5", G)], "wsize": 26,
         "steps": ["The two parts add to the total.", "Let m = Tariq's MB.", "132 + m = 245.5"], "answer": "132 + m = 245.5"},
        {"type": "learn", "title": "Undo Addition", "page": 344, "sub": "Subtract the same number from EACH side. The two sides stay equal.",
         "note": "Learn: Solve Addition Equations, p. 344.",
         "cards": [("Equation", ["x + 4 = 7"], D_), ("Subtract 4 from each side", ["x + 4 − 4 = 7 − 4"], B), ("Solution", [("x = 3", G), "", "Check: 3 + 4 = 7 ✓"], G)], "bsize": 28},
        {"type": "example", "title": "Example 2 · Solve and Check", "page": 345, "prompt": "Solve 8 = x + 3. Check your solution.",
         "note": "Example 2, p. 345: x = 5.",
         "work": ["8 = x + 3", "8 − 3 = x + 3 − 3", ("5 = x", G), "", "Check: 8 = 5 + 3  ✓"], "wsize": 28,
         "steps": ["3 is added to x.", "Subtract 3 from each side.", "Check by substituting 5."], "answer": "x = 5"},
        {"type": "example", "title": "Example 3 · Fractions", "page": 346, "prompt": "Solve 3 3/4 + m = 7 1/2.",
         "note": "Example 3, p. 346: m = 3 3/4.",
         "work": ["3 3/4 + m = 7 1/2", "3 3/4 + m = 7 2/4", "m = 7 2/4 − 3 3/4", ("m = 3 3/4", G)], "wsize": 28,
         "steps": ["Use like denominators: 1/2 = 2/4.", "Subtract 3 3/4 from each side.", "Check: 3 3/4 + 3 3/4 = 7 1/2."], "answer": "m = 3 3/4"},
        {"type": "example", "title": "Apply · Book Sale", "page": 347, "prompt": "Abigail has $70. She buys 2 paperbacks ($8.25 each), 1 hardcover ($19.49) and 1 e-book ($10.99). How much more can she spend?",
         "note": "Apply, p. 347: $23.02.",
         "work": ["2(8.25) + 19.49 + 10.99 = 46.98", "", "46.98 + m = 70", "m = 70 − 46.98", ("m = 23.02", G)], "wsize": 24,
         "steps": ["Add what she spent: $46.98.", "Spent + left = 70.", "Subtract 46.98 from each side."], "answer": "$23.02 more"},
    ],
    "keynotes": [("Write:", " words, then define the variable, then the equation.", D_), ("Addition equation:", " x + 4 = 7.", B),
                 ("Undo + with −:", " subtract the same number from EACH side.", R), ("Check:", " put your answer back in. Is it true?", G)], "kpage": 341,
    "check": {"page": 346, "note": "Checks, pp. 343–346.",
              "qs": ["Solve 570 = 33 + x.", "Together Zacharias and Paz have $756.80. Zacharias has $489.50. How much does Paz have?"],
              "ans": [("570 − 33 = x", "x = 537"), ("489.50 + p = 756.80, so p = 756.80 − 489.50", "$267.30")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson six two. One step addition equations. Let's go!", "Today: Lesson 6-2. One-Step Addition Equations. Let's go!", None, 1.04)]),
    ("write", [("The U S won twenty three more swimming medals than Australia. The U S won thirty three.", "The U.S. won 23 more medals than Australia. The U.S. won 33.", None, 0.98),
               ("Let m be Australia's medals.", "Let m = Australia's medals.", "l1", 1.0),
               ("Australia's medals, plus twenty three, equals thirty three.", "m + 23 = 33", "ans", 1.0)]),
    ("solve", [("Now solve x plus four, equals seven.", "Now solve x + 4 = 7.", None, 1.0),
               ("Subtraction undoes addition. Subtract four, from each side.", "Subtraction undoes addition. Subtract 4 from each side.", "l1", 1.0),
               ("Seven minus four is three. So, x equals three!", "7 − 4 = 3. So, x = 3!", "ans", 1.0)]),
    ("ex2", [("Example two. Solve eight equals x, plus three.", "Example 2. Solve 8 = x + 3.", None, 1.0),
             ("Subtract three from each side. Five equals x.", "Subtract 3 from each side: 5 = x.", "l1", 1.0),
             ("Check it. Five plus three is eight. It's true!", "Check: 5 + 3 = 8. True!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Solve x plus nine, equals fourteen.", "Your turn! Solve x + 9 = 14.", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it twenty three? Nope! Don't add nine. Subtract it.", "Is it 23? No! Don't add 9. Subtract it.", "wrong", 1.02),
                ("The answer is five! Fourteen minus nine is five.", "It's 5! 14 − 9 = 5.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 6-2 · One-Step Addition Equations"
TITLE = ("Module 6 · Lesson 6-2", "One-Step Addition Equations")
TURN = {"q1": "Solve", "q2": "x + 9 = 14", "opts": [("A", "23"), ("B", "5"), ("C", "14")], "wrong": "A", "right": "B", "note": "14 − 9 = 5"}

from vwork import *
WORK = {
    "write": {"head": "Write an Equation", "prob": ["U.S.: 23 more medals than Australia", "U.S. total: 33"], "psize": 32, "gap": 62,
              "lines": [("l1", "Let m = Australia's medals", "blue", 36)], "ans": ("ans", "m + 23 = 33"), "asize": 52},
    "solve": {"head": "Undo Addition", "prob": "x + 4 = 7", "psize": 52, "gap": 64,
              "lines": [("l1", "x + 4 − 4 = 7 − 4", "red", 42)], "ans": ("ans", "x = 3"), "asize": 56},
    "ex2": {"head": "Example 2 · Solve and Check", "prob": "8 = x + 3", "psize": 52, "gap": 64,
            "lines": [("l1", "8 − 3 = x + 3 − 3", "red", 40), ("l1", "5 = x", "green", 46)], "ans": ("ans", "Check: 5 + 3 = 8"), "asize": 42},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can write and solve addition equations by subtracting the same number from each side.",
    "words": [["Equation", "المعادلة", "A math sentence with an = sign."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: + and −."],
              ["Subtraction Property of Equality", "خاصية الطرح للمساواة", "Subtract the same number from each side. It stays equal."], ["Define the variable", "تحديد المتغير", "Say what the letter stands for."]],
    "notes": ["Write: words, then define the variable, then the equation.", "Addition equation: x + 4 = 7.",
              "Undo + with −: subtract the same number from EACH side.", "Check: put your answer back in. Is it true?"],
    "quizzes": [
        [{"q": "The U.S. won 23 more swimming medals than Australia. The U.S. won 33. Let m = Australia's medals. Which equation fits?", "o": ["m − 23 = 33", "m + 23 = 33", "23m = 33", "m + 33 = 23"], "a": 1, "why": "Australia's medals plus 23 equals 33: m + 23 = 33.", "p": 342, "ex": [4, "Write an Addition Equation · p. 342"], "t": "write"},
         {"q": "Ruben and Tariq downloaded 245.5 MB in total. Ruben downloaded 132 MB. Which equation finds Tariq's MB, m?", "o": ["132 + m = 245.5", "m − 132 = 245.5", "132m = 245.5", "m + 245.5 = 132"], "a": 0, "why": "Ruben's MB plus Tariq's MB equals the total: 132 + m = 245.5.", "p": 342, "ex": [5, "Example 1 · p. 342"], "t": "write"},
         {"q": "Solve x + 4 = 7.", "o": ["11", "3", "28", "4"], "a": 1, "why": "Subtract 4 from each side: x = 7 − 4 = 3.", "p": 344, "ex": [6, "Undo Addition · p. 344"], "t": "solve"},
         {"q": "Solve 8 = x + 3.", "o": ["11", "24", "5", "3"], "a": 2, "why": "Subtract 3 from each side: 8 − 3 = 5, so x = 5.", "p": 345, "ex": [7, "Example 2 · p. 345"], "t": "ex2"},
         {"q": "Solve 3 3/4 + m = 7 1/2.", "o": ["3 3/4", "4 1/4", "11 1/4", "3 1/4"], "a": 0, "why": "m = 7 1/2 − 3 3/4 = 7 2/4 − 3 3/4 = 3 3/4.", "p": 346, "ex": [8, "Example 3 · p. 346"], "t": "ex2"}],
        [{"q": "Solve 9 = 3 + a.", "o": ["12", "6", "3", "27"], "a": 1, "why": "Subtract 3 from each side: a = 9 − 3 = 6.", "p": 349, "ex": [7, "Example 2 · p. 345"], "t": "ex2"},
         {"q": "Solve 570 = 33 + x.", "o": ["537", "603", "547", "18,810"], "a": 0, "why": "Subtract 33 from each side: x = 570 − 33 = 537.", "p": 346, "ex": [7, "Example 2 · p. 345"], "t": "ex2"},
         {"q": "A gift costs $54.75. Maggie paid $26. Solve 26 + s = 54.75 to find what her sister paid.", "o": ["$80.75", "$28.75", "$26.00", "$38.75"], "a": 1, "why": "s = 54.75 − 26 = $28.75.", "p": 349, "ex": [5, "Example 1 · p. 342"], "t": "solve"},
         {"q": "Solve 18.35 = c + 5.1.", "o": ["23.45", "13.3", "12.25", "13.25"], "a": 3, "why": "c = 18.35 − 5.1 = 13.25. Line up the decimal points.", "p": 349, "ex": [7, "Example 2 · p. 345"], "t": "ex2"},
         {"q": "Test Practice: Solve x + 5.15 = 23.85.", "o": ["29", "18.7", "18.3", "28.7"], "a": 1, "why": "x = 23.85 − 5.15 = 18.70.", "p": 349, "ex": [7, "Example 2 · p. 345"], "t": "ex2"}],
        [{"q": "Abigail has $70. She buys 2 paperbacks at $8.25, 1 hardcover at $19.49 and 1 e-book at $10.99. How much more can she spend?", "o": ["$23.02", "$31.27", "$46.98", "$33.02"], "a": 0, "why": "Spent: 16.50 + 19.49 + 10.99 = 46.98. 46.98 + m = 70, so m = $23.02.", "p": 347, "ex": [9, "Apply · p. 347"], "t": "solve"},
         {"q": "Jeremiah has $35. He buys a collar ($8.99), 2 toys ($5.75 each), 2 biscuits ($1.15 each) and a ball ($3.45). How much more can he spend?", "o": ["$10.06", "$26.24", "$8.76", "$14.51"], "a": 2, "why": "Spent: 8.99 + 11.50 + 2.30 + 3.45 = 26.24. 35 − 26.24 = $8.76.", "p": 350, "ex": [9, "Apply · p. 347"], "t": "solve"},
         {"q": "Jasmine has $30. She buys 5 quarts of ice cream ($3.35 each) and 1 gallon ($6.99). How much more can she spend?", "o": ["$6.26", "$19.66", "$23.74", "$10.34"], "a": 0, "why": "Spent: 16.75 + 6.99 = 23.74. 30 − 23.74 = $6.26.", "p": 350, "ex": [9, "Apply · p. 347"], "t": "solve"},
         {"q": "Find the error. A student solved x + 9 = 14 by adding 9 to each side and got x = 23. What is the correct answer?", "o": ["23", "5", "14", "−5"], "a": 1, "why": "To undo + 9, subtract 9 from each side: x = 14 − 9 = 5.", "p": 350, "ex": [6, "Undo Addition · p. 344"], "t": "turn"},
         {"q": "Miguel has 2 1/2 hours (150 minutes). English takes 45 min, math 28 min and a snack break 15 min. How many minutes are left for his science project?", "o": ["77", "62", "88", "47"], "a": 1, "why": "45 + 28 + 15 + s = 150. 88 + s = 150, so s = 62 minutes.", "p": 348, "ex": [9, "Apply · p. 347"], "t": "solve"}],
    ],
}
