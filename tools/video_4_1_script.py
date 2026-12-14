"""Lesson 4-1 video script. Each line: (spoken, caption, cue, speed).
Spoken text is written for the ear: short phrases, commas for breaths, numbers as words
where the voice stumbles. Captions use proper math notation."""
TITLE = ("Module 4 · Lesson 4-1", "Represent Integers")

SCENES = [
    ("title", [
        ("Hey everyone! Welcome back!", "Hey everyone! Welcome back!", "wave", 1.08),
        ("Today, we're starting Module four. Lesson four one, represent integers. Let's go!",
         "Today: Module 4, Lesson 4-1. Represent Integers. Let's go!", None, 1.04),
    ]),
    ("bigidea", [
        ("So, what is an integer? Integers are whole numbers, and their opposites.",
         "What is an integer? Integers are whole numbers and their opposites.", "line", 1.0),
        ("Negative integers are less than zero. They have a minus sign.",
         "Negative integers are less than 0. They have a − sign.", "neg", 1.0),
        ("Positive integers are greater than zero.", "Positive integers are greater than 0.", "pos", 1.0),
        ("And zero? Zero is neither negative, nor positive!", "And 0? Zero is neither negative nor positive!", "zero", 1.0),
    ]),
    ("temps", [
        ("Integers are everywhere in real life.", "Integers are everywhere in real life.", None, 1.02),
        ("In Miami, it was eighty degrees. Nice and warm! That's positive.",
         "In Miami, it was 80°. Nice and warm! That's positive.", "miami", 1.02),
        ("In Caribou, Maine, it was negative ten degrees. So cold!",
         "In Caribou, Maine, it was −10°. So cold!", "caribou", 1.02),
        ("Below zero means negative.", "Below 0 means negative.", None, 0.98),
    ]),
    ("football", [
        ("Example one. A football team has a ten yard loss, in one play.",
         "Example 1. A football team has a 10-yard loss in one play.", None, 1.0),
        ("Loss means negative. So, the integer is negative ten.",
         "Loss means negative. So the integer is −10.", "arrow", 0.98),
        ("What does zero mean here? Zero means no yards gained, and no yards lost.",
         "What does 0 mean? 0 means no yards gained and no yards lost.", "zero", 1.0),
    ]),
    ("valley", [
        ("Here's another one. Death Valley is two hundred eighty two feet, below sea level.",
         "Here's another one. Death Valley is 282 feet below sea level.", None, 1.0),
        ("Below means negative. So, we write negative two hundred eighty two.",
         "Below means negative. So we write −282.", "dot", 0.98),
        ("Here, zero means sea level.", "Here, 0 means sea level.", "sea", 0.98),
    ]),
    ("graph", [
        ("Now, let's graph a set. Negative four, two, and negative one.",
         "Now let's graph the set {−4, 2, −1}.", None, 1.0),
        ("Negative four is four to the left of zero. Dot!", "−4 is 4 to the left of 0. Dot!", "d0", 1.0),
        ("Two is two to the right of zero. Dot!", "2 is 2 to the right of 0. Dot!", "d1", 1.0),
        ("Negative one is one to the left of zero. Dot!", "−1 is 1 to the left of 0. Dot!", "d2", 1.0),
    ]),
    ("turn", [
        ("Okay, your turn! A dolphin is twenty feet below sea level.",
         "Your turn! A dolphin is 20 feet below sea level.", None, 1.02),
        ("What integer shows this? Pause the video, and think!",
         "What integer shows this? Pause the video and think!", "countdown", 1.0),
    ]),
    ("answer", [
        ("Is it twenty? Nope! Twenty would be above sea level.",
         "Is it 20? No! 20 would be above sea level.", "wrong", 1.02),
        ("It's negative twenty! Below sea level means negative.",
         "It's −20! Below sea level means negative.", "right", 1.02),
    ]),
    ("outro", [
        ("Amazing work, everyone!", "Amazing work, everyone!", "cheer", 1.06),
        ("Now, go try the quizzes. See you next time!", "Now try the quizzes. See you next time!", "wave", 1.04),
    ]),
]

TAG = "Lesson 4-1 · Represent Integers"
TURN = {"q1": "A dolphin is 20 feet below sea level.", "q2": "What integer shows this?",
        "opts": [("A", "20"), ("B", "−20"), ("C", "0")], "wrong": "A", "right": "B",
        "note": "Below sea level means negative"}
from scenes_4_1 import SCENE_FN
