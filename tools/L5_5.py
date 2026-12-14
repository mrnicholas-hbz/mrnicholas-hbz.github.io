"""Lesson 5-5 Factors and Multiples. Book pp. 295–304."""
G, R, B, T_, D_ = "2E7D32", "C62828", "1E6FB8", "A55F34", "8A4E2B"

DECK = {
    "id": "5-5", "title": "Factors and Multiples", "module": 5, "pages": "295–304",
    "ican": ("find the greatest common factor and the least common multiple of two whole numbers.",
             ["List factors and find the GCF.", "List multiples and find the LCM.", "Choose GCF or LCM in a word problem."], 295),
    "words": [("Factor", "العامل", "A number that divides another with no remainder."),
              ("Multiple", "المضاعف", "The answer when you multiply by 1, 2, 3 …"),
              ("Common factor", "عامل مشترك", "A factor of both numbers."),
              ("GCF", "القاسم المشترك الأكبر", "Greatest common factor: the biggest common factor."),
              ("LCM", "المضاعف المشترك الأصغر", "Least common multiple: the smallest common multiple.")], "wpage": 295,
    "slides": [
        {"type": "learn", "title": "Greatest Common Factor (GCF)", "page": 295, "sub": "List the factors. Find the ones they share. Pick the greatest.",
         "note": "Learn: Greatest Common Factor, p. 295 (9, 15 and 18).",
         "cards": [("Factors", ["9:  1, 3, 9", "15:  1, 3, 5, 15", "18:  1, 2, 3, 6, 9, 18"], D_),
                   ("Common factors", [("1 and 3", B)], B), ("GCF", [("3", G)], G)], "bsize": 26},
        {"type": "example", "title": "Example 1 · GCF from a List", "page": 296, "prompt": "Find the GCF of 12 and 28.",
         "note": "Example 1, p. 296: 4.",
         "work": ["12:  1, 2, 3, 4, 6, 12", "28:  1, 2, 4, 7, 14, 28", "", ("common: 1, 2, 4", B), ("GCF = 4", G)], "wsize": 26,
         "steps": ["List the factors of each number.", "Circle the common factors.", "Pick the greatest one."], "answer": "GCF = 4"},
        {"type": "example", "title": "Example 2 · Factor Trees", "page": 297, "prompt": "Use prime factors to find the GCF of 52 and 78.",
         "note": "Example 2, pp. 297–298: 26.",
         "work": ["52 = 2 × 2 × 13", "78 = 2 × 3 × 13", "", ("common primes: 2 and 13", B), ("GCF = 2 × 13 = 26", G)], "wsize": 26,
         "steps": ["Break each number into primes.", "Find the primes they share.", "Multiply the shared primes."], "answer": "GCF = 26"},
        {"type": "learn", "title": "Least Common Multiple (LCM)", "page": 299, "sub": "List the multiples. Find the ones they share. Pick the least.",
         "note": "Learn: Least Common Multiple, p. 299 (4 and 6).",
         "cards": [("Multiples", ["4:  4, 8, 12, 16, 20, 24 …", "6:  6, 12, 18, 24, 30 …"], D_),
                   ("Common multiples", [("12, 24 …", B)], B), ("LCM", [("12", G)], G)], "bsize": 24},
        {"type": "example", "title": "Example 3 · Same Week Again", "page": 299, "prompt": "Ernesto has class every 8 weeks. Kamala has class every 6 weeks. When are they in the same week again?",
         "note": "Example 3, pp. 299–300: 24 weeks.",
         "work": ["8:  8, 16, 24, 32, 40, 48", "6:  6, 12, 18, 24, 30, 36", "", ("LCM = 24", G)], "wsize": 26,
         "steps": ["\"Same time again\" means LCM.", "List the multiples of 8 and 6.", "The first common one is 24."], "answer": "in 24 weeks"},
        {"type": "example", "title": "Apply · Combo Packs", "page": 301, "prompt": "48 pencils and 36 notepads go into bags. Same in every bag, nothing left. Most bags possible. $4 a bag. How much money?",
         "note": "Apply, p. 301: 12 bags × $4 = $48.",
         "work": ["\"most bags, equal groups\"", "means GCF", "", "GCF of 48 and 36 = 12", ("12 bags × $4 = $48", G)], "wsize": 24,
         "steps": ["Equal groups, nothing left: GCF.", "GCF of 48 and 36 is 12 bags.", "12 × $4 = $48."], "answer": "$48"},
    ],
    "keynotes": [("GCF:", " the greatest factor two numbers share.", G), ("LCM:", " the least multiple two numbers share.", B),
                 ("Split into equal groups?", " Use the GCF.", R), ("Happens at the same time again?", " Use the LCM.", T_),
                 ("Check:", " the GCF is never bigger than the numbers. The LCM is never smaller.", D_)], "kpage": 295,
    "check": {"page": 296, "note": "Checks, pp. 296–300.",
              "qs": ["Find the GCF of 45 and 75.", "Tamika visits the zoo every 10th week and the pet rescue every 12th week. When does she visit both in the same week again?"],
              "ans": [("45 = 3 × 3 × 5,  75 = 3 × 5 × 5.  Shared: 3 × 5", "GCF = 15"), ("10: 10, 20, 30, 40, 50, 60.  12: 12, 24, 36, 48, 60", "in 60 weeks")]},
}

SCENES = [
    ("title", [("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
               ("Today is lesson five five. Factors and multiples. Let's go!", "Today: Lesson 5-5. Factors and Multiples. Let's go!", None, 1.04)]),
    ("gcf", [("Example one. Find the greatest common factor of twelve and twenty eight.", "Example 1. Find the GCF of 12 and 28.", None, 1.0),
             ("List the factors of each number.", "List the factors of each number.", "l1", 1.0),
             ("They share one, two, and four.", "Common factors: 1, 2 and 4.", "l2", 1.0),
             ("The greatest one is four. So, the G C F is four!", "The greatest is 4. GCF = 4!", "ans", 1.0)]),
    ("lcm", [("Example three. Ernesto has class every eight weeks. Kamala, every six weeks.", "Example 3. Ernesto: every 8 weeks. Kamala: every 6 weeks.", None, 1.0),
             ("When are they together again? That's the least common multiple.", "Together again? Use the LCM.", "l1", 1.0),
             ("Count by eights, and by sixes. The first number in both lists is twenty four.", "Count by 8s and 6s. The first match is 24.", "l2", 1.0),
             ("So, in twenty four weeks!", "In 24 weeks!", "ans", 1.0)]),
    ("which", [("Here's a tip. Splitting things into equal groups? Use the G C F.", "Tip: equal groups? Use the GCF.", "l1", 1.0),
               ("Something happens at the same time again? Use the L C M.", "Same time again? Use the LCM.", "l2", 1.0)]),
    ("turn", [("Okay, your turn! What is the least common multiple of four and ten?", "Your turn! What is the LCM of 4 and 10?", None, 1.02),
              ("Pause the video, and think!", "Pause the video and think!", "countdown", 1.0)]),
    ("answer", [("Is it two? Nope! Two is the greatest common factor.", "Is it 2? No! 2 is the GCF.", "wrong", 1.02),
                ("The answer is twenty! Twenty is a multiple of four, and of ten.", "It's 20! 20 is a multiple of 4 and of 10.", "right", 1.02)]),
    ("outro", [("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
               ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04)]),
]
TAG = "Lesson 5-5 · Factors and Multiples"
TITLE = ("Module 5 · Lesson 5-5", "Factors and Multiples")
TURN = {"q1": "What is the LCM of", "q2": "4 and 10?", "opts": [("A", "2"), ("B", "20"), ("C", "40")], "wrong": "A", "right": "B", "note": "4, 8, 12, 16, 20 and 10, 20"}

from vwork import *
WORK = {
    "gcf": {"head": "Example 1 · GCF", "prob": "GCF of 12 and 28", "psize": 40, "gap": 56,
            "lines": [("l1", "12:  1, 2, 3, 4, 6, 12", "ink", 34), ("l1", "28:  1, 2, 4, 7, 14, 28", "ink", 34), ("l2", "common: 1, 2, 4", "blue", 34)],
            "ans": ("ans", "GCF = 4"), "asize": 48},
    "lcm": {"head": "Example 3 · LCM", "prob": ["Ernesto: every 8 weeks", "Kamala: every 6 weeks"], "psize": 32, "gap": 56,
            "lines": [("l2", "8:  8, 16, 24, 32, 40", "ink", 34), ("l2", "6:  6, 12, 18, 24, 30", "ink", 34)],
            "ans": ("ans", "LCM = 24 weeks"), "asize": 46},
    "which": {"head": "GCF or LCM?", "prob": [], "y0": 270, "gap": 90,
              "lines": [("l1", "Equal groups?  Use the GCF", "green", 42), ("l2", "Same time again?  Use the LCM", "blue", 42)]},
}
SCENE_FN = make(WORK)

DATA = {
    "ican": "I can find the greatest common factor and the least common multiple of two whole numbers.",
    "words": [["Factor", "العامل", "A number that divides another with no remainder."], ["Multiple", "المضاعف", "The answer when you multiply by 1, 2, 3 …"],
              ["Common factor", "عامل مشترك", "A factor of both numbers."], ["GCF", "القاسم المشترك الأكبر", "Greatest common factor: the biggest common factor."],
              ["LCM", "المضاعف المشترك الأصغر", "Least common multiple: the smallest common multiple."]],
    "notes": ["GCF: list the factors, find the common ones, pick the greatest.", "LCM: list the multiples, find the common ones, pick the least.",
              "Split into equal groups? Use the GCF.", "Happens at the same time again? Use the LCM."],
    "quizzes": [
        [{"q": "What is the GCF of 12 and 28?", "o": ["2", "4", "84", "1"], "a": 1, "why": "12: 1, 2, 3, 4, 6, 12. 28: 1, 2, 4, 7, 14, 28. Common: 1, 2, 4. GCF = 4.", "p": 296, "ex": [5, "Example 1 · p. 296"], "t": "gcf"},
         {"q": "What is the GCF of 9 and 20?", "o": ["1", "3", "180", "9"], "a": 0, "why": "9: 1, 3, 9. 20: 1, 2, 4, 5, 10, 20. The only common factor is 1.", "p": 296, "ex": [5, "Example 1 · p. 296"], "t": "gcf"},
         {"q": "What is the GCF of 52 and 78?", "o": ["2", "13", "26", "4"], "a": 2, "why": "52 = 2 × 2 × 13 and 78 = 2 × 3 × 13. Shared: 2 × 13 = 26.", "p": 298, "ex": [6, "Example 2 · p. 297"], "t": "gcf"},
         {"q": "Ernesto has class every 8 weeks. Kamala has class every 6 weeks. In how many weeks are they in the same week again?", "o": ["24 weeks", "14 weeks", "48 weeks", "2 weeks"], "a": 0, "why": "Same time again: LCM. 8, 16, 24 and 6, 12, 18, 24. LCM = 24.", "p": 300, "ex": [8, "Example 3 · p. 299"], "t": "lcm"},
         {"q": "Tamika visits the zoo every 10th week and the pet rescue every 12th week. When does she visit both in the same week again?", "o": ["2 weeks", "120 weeks", "22 weeks", "60 weeks"], "a": 3, "why": "LCM of 10 and 12: 10, 20, 30, 40, 50, 60 and 12, 24, 36, 48, 60. LCM = 60.", "p": 300, "ex": [8, "Example 3 · p. 299"], "t": "lcm"}],
        [{"q": "What is the GCF of 35 and 63?", "o": ["5", "7", "9", "315"], "a": 1, "why": "35 = 5 × 7 and 63 = 9 × 7. GCF = 7.", "p": 303, "ex": [5, "Example 1 · p. 296"], "t": "gcf"},
         {"q": "What is the GCF of 42 and 56?", "o": ["7", "2", "14", "28"], "a": 2, "why": "42 = 2 × 3 × 7 and 56 = 2 × 2 × 2 × 7. Shared: 2 × 7 = 14.", "p": 303, "ex": [6, "Example 2 · p. 297"], "t": "gcf"},
         {"q": "Margot gets a discount every 4th visit and a free product every 10th visit. After how many visits does she get both?", "o": ["40", "20", "14", "2"], "a": 1, "why": "LCM of 4 and 10: 4, 8, 12, 16, 20 and 10, 20. LCM = 20.", "p": 303, "ex": [8, "Example 3 · p. 299"], "t": "lcm"},
         {"q": "Bus A comes every 25 minutes. Bus B comes every 15 minutes. Both are here now. In how many minutes are both here again?", "o": ["75", "5", "40", "375"], "a": 0, "why": "LCM of 25 and 15: 25, 50, 75 and 15, 30, 45, 60, 75. LCM = 75.", "p": 303, "ex": [8, "Example 3 · p. 299"], "t": "lcm"},
         {"q": "Test Practice: What is the greatest common factor of 35 and 28?", "o": ["4", "5", "7", "140"], "a": 2, "why": "35 = 5 × 7 and 28 = 4 × 7. GCF = 7.", "p": 303, "ex": [5, "Example 1 · p. 296"], "t": "gcf"}],
        [{"q": "A store has 48 pencils and 36 notepads. It makes the most bags possible, with the same number of each in every bag. Each bag costs $4. How much money if it sells all the bags?", "o": ["$48", "$12", "$336", "$144"], "a": 0, "why": "Equal groups: GCF of 48 and 36 = 12 bags. 12 × $4 = $48.", "p": 301, "ex": [9, "Apply · p. 301"], "t": "which"},
         {"q": "A gardener plants 27 pansies and 36 daisies in identical rows with none left over. Each row costs $5. What is the cost for the most rows possible?", "o": ["$9", "$45", "$315", "$180"], "a": 1, "why": "GCF of 27 and 36 = 9 rows. 9 × $5 = $45.", "p": 302, "ex": [9, "Apply · p. 301"], "t": "which"},
         {"q": "A baker has 26 chocolate chip and 39 sugar cookies. She makes the most boxes possible with the same cookies in each. Each box costs $5. How much money if she sells all the boxes?", "o": ["$13", "$390", "$65", "$25"], "a": 2, "why": "GCF of 26 and 39 = 13 boxes. 13 × $5 = $65.", "p": 304, "ex": [9, "Apply · p. 301"], "t": "which"},
         {"q": "Notebooks come in packs of 6 for $5. Pencils come in packs of 10 for $2. What is the least she can spend to have the same number of notebooks and pencils?", "o": ["$7", "$31", "$50", "$60"], "a": 1, "why": "LCM of 6 and 10 = 30. 5 packs of notebooks ($25) + 3 packs of pencils ($6) = $31.", "p": 304, "ex": [8, "Example 3 · p. 299"], "t": "lcm"},
         {"q": "True or false? If one number is a multiple of another, the LCM is the smaller number.", "o": ["True", "False: the LCM is the greater number. For 3 and 6, the LCM is 6."], "a": 1, "why": "6 is already a multiple of 3, so the LCM of 3 and 6 is 6, the greater number.", "p": 304, "ex": [7, "Least Common Multiple · p. 299"], "t": "which"}],
    ],
}
