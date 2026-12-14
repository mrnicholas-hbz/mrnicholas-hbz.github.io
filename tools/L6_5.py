"""Lesson 6-5 One-Step Division Equations. Book pp. 369–376."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "6-5", "title": "One-Step Division Equations", "module": 6, "pages": "369–376",
    "ican": ("write and solve division equations by multiplying each side by the same number.",
             ["Write a division equation for a story.", "Multiply to undo division.", "Check the solution."], 369),
    "words": [("Division equation", "معادلة قسمة", "An equation like x ÷ 4 = 6 or x/4 = 6."),
              ("Inverse operations", "العمليات العكسية", "Operations that undo each other: ÷ and ×."),
              ("Multiplication Property of Equality", "خاصية الضرب للمساواة", "Multiply each side by the same number. It stays equal."),
              ("Bar diagram", "نموذج الشريط", "A bar split into equal parts.")], "wpage": 369,
    "slides": [
        {"type": "example", "title": "Write a Division Equation", "page": 370, "prompt": "3 students share a pack of stickers. Each student gets 9 stickers. Write an equation.",
         "note": "Learn: Write Division Equations, p. 370.",
         "work": [("total ÷ students = each gets", D_), "", "Let s = total stickers.", ("s ÷ 3 = 9", G)], "wsize": 26,
         "steps": ["Words: total shared by 3 is 9 each.", "Define the variable: s.", "Write: s ÷ 3 = 9."], "answer": "s ÷ 3 = 9"},
        {"type": "example", "title": "Example 1 · Write It", "page": 370, "prompt": "Benji rode his bike for 3 days. He rode an average of 48.5 miles a day. Write an equation.",
         "note": "Example 1, p. 370: b ÷ 3 = 48.5.",
         "work": [("total ÷ days = miles each day", D_), "", "Let b = total distance.", ("b ÷ 3 = 48.5", G)], "wsize": 26,
         "steps": ["The total is shared over 3 days.", "Let b = total miles.", "Write: b ÷ 3 = 48.5."], "answer": "b ÷ 3 = 48.5"},
        {"type": "learn", "title": "Undo Division", "page": 371, "sub": "Multiply EACH side by the same number. The two sides stay equal.",
         "note": "Learn: Solve Division Equations, p. 371 (bar diagram for x/4 = 6).",
         "cards": [("Equation", ["x ÷ 4 = 6", "", "4 equal parts of 6"], D_), ("Multiply each side by 4", ["x ÷ 4 × 4 = 6 × 4"], B), ("Solution", [("x = 24", G), "", "Check: 24 ÷ 4 = 6 ✓"], G)], "bsize": 26},
        {"type": "example", "title": "Example 2 · Solve and Check", "page": 372, "prompt": "Solve x/9 = 13. Check your solution.",
         "note": "Example 2, p. 372: x = 117.",
         "work": ["x/9 = 13", "x/9 × 9 = 13 × 9", ("x = 117", G), "", "Check: 117 ÷ 9 = 13  ✓"], "wsize": 28,
         "steps": ["x is divided by 9.", "Multiply each side by 9.", "Check by substituting 117."], "answer": "x = 117"},
        {"type": "example", "title": "Example 3 · Fractions", "page": 372, "prompt": "Solve c/3 = 2/5.",
         "note": "Example 3, p. 372: c = 1 1/5.",
         "work": ["c/3 = 2/5", "c = 2/5 × 3", "c = 6/5", ("c = 1 1/5", G)], "wsize": 30,
         "steps": ["c is divided by 3.", "Multiply each side by 3.", "6/5 = 1 1/5."], "answer": "c = 1 1/5"},
        {"type": "example", "title": "Apply · Catering", "page": 373, "prompt": "Dario serves 5.5-ounce chicken servings to 12 guests and 5.25-ounce fish servings to 9 guests. Which is more? How much more?",
         "note": "Apply, p. 373: 18.75 ounces more chicken.",
         "work": ["c ÷ 12 = 5.5,  c = 66 oz", "f ÷ 9 = 5.25,  f = 47.25 oz", "", ("66 − 47.25 = 18.75", G)], "wsize": 24,
         "steps": ["Total ÷ guests = one serving.", "Multiply to find each total.", "Subtract to compare."], "answer": "Chicken, 18.75 oz more"},
    ],
    "keynotes": [("Division equation:", " x ÷ 4 = 6, or x/4 = 6.", D_), ("Undo ÷ with ×:", " multiply EACH side by the same number.", B),
                 ("Careful:", " x/3 = 6 means MULTIPLY by 3, so x = 18.", R), ("Check:", " 18 ÷ 3 = 6 ✓", G)], "kpage": 369,
    "check": {"page": 372, "note": "Checks, pp. 371–372.",
              "qs": ["Solve 9 = x/17.", "Sophia has $16.50 for party favors. She spends $2.75 per person. How many people can she invite?"],
              "ans": [("9 × 17 = x", "x = 153"), ("2.75p = 16.50, so p = 16.50 ÷ 2.75", "6 people")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson six five. One step division equations. Let's go!", "Today: Lesson 6-5. One-Step Division Equations. Let's go!", None, 1.04)]),
    ("write", [("Three students share a pack of stickers. Each student gets nine.", "3 students share stickers. Each gets 9.", None, 1.0),
               ("Let s be the total stickers. The total, divided by three, equals nine.", "Let s = total. Total ÷ 3 = 9.", "l1", 1.0),
               ("So, s divided by three, equals nine.", "s ÷ 3 = 9", "ans", 1.0)]),
    ("solve", [("Now solve x divided by four, equals six.", "Now solve x ÷ 4 = 6.", None, 1.0),
               ("Multiplication undoes division. Multiply each side by four.", "Multiplication undoes division. Multiply each side by 4.", "l1", 1.0),
               ("Six times four is twenty four. So, x equals twenty four!", "6 × 4 = 24. So, x = 24!", "ans", 1.0)]),
    ("ex2", [("Example two. Solve x divided by nine, equals thirteen.", "Example 2. Solve x/9 = 13.", None, 1.0),
             ("Multiply each side by nine. X equals one hundred seventeen.", "Multiply each side by 9: x = 117.", "l1", 1.0),
             ("Check it. One hundred seventeen divided by nine is thirteen. True!", "Check: 117 ÷ 9 = 13. True!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Solve x divided by three, equals six.", "Your turn! Solve x/3 = 6.", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it two? Nope! Don't divide again. Multiply by three.", "Is it 2? No! Don't divide. Multiply by 3.", "wrong", 1.02),
                ("The answer is eighteen! Six times three is eighteen.", "It's 18! 6 × 3 = 18.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 6-5 · One-Step Division Equations"
TITLE = ("Module 6 · Lesson 6-5", "Division Equations")
TURN = {"q1": "Solve", "q2": "x/3 = 6", "opts": [("A", "2"), ("B", "18"), ("C", "9")], "wrong": "A", "right": "B", "note": "6 × 3 = 18"}

from vwork import *
WORK = {
    "write": {"head": "Write an Equation", "prob": ["3 students share stickers", "Each gets 9"], "psize": 34, "gap": 62,
              "lines": [("l1", "Let s = total stickers", "blue", 36)], "ans": ("ans", "s ÷ 3 = 9"), "asize": 54},
    "solve": {"head": "Undo Division", "prob": "x ÷ 4 = 6", "psize": 52, "gap": 64,
              "lines": [("l1", "x ÷ 4 × 4 = 6 × 4", "blue", 42)], "ans": ("ans", "x = 24"), "asize": 56},
    "ex2": {"head": "Example 2 · Solve and Check", "prob": "x/9 = 13", "psize": 52, "gap": 64,
            "lines": [("l1", "x/9 × 9 = 13 × 9", "blue", 40), ("l1", "x = 117", "green", 46)], "ans": ("ans", "Check: 117 ÷ 9 = 13"), "asize": 40},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can write and solve division equations by multiplying each side by the same number.",
    "words": [["Division equation", "معادلة قسمة", "An equation like x ÷ 4 = 6 or x/4 = 6."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: ÷ and ×."],
              ["Multiplication Property of Equality", "خاصية الضرب للمساواة", "Multiply each side by the same number. It stays equal."], ["Bar diagram", "نموذج الشريط", "A bar split into equal parts."]],
    "notes": ["Division equation: x ÷ 4 = 6, or x/4 = 6.", "Undo ÷ with ×: multiply EACH side by the same number.", "x/3 = 6 means multiply by 3: x = 18, not 2.", "Check: put your answer back in."],
    "quizzes": [
        [{"q": "3 students share a pack of stickers. Each gets 9. Let s = total stickers. Which equation fits?", "o": ["s × 3 = 9", "s ÷ 3 = 9", "s − 3 = 9", "9 ÷ s = 3"], "a": 1, "why": "The total divided by 3 students is 9 each: s ÷ 3 = 9.", "p": 370, "ex": [4, "Write a Division Equation · p. 370"], "t": "write"},
         {"q": "Benji rode for 3 days, an average of 48.5 miles a day. Let b = total distance. Which equation fits?", "o": ["b ÷ 3 = 48.5", "3 ÷ b = 48.5", "b + 3 = 48.5", "b − 48.5 = 3"], "a": 0, "why": "The total divided by 3 days is 48.5 miles a day.", "p": 370, "ex": [5, "Example 1 · p. 370"], "t": "write"},
         {"q": "Solve x ÷ 4 = 6.", "o": ["1.5", "10", "24", "2"], "a": 2, "why": "Multiply each side by 4: x = 6 × 4 = 24.", "p": 371, "ex": [6, "Undo Division · p. 371"], "t": "solve"},
         {"q": "Solve x/9 = 13.", "o": ["117", "4", "22", "1 4/9"], "a": 0, "why": "Multiply each side by 9: x = 13 × 9 = 117.", "p": 372, "ex": [7, "Example 2 · p. 372"], "t": "ex2"},
         {"q": "Solve c/3 = 2/5.", "o": ["2/15", "1 1/5", "5/6", "2 3/5"], "a": 1, "why": "Multiply each side by 3: c = 2/5 × 3 = 6/5 = 1 1/5.", "p": 372, "ex": [8, "Example 3 · p. 372"], "t": "ex2"}],
        [{"q": "Solve 6 = j/8.", "o": ["14", "2", "48", "3/4"], "a": 2, "why": "Multiply each side by 8: j = 6 × 8 = 48.", "p": 375, "ex": [7, "Example 2 · p. 372"], "t": "ex2"},
         {"q": "Solve k/7 = 7.", "o": ["49", "1", "14", "0"], "a": 0, "why": "Multiply each side by 7: k = 49.", "p": 375, "ex": [7, "Example 2 · p. 372"], "t": "solve"},
         {"q": "Solve 9 = x/17.", "o": ["26", "153", "8", "1 8/9"], "a": 1, "why": "Multiply each side by 17: x = 9 × 17 = 153.", "p": 372, "ex": [7, "Example 2 · p. 372"], "t": "ex2"},
         {"q": "Solve k/4 = 2/3.", "o": ["1/6", "8/12", "2 2/3", "4 2/3"], "a": 2, "why": "Multiply each side by 4: k = 2/3 × 4 = 8/3 = 2 2/3.", "p": 372, "ex": [8, "Example 3 · p. 372"], "t": "ex2"},
         {"q": "Test Practice: Solve x/1.3 = 1.94.", "o": ["2.522", "1.492", "0.64", "3.24"], "a": 0, "why": "Multiply each side by 1.3: x = 1.94 × 1.3 = 2.522.", "p": 375, "ex": [7, "Example 2 · p. 372"], "t": "ex2"}],
        [{"q": "Dario serves 5.5-ounce chicken servings to 12 guests and 5.25-ounce fish servings to 9 guests. Which did he serve more of, and how much more?", "o": ["Fish, 18.75 oz more", "Chicken, 18.75 oz more", "Chicken, 0.25 oz more", "Chicken, 3 oz more"], "a": 1, "why": "Chicken: 5.5 × 12 = 66 oz. Fish: 5.25 × 9 = 47.25 oz. 66 − 47.25 = 18.75 oz.", "p": 373, "ex": [9, "Apply · p. 373"], "t": "solve"},
         {"q": "Marcel uses three 4.5-foot pine boards and four 3.25-foot oak boards. Which is longer in total, and by how much?", "o": ["Oak, 0.5 ft more", "Pine, 1.25 ft more", "Pine, 0.5 ft more", "They are the same"], "a": 2, "why": "Pine: 3 × 4.5 = 13.5 ft. Oak: 4 × 3.25 = 13 ft. Pine is 0.5 ft longer.", "p": 374, "ex": [9, "Apply · p. 373"], "t": "solve"},
         {"q": "50 bags of crackers (2.25 oz each) and 65 bags of pretzels (3.5 oz each) were sold. What is the difference in total ounces?", "o": ["115 oz", "112.5 oz", "227.5 oz", "1.25 oz"], "a": 0, "why": "Crackers: 50 × 2.25 = 112.5 oz. Pretzels: 65 × 3.5 = 227.5 oz. 227.5 − 112.5 = 115 oz.", "p": 376, "ex": [9, "Apply · p. 373"], "t": "solve"},
         {"q": "The ocean is 40 miles from Shawna's house. That is one fifth of the distance to the mountains, m. Solve m/5 = 40.", "o": ["8 miles", "45 miles", "200 miles", "35 miles"], "a": 2, "why": "Multiply each side by 5: m = 40 × 5 = 200 miles.", "p": 376, "ex": [7, "Example 2 · p. 372"], "t": "ex2"},
         {"q": "Find the error. A student solved x/3 = 6 by dividing each side by 3 and got x = 2. What is the correct answer?", "o": ["2", "9", "3", "18"], "a": 3, "why": "To undo ÷ 3, multiply each side by 3: x = 6 × 3 = 18.", "p": 376, "ex": [6, "Undo Division · p. 371"], "t": "turn"}],
    ],
}
