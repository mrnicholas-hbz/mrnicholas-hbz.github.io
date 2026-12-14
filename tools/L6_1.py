"""Lesson 6-1 Use Substitution to Solve One-Step Equations. Book pp. 335–340."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "6-1", "title": "Use Substitution to Solve Equations", "module": 6, "pages": "335–340",
    "ican": ("use substitution to check if a number is a solution of an equation.",
             ["Tell an equation from an expression.", "Substitute values to find the solution.", "Guess, check and revise."], 335),
    "words": [("Equation", "المعادلة", "A math sentence with an equals sign: 3x = 6."),
              ("Solution", "الحل", "The value that makes the equation true."),
              ("Substitute", "يعوض", "Put a number in place of the variable."),
              ("Guess, check, revise", "خمّن وتحقق وعدّل", "Try a value, check it, then try a better one.")], "wpage": 335,
    "slides": [
        {"type": "learn", "title": "Expression or Equation?", "page": 335, "sub": "An equation has an equals sign. It says two things are equal.",
         "note": "Learn: Equations, p. 335.",
         "cards": [("Expression", ["x + 1", "", "no = sign", "no solution"], D_), ("Equation", [("x + 1 = 2", G), "", "has an = sign", "solution: x = 1"], G),
                   ("Solution", ["The value that makes", "the equation TRUE.", "", "1 + 1 = 2  ✓"], B)], "bsize": 26},
        {"type": "example", "title": "Test Each Value", "page": 335, "prompt": "Is 3.4, 4.2 or 4.4 the solution of x + 3.5 = 7.9?",
         "note": "Learn: Solve Equations Using Substitution, p. 335.",
         "work": ["3.4 + 3.5 = 6.9   ✗", "4.2 + 3.5 = 7.7   ✗", ("4.4 + 3.5 = 7.9   ✓", G)], "wsize": 28,
         "steps": ["Put each value in place of x.", "Is the left side equal to 7.9?", "Only 4.4 makes it true."], "answer": "x = 4.4"},
        {"type": "example", "title": "Example 1 · Substitution", "page": 336, "prompt": "Is 3, 4 or 5 the solution of p + 9.7 = 13.7?",
         "note": "Example 1, p. 336: 4.",
         "work": ["3 + 9.7 = 12.7   ✗", ("4 + 9.7 = 13.7   ✓", G), "5 + 9.7 = 14.7   ✗"], "wsize": 30,
         "steps": ["Substitute 3, then 4, then 5.", "Compare with 13.7.", "4 makes the equation true."], "answer": "p = 4"},
        {"type": "example", "title": "Guess, Check and Revise", "page": 336, "prompt": "Solve 4.5x = 135.",
         "note": "Learn, p. 336: x = 30.",
         "work": ["x = 20:  4.5(20) = 90   too small", "x = 25:  4.5(25) = 112.5   too small", ("x = 30:  4.5(30) = 135   ✓", G)], "wsize": 20,
         "steps": ["Guess a reasonable value.", "Check it. Too small? Guess bigger.", "Revise until it is true."], "answer": "x = 30"},
        {"type": "example", "title": "Example 2 · Building a Door", "page": 337, "prompt": "A door is 36 inches wide. Each plank is 4 1/2 inches. Solve 4 1/2 p = 36.",
         "note": "Example 2, p. 337: 8 planks.",
         "work": ["p = 6:  4 1/2 × 6 = 27   too small", "p = 7:  4 1/2 × 7 = 31 1/2   too small", ("p = 8:  4 1/2 × 8 = 36   ✓", G)], "wsize": 20,
         "steps": ["Guess 6 planks.", "27 is less than 36. Try more planks.", "8 planks make 36 inches."], "answer": "8 planks"},
        {"type": "example", "title": "Check · Broccoli", "page": 338, "prompt": "Students ate 100 pounds of broccoli. That is 6 1/4 times last year. Solve 6 1/4 b = 100.",
         "note": "Check, p. 338: 16 pounds.",
         "work": ["b = 10:  6 1/4 × 10 = 62 1/2", "b = 15:  6 1/4 × 15 = 93 3/4", ("b = 16:  6 1/4 × 16 = 100   ✓", G)], "wsize": 24,
         "steps": ["Guess b = 10: too small.", "b = 15: still too small.", "b = 16 is the solution."], "answer": "16 pounds"},
    ],
    "keynotes": [("Equation:", " has an = sign. Expression: no = sign.", D_), ("Solution:", " the value that makes the equation true.", G),
                 ("Substitute:", " put the value in, then check both sides.", B), ("Guess, check, revise:", " too small? guess bigger. Too big? guess smaller.", T_)], "kpage": 335,
    "check": {"page": 336, "note": "Check and Test Practice, pp. 336–340.",
              "qs": ["Is 1, 2 or 3 the solution of m + 4/5 = 2 4/5?", "Which value makes x + 9 = 17 true: 7, 8, 9 or 26?"],
              "ans": [("2 + 4/5 = 2 4/5  ✓", "m = 2"), ("8 + 9 = 17  ✓", "x = 8")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome to module six!", "Hey everyone! Welcome to Module 6!", "wave", 1.08),
               ("Today is lesson six one. Solving equations with substitution. Let's go!", "Today: Lesson 6-1. Use Substitution to Solve Equations. Let's go!", None, 1.04)]),
    ("test", [("An equation has an equals sign. The solution is the number that makes it true.", "An equation has an = sign. The solution makes it true.", None, 1.0),
              ("Is three point four the solution of x plus three point five, equals seven point nine? That's six point nine. No.", "Try 3.4: 3.4 + 3.5 = 6.9. No.", "l1", 0.98),
              ("Try four point two. That's seven point seven. No.", "Try 4.2: 7.7. No.", "l2", 1.0),
              ("Try four point four. Seven point nine. Yes! That's the solution.", "Try 4.4: 7.9. Yes! That's the solution.", "ans", 1.0)]),
    ("gcr", [("You can also guess, check, and revise. Solve four point five x, equals one hundred thirty five.", "Guess, check and revise: 4.5x = 135.", None, 0.98),
             ("Guess twenty. Four point five times twenty is ninety. Too small!", "Guess 20: 4.5 × 20 = 90. Too small!", "l1", 1.0),
             ("Try thirty. Four point five times thirty is one hundred thirty five. Yes!", "Try 30: 4.5 × 30 = 135. Yes!", "ans", 1.0)]),
    ("turn", [("Okay, your turn! Which number solves x plus nine, equals seventeen?", "Your turn! Which number solves x + 9 = 17?", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it nine? Nope! Nine plus nine is eighteen.", "Is it 9? No! 9 + 9 = 18.", "wrong", 1.02),
                ("The answer is eight! Eight plus nine is seventeen.", "It's 8! 8 + 9 = 17.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 6-1 · Use Substitution to Solve Equations"
TITLE = ("Module 6 · Lesson 6-1", "Solve Equations by Substitution")
TURN = {"q1": "Which number solves", "q2": "x + 9 = 17?", "opts": [("A", "7"), ("B", "8"), ("C", "9")], "wrong": "C", "right": "B", "note": "8 + 9 = 17"}

from vwork import *
WORK = {
    "test": {"head": "Test Each Value", "prob": "x + 3.5 = 7.9", "psize": 46, "gap": 62,
             "lines": [("l1", "x = 3.4:   3.4 + 3.5 = 6.9   no", "red", 34), ("l2", "x = 4.2:   4.2 + 3.5 = 7.7   no", "red", 34)],
             "ans": ("ans", "x = 4.4:   7.9 = 7.9   yes!"), "asize": 38},
    "gcr": {"head": "Guess, Check, Revise", "prob": "4.5x = 135", "psize": 46, "gap": 62,
            "lines": [("l1", "x = 20:   4.5 × 20 = 90   too small", "red", 32)], "ans": ("ans", "x = 30:   135 = 135"), "asize": 40},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can use substitution to check if a number is a solution of an equation.",
    "words": [["Equation", "المعادلة", "A math sentence with an equals sign: 3x = 6."], ["Solution", "الحل", "The value that makes the equation true."],
              ["Substitute", "يعوض", "Put a number in place of the variable."], ["Guess, check, revise", "خمّن وتحقق وعدّل", "Try a value, check it, then try a better one."]],
    "notes": ["An equation has an = sign. An expression does not.", "The solution is the value that makes the equation true.",
              "Substitute each value and check if both sides are equal.", "Guess, check, revise: too small? Guess bigger. Too big? Guess smaller."],
    "quizzes": [
        [{"q": "Which value is the solution of x + 3.5 = 7.9?", "o": ["3.4", "4.2", "4.4"], "a": 2, "why": "4.4 + 3.5 = 7.9. The others give 6.9 and 7.7.", "p": 335, "ex": [5, "Test Each Value · p. 335"], "t": "test"},
         {"q": "Is 3, 4 or 5 the solution of p + 9.7 = 13.7?", "o": ["3", "4", "5"], "a": 1, "why": "4 + 9.7 = 13.7. 3 gives 12.7 and 5 gives 14.7.", "p": 336, "ex": [6, "Example 1 · p. 336"], "t": "test"},
         {"q": "Which value is the solution of m + 4/5 = 2 4/5?", "o": ["2", "1", "3"], "a": 0, "why": "2 + 4/5 = 2 4/5.", "p": 336, "ex": [6, "Example 1 · p. 336"], "t": "test"},
         {"q": "Solve 4.5x = 135. You know 4.5(20) = 90 is too small. What is x?", "o": ["25", "30", "35", "40"], "a": 1, "why": "4.5 × 30 = 135. (4.5 × 25 = 112.5 is still too small.)", "p": 336, "ex": [7, "Guess, Check and Revise · p. 336"], "t": "gcr"},
         {"q": "A door is 36 inches wide. Each plank is 4 1/2 inches wide. Solve 4 1/2 p = 36 to find the number of planks.", "o": ["6", "7", "8", "9"], "a": 2, "why": "4 1/2 × 8 = 36. (6 planks = 27 and 7 planks = 31 1/2 are too small.)", "p": 337, "ex": [8, "Example 2 · p. 337"], "t": "gcr"}],
        [{"q": "Which value is the solution of x + 5.6 = 11.6: 5, 6 or 7?", "o": ["5", "6", "7"], "a": 1, "why": "6 + 5.6 = 11.6.", "p": 339, "ex": [6, "Example 1 · p. 336"], "t": "test"},
         {"q": "Which value is the solution of b − 9.7 = 13.3: 23, 24 or 25?", "o": ["23", "24", "25"], "a": 0, "why": "23 − 9.7 = 13.3.", "p": 339, "ex": [6, "Example 1 · p. 336"], "t": "test"},
         {"q": "Which value is the solution of 2.25c = 27: 12, 13 or 14?", "o": ["14", "13", "12"], "a": 2, "why": "2.25 × 12 = 27.", "p": 339, "ex": [7, "Guess, Check and Revise · p. 336"], "t": "gcr"},
         {"q": "Which value is the solution of d ÷ 5.5 = 4: 22, 23 or 24?", "o": ["24", "22", "23"], "a": 1, "why": "22 ÷ 5.5 = 4.", "p": 339, "ex": [7, "Guess, Check and Revise · p. 336"], "t": "gcr"},
         {"q": "Test Practice: Which value makes x + 9 = 17 true?", "o": ["7", "8", "9", "26"], "a": 1, "why": "8 + 9 = 17.", "p": 340, "ex": [6, "Example 1 · p. 336"], "t": "turn"}],
        [{"q": "Each headband needs 16 1/2 inches of elastic. Brinley has 132 inches. Solve 16 1/2 h = 132.", "o": ["6", "7", "8", "9"], "a": 2, "why": "16 1/2 × 8 = 132.", "p": 339, "ex": [8, "Example 2 · p. 337"], "t": "gcr"},
         {"q": "Maddox has $12.25. Each sports drink costs $1.75. Solve 1.75d = 12.25.", "o": ["6", "7", "8", "9"], "a": 1, "why": "1.75 × 7 = 12.25.", "p": 339, "ex": [8, "Example 2 · p. 337"], "t": "gcr"},
         {"q": "A recipe uses 1 1/4 cups of chocolate chips per batch. Manuel has 8 3/4 cups. Solve 1 1/4 b = 8 3/4.", "o": ["7", "5", "6", "8"], "a": 0, "why": "1 1/4 × 7 = 8 3/4.", "p": 339, "ex": [8, "Example 2 · p. 337"], "t": "gcr"},
         {"q": "A student says that in x + 7 = 11, x can be any value. Is the student correct?", "o": ["Yes, x can be anything", "No: only x = 4 makes it true", "No: x = 18"], "a": 1, "why": "4 + 7 = 11. Any other value makes the equation false.", "p": 340, "ex": [4, "Expression or Equation? · p. 335"], "t": "test"},
         {"q": "Which one is an equation, not an expression?", "o": ["x + 1", "3x", "x + 1 = 2", "5 − y"], "a": 2, "why": "An equation has an equals sign: x + 1 = 2.", "p": 340, "ex": [4, "Expression or Equation? · p. 335"], "t": "test"}],
    ],
}
