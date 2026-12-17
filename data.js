/* Classes and login codes. Codes are stored only as scrambled fingerprints (no names, no plain codes). */
const CLASSES = [
  { id: "6A", name: "6A General", grade: 6, emoji: "🌴", theme: "Liwa", about: "A historic oasis of desert and date palms", codes: ["866a22fb655f4854", "bc96c05170fda161", "568d991d3431f34d", "8bee51007ebb73fa", "c166752b1edd2379", "2aa68422a0596f56", "262b2941e8704e4b", "076da8339f00d323", "6a2f727fd2a826b9", "a74b2065f4169998", "a84ea8df179762cc", "5683589d88637d23", "92158a6630d44ab4", "7c29122153e5a36f", "3851610cdd171ed8", "c60eddf22eec0ad7", "380daaa1a34002ac", "a60cbe38ad6a5c13", "c59b1906e64ef61e", "508424d2d8cd94e9", "041bb5f59b839873", "aa7729479c62843c", "fb72dbddcf078097", "20acf9d6348cb9fb"] }
];
/* Live tracker: the Google Apps Script web app URL from Mr. Ramsey's private Google Sheet. Empty = tracking off. */
const TRACKER_URL = "https://script.google.com/macros/s/AKfycbwtCfRbVkEng_2jAw_xrfl0SpaXgCaU2rkBJu8XK9-3B8f2AihY6W_Y1nAfmPxWcpRnBA/exec";

/* Grade 6 Math — lesson data. To publish a new lesson: fill its entry and set published: true.
   Quiz levels: 0 Warm-Up (green, the book's worked examples), 1 Test Ready (yellow, the book's Practice = test style),
   2 Boss Level (red, the book's Apply). Warm-Up + Test Ready unlock the next lesson; Boss Level is optional (trophy).
   Each question: q, o (options: text, or {fig:[lo,hi,[dots]]}), a (answer index), why, p (book page),
   ex: [slide number, label] for "See the example", t: video time for "Watch that part again". */
const MODULES = [
  { n: 4, title: "Integers, Rational Numbers, and the Coordinate Plane", pages: "191–258", open: true },
  { n: 5, title: "Numerical and Algebraic Expressions", pages: "259–332", open: true },
  { n: 6, title: "Equations and Inequalities", pages: "333–394", open: true }
];

/* Term 2 starts Monday 4 Jan 2027 (MoE calendar). Each lesson opens on the Monday of its SSIP week,
   or earlier for a student who finishes the lesson before it. Change TERM_START if the school shifts dates. */
const TERM_START = "2027-01-04";

const LEVELS = [
  { name: "Level 1 · Warm-Up", short: "Warm-Up", color: "green", icon: "🟢", note: "Questions just like the worked examples in the book." },
  { name: "Level 2 · Test Ready", short: "Test Ready", color: "yellow", icon: "🟡", note: "Questions from the book's Practice page. These are like your test!" },
  { name: "Level 3 · Boss Level", short: "Boss Level", color: "red", icon: "🔴", note: "Thinking questions from the book's Apply page. Beat the boss to win the trophy!" }
];

const T41 = { big: 8.7, life: 24.5, football: 38.6, valley: 52.5, graph: 64.3, turn: 79.4 };
const EX41 = {
  big: [4, "The Big Idea · p. 193"], life: [5, "Integers in Real Life · p. 194"], ex1: [6, "Example 1 · p. 194"],
  dv: [7, "Death Valley Check · p. 195"], rule: [8, "Graph Integers · p. 195"], ex2: [9, "Example 2 · p. 196"]
};

const LESSONS = [
  {
    id: "4-1", module: 4, week: 1, title: "Represent Integers", pages: "193–198", published: true,
    ican: "I can use positive and negative numbers, and 0, to show amounts in real life. I can show them on a number line.",
    video: "assets/4-1/video.mp4", poster: "assets/4-1/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/4-1/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/4-1/Lesson_4-1_Represent_Integers_Slides.pdf",
    words: [
      ["Integer", "عدد صحيح", "Whole numbers and their opposites: … −2, −1, 0, 1, 2 …"],
      ["Positive integer", "عدد صحيح موجب", "An integer greater than 0. Example: 7"],
      ["Negative integer", "عدد صحيح سالب", "An integer less than 0. It has a − sign. Example: −7"],
      ["Number line", "خط الأعداد", "A line that shows numbers in order."],
      ["Sea level", "مستوى سطح البحر", "The height of the sea. We call it 0."]
    ],
    notes: [
      "Negative integers are less than 0. Write them with a − sign.",
      "Positive integers are greater than 0.",
      "Zero is neither negative nor positive.",
      "Below, loss, owe, withdraw → negative. Above, gain, rise, deposit → positive.",
      "To graph an integer, put a dot on the number line. Positive: right of 0 (or above). Negative: left of 0 (or below)."
    ],
    quizzes: [
      [ /* Starter — the book's worked examples and Checks */
        { q: "Which number is neither positive nor negative?", o: ["0", "−1", "1", "10"], a: 0,
          why: "Zero is not less than 0 and not greater than 0. So it is neither.", p: 193, ex: EX41.big, t: T41.big },
        { q: "A football team has a 10-yard loss in one play. Which integer shows this?", o: ["10", "−10", "0", "−1"], a: 1,
          why: "Loss means negative. So the integer is −10.", p: 194, ex: EX41.ex1, t: T41.football },
        { q: "In the football example, what does 0 mean?", o: ["The team lost 10 yards", "The team won", "10 yards gained", "No yards gained and no yards lost"], a: 3,
          why: "0 is the middle: no yards gained and no yards lost.", p: 194, ex: EX41.ex1, t: T41.football },
        { q: "Death Valley is 282 feet below sea level. Which integer shows this?", o: ["282", "−28", "0", "−282"], a: 3,
          why: "Below sea level means negative. So the integer is −282.", p: 195, ex: EX41.dv, t: T41.valley },
        { q: "Which number line shows the set {−4, 2, −1}?", o: [{ fig: [-5, 5, [4, -2, 1]] }, { fig: [-5, 5, [-4, 2, -1]] }, { fig: [-5, 5, [-4, -2, -1]] }, { fig: [-5, 5, [-3, 2, 0]] }], a: 1,
          why: "Look for dots at −4 and −1 (left of 0) and at 2 (right of 0).", p: 196, ex: EX41.ex2, t: T41.graph }
      ],
      [ /* Medium — the book's Practice page (test style) */
        { q: "Since his last vet visit, a cat lost 2 ounces. Which integer shows this?", o: ["2", "−2", "0", "−20"], a: 1,
          why: "Lost means negative. So the integer is −2.", p: 197, ex: EX41.ex1, t: T41.football },
        { q: "Abigail withdrew $15 from her bank account. Which integer shows this?", o: ["15", "−15", "0", "−5"], a: 1,
          why: "Withdraw means money goes out. That is negative: −15.", p: 197, ex: EX41.life, t: T41.life },
        { q: "In January, the snowfall was 3 inches above average. What does 0 mean here?", o: ["No snow", "3 inches", "The average snowfall", "The coldest day"], a: 2,
          why: "Above average is +3, so 0 is the average snowfall.", p: 197, ex: EX41.dv, t: T41.valley },
        { q: "Which set is graphed on this number line?", fig: [-5, 5, [-2, 0, 4]], o: ["{2, 0, −4}", "{−2, 0, 4}", "{−2, 4}", "{2, 0, 4}"], a: 1,
          why: "The dots are at −2, 0 and 4.", p: 197, ex: EX41.ex2, t: T41.graph },
        { q: "Test Practice: Salton City, California is 38 meters below sea level. What is a possible elevation for Salton City?", o: ["380 m", "38 m", "0 m", "−38 m"], a: 3,
          why: "Below sea level means negative: −38 m.", p: 197, ex: EX41.dv, t: T41.valley }
      ],
      [ /* Challenging — the book's Apply page */
        { q: "Beaker A is −4°C. Beaker B is 2°C. Which beaker is closer to 0°C?", fig: [-5, 5, [-4, 2]], o: ["Beaker A", "Beaker B", "They are the same", "Neither"], a: 1,
          why: "2 is 2 units from 0. −4 is 4 units from 0. So Beaker B is closer.", p: 198, ex: EX41.rule, t: T41.graph },
        { q: "Sydney owes her mother $5. Her brother owes their mother $7. How much more does her brother owe?", o: ["$12", "$2", "$7", "$5"], a: 1,
          why: "Owing is negative: −5 and −7. They are 2 units apart, so he owes $2 more.", p: 198, ex: EX41.life, t: T41.life },
        { q: "What is the distance between 1 and −3 on a number line?", fig: [-5, 5, [1, -3]], o: ["2", "3", "4", "−4"], a: 2,
          why: "From −3 to 0 is 3 units. From 0 to 1 is 1 unit. 3 + 1 = 4.", p: 198, ex: EX41.rule, t: T41.graph },
        { q: "At midnight it was 0°F. It dropped 4°F by 6 A.M. Then it rose 10°F by noon. What was the temperature at noon?", o: ["14°F", "−4°F", "6°F", "10°F"], a: 2,
          why: "0 down 4 is −4. Then −4 up 10 is 6. So it was 6°F.", p: 198, ex: EX41.big, t: T41.big },
        { q: "Craig has $28. He withdraws $30. Is his balance positive or negative?", o: ["Positive", "Negative", "Zero", "We cannot tell"], a: 1,
          why: "He takes out $2 more than he has. His balance is −2, which is negative.", p: 198, ex: EX41.life, t: T41.life }
      ]
    ]
  },
  {
    id: "4-2", module: 4, week: 1, title: "Opposites and Absolute Value", pages: "199–204", published: true,
    ican: "I can find the opposite of an integer. I can find the absolute value of an integer.",
    video: "assets/4-2/video.mp4", poster: "assets/4-2/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/4-2/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/4-2/Lesson_4-2_Opposites_and_Absolute_Value_Slides.pdf",
    words: [
      ["Opposites", "الأعداد المتعاكسة", "Numbers the same distance from 0, on opposite sides. 2 and −2"],
      ["Absolute value", "القيمة المطلقة", "The distance from a number to 0. |−4| = 4"],
      ["Distance", "المسافة", "How far apart. Distance is never negative."],
      ["Integer", "عدد صحيح", "… −2, −1, 0, 1, 2 …"],
      ["Number line", "خط الأعداد", "A line that shows numbers in order."]
    ],
    notes: [
      "Opposites are the same distance from 0, on opposite sides: 5 and −5.",
      "−(−5) = 5. The opposite of a negative is positive.",
      "The opposite of an opposite is the number itself: −[−(−3)] = −3.",
      "0 is its own opposite.",
      "Absolute value | | is the distance from 0: |−4| = 4 and |4| = 4. It is never negative."
    ],
    quizzes: [
      [
        { q: "What is −(−5)?", o: ["−5", "5", "0", "−10"], a: 1, why: "−5 is 5 units left of 0. Its opposite is 5 units right of 0: 5.", p: 200, ex: [5, "Example 1 · p. 200"], t: 20.5 },
        { q: "Find −(−21).", o: ["−21", "0", "21", "42"], a: 2, why: "The opposite of −21 is 21.", p: 200, ex: [5, "Example 1 · p. 200"], t: 20.5 },
        { q: "A sandcastle is 17 inches tall. The moat is as deep as the castle is tall. Which integer is the depth of the moat?", o: ["17", "−17", "0", "−34"], a: 1, why: "Deep means below 0. The depth is −17, the opposite of 17.", p: 200, ex: [6, "Example 2 · p. 200"], t: 32.0 },
        { q: "Find −[−(−3)].", o: ["3", "−3", "0", "−9"], a: 1, why: "Work from the inside: the opposite of −3 is 3. The opposite of 3 is −3.", p: 201, ex: [7, "Example 3 · p. 201"], t: 20.5 },
        { q: "A cave explorer is at −150 feet. How many feet did she travel?", o: ["−150 feet", "150 feet", "0 feet", "300 feet"], a: 1, why: "Distance is the absolute value: |−150| = 150.", p: 202, ex: [9, "Example 4 · p. 202"], t: 60.4 }
      ],
      [
        { q: "Find the opposite of −3.", fig: [-5, 5, [-3]], o: ["−3", "3", "0", "−6"], a: 1, why: "−3 is 3 units left of 0. Its opposite is 3 units right: 3.", p: 203, ex: [5, "Example 1 · p. 200"], t: 20.5 },
        { q: "Chad's plant is 4 inches tall. The hole is as deep as the plant is tall. Which integer is the bottom of the hole?", o: ["4", "0", "−4", "−8"], a: 2, why: "Deep means below 0: −4. It is the opposite of 4.", p: 203, ex: [6, "Example 2 · p. 200"], t: 32.0 },
        { q: "Find −[−(−7)].", o: ["7", "−7", "0", "−21"], a: 1, why: "The opposite of −7 is 7. The opposite of 7 is −7.", p: 203, ex: [7, "Example 3 · p. 201"], t: 20.5 },
        { q: "A mountain climber went down a cliff. She is at −75 feet. How many feet did she travel?", o: ["−75 feet", "0 feet", "150 feet", "75 feet"], a: 3, why: "Distance is the absolute value: |−75| = 75.", p: 203, ex: [9, "Example 4 · p. 202"], t: 60.4 },
        { q: "Test Practice: Which pair of numbers are opposites?", o: ["−2 and −1", "−4 and 4", "0 and 1", "−7 and −8"], a: 1, why: "−4 and 4 are both 4 units from 0, on opposite sides.", p: 203, ex: [4, "Opposites · p. 199"], t: 7.8 }
      ],
      [
        { q: "Trail elevations: Eastern Point −85 ft to 78 ft. Northern Star −150 ft to 34 ft. Southern Moon −62 ft to 48 ft. Which trail has the least change in elevation?", o: ["Eastern Point", "Northern Star", "Southern Moon", "They are the same"], a: 2, why: "Change = distance below 0 + distance above 0. Eastern: 85 + 78 = 163. Northern: 150 + 34 = 184. Southern: 62 + 48 = 110.", p: 204, ex: [8, "Absolute Value · p. 201"], t: 45.8 },
        { q: "Boston's record temperatures: −30°F to 104°F. Las Vegas: 8°F to 118°F. Which city had the greater change?", o: ["Boston", "Las Vegas", "They are the same", "We cannot tell"], a: 0, why: "Boston: 30 + 104 = 134. Las Vegas: 118 − 8 = 110. Boston changed more.", p: 204, ex: [8, "Absolute Value · p. 201"], t: 45.8 },
        { q: "True or false? The absolute value of a negative integer is always negative.", o: ["True", "False"], a: 1, why: "Absolute value is a distance, so it is never negative. |−6| = 6.", p: 204, ex: [8, "Absolute Value · p. 201"], t: 45.8 },
        { q: "Judith says −|14| = 14. What is −|14|?", o: ["14", "−14", "0", "28"], a: 1, why: "|14| = 14. Then the opposite of 14 is −14. The − sign is outside the | |.", p: 204, ex: [7, "Example 3 · p. 201"], t: 20.5 },
        { q: "Which values make this true?  x > y  and  |x| < |y|", o: ["x = 3, y = 1", "x = 1, y = −3", "x = −3, y = 1", "x = 2, y = −1"], a: 1, why: "1 > −3 is true, and |1| = 1 < |−3| = 3 is true.", p: 204, ex: [8, "Absolute Value · p. 201"], t: 45.8 }
      ]
    ]
  },
  {
    id: "4-3", module: 4, week: 2, title: "Compare and Order Integers", pages: "205–214", published: true,
    ican: "I can compare and order integers. I can write an inequality using a number line.",
    video: "assets/4-3/video.mp4", poster: "assets/4-3/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/4-3/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/4-3/Lesson_4-3_Compare_and_Order_Integers_Slides.pdf",
    words: [
      ["Compare", "قارن", "Find which number is greater or less."],
      ["Order", "رتّب", "Put numbers from least to greatest."],
      ["Inequality", "متباينة", "A statement with > or <.  −3 > −5"],
      ["Greater than  >", "أكبر من", "Farther right on the number line."],
      ["Less than  <", "أصغر من", "Farther left on the number line."],
      ["Absolute value", "القيمة المطلقة", "The distance from 0. |−30| = 30"]
    ],
    notes: [
      "Farther right on a number line = greater.",
      "A positive is always greater than a negative: 2 > −3.",
      "Two negatives: the one closer to 0 is greater: −2 > −3.",
      "To order, graph the numbers and read left to right (least → greatest).",
      "Depth, debt, distance: compare the absolute values. |−30| > |−25|."
    ],
    quizzes: [
      [
        { q: "Which statement is true?", fig: [-5, 5, [2, -3]], o: ["2 < −3", "2 > −3", "−3 > 2", "2 = −3"], a: 1, why: "2 is farther right. A positive is always greater than a negative.", p: 205, ex: [4, "Compare Integers · p. 205"], t: 7.8 },
        { q: "Justin's score is −5. Desiree's score is −3. Which inequality is correct?", o: ["−5 > −3", "−3 > −5", "−3 < −5", "−5 = −3"], a: 1, why: "−3 is farther right on the number line, so −3 > −5. Desiree's score is greater.", p: 206, ex: [5, "Example 1 · p. 206"], t: 24.0 },
        { q: "Andrew is at −38 feet. Tackle Box Canyon is at −83 feet. Which inequality is correct?", o: ["−38 > −83", "−38 < −83", "−83 > −38", "−38 = −83"], a: 0, why: "−38 is closer to 0, so it is farther right: −38 > −83.", p: 206, ex: [5, "Example 1 · p. 206"], t: 24.0 },
        { q: "Order {−8, 3, −1, 0, 6} from least to greatest.", o: ["−1, 0, 3, 6, −8", "−8, −1, 0, 3, 6", "6, 3, 0, −1, −8", "0, −1, 3, 6, −8"], a: 1, why: "Graph the numbers and read left to right: −8, −1, 0, 3, 6.", p: 207, ex: [6, "Order a Set · p. 207"], t: 37.6 },
        { q: "Kaito dove to −25 feet. Ember dove to −30 feet. Who went deeper?", o: ["Kaito", "Ember", "They are the same", "We cannot tell"], a: 1, why: "Depth is the absolute value: |−30| = 30 is more than |−25| = 25.", p: 209, ex: [8, "Order vs Absolute Value · p. 209"], t: 49.5 }
      ],
      [
        { q: "In golf, John's score was −4 and Terry's score was −1. Which inequality is correct?", o: ["−4 > −1", "−1 < −4", "−1 > −4", "−4 = −1"], a: 2, why: "−1 is closer to 0, so it is greater: −1 > −4.", p: 213, ex: [5, "Example 1 · p. 206"], t: 24.0 },
        { q: "Buffalo's record low is −20°F. Chicago's record low is −27°F. Which city has the colder record low?", o: ["Buffalo", "Chicago", "They are the same", "We cannot tell"], a: 1, why: "−27 < −20, so Chicago is colder.", p: 213, ex: [5, "Example 1 · p. 206"], t: 24.0 },
        { q: "Trivia scores: Ace −11, Diana 3, Jace −3, Oneida −7, Nolan 5, Rachel 1. Who has the least score?", o: ["Oneida", "Jace", "Ace", "Rachel"], a: 2, why: "−11 is the farthest left on the number line, so Ace has the least score.", p: 213, ex: [7, "Example 2 · p. 207"], t: 37.6 },
        { q: "Why does a balance less than −$10 mean a debt greater than $10?", o: ["−$15 > −$10", "−$15 < −$10, but |−$15| > |−$10|", "Debt is always positive", "|−$15| < |−$10|"], a: 1, why: "A balance like −$15 is less than −$10, but its absolute value is greater: a $15 debt.", p: 213, ex: [9, "Example 3 · p. 210"], t: 49.5 },
        { q: "Test Practice: Order 9, −8, −2, 4, −9 from least to greatest.", o: ["−2, −8, −9, 4, 9", "−8, −9, −2, 4, 9", "−9, −8, −2, 4, 9", "9, 4, −2, −8, −9"], a: 2, why: "Read left to right on a number line: −9, −8, −2, 4, 9.", p: 213, ex: [6, "Order a Set · p. 207"], t: 37.6 }
      ],
      [
        { q: "Lowest elevations: Egypt −133 m, Argentina −105 m, Morocco −55 m, Libya −47 m. The USA is −86 m. Between which two countries is the USA?", o: ["Argentina and Morocco", "Morocco and Libya", "Egypt and Argentina", "Egypt and Libya"], a: 0, why: "In order: −133, −105, −86, −55, −47. The USA is between Argentina and Morocco.", p: 214, ex: [7, "Example 2 · p. 207"], t: 37.6 },
        { q: "The student most under budget wins. Tyrone $6 under, Casey $2 under, Mike $1 under, Dave even, Luke $4 over, Lily $5 over. What place did Dave finish?", o: ["2nd", "3rd", "4th", "5th"], a: 2, why: "Under budget is best: Tyrone, Casey, Mike, then Dave (0). Dave is 4th.", p: 214, ex: [6, "Order a Set · p. 207"], t: 37.6 },
        { q: "A student says −5 < −4 and |−5| < |−4|. Is the student correct?", o: ["Yes, both are true", "No: |−5| is greater than |−4|", "No: −5 is greater than −4", "No: both are false"], a: 1, why: "−5 < −4 is true. But |−5| = 5 and |−4| = 4, so |−5| > |−4|.", p: 214, ex: [8, "Order vs Absolute Value · p. 209"], t: 49.5 },
        { q: "Suppose y = 2. Which integers for x make |x| < |y| true?", o: ["0, 1, 2", "−1, 0, 1", "−2, −1, 0, 1, 2", "1 only"], a: 1, why: "|y| = 2. The integers closer than 2 units to 0 are −1, 0 and 1.", p: 214, ex: [8, "Order vs Absolute Value · p. 209"], t: 49.5 },
        { q: "Freezing points: Acetone −95°C, Carbon dioxide −78°C, Aniline −6°C, Water 0°C. Nitric acid freezes at −42°C. Between which two is nitric acid?", o: ["Acetone and carbon dioxide", "Carbon dioxide and aniline", "Aniline and water", "Acetone and water"], a: 1, why: "In order: −95, −78, −42, −6, 0. −42 is between carbon dioxide and aniline.", p: 211, ex: [6, "Order a Set · p. 207"], t: 37.6 }
      ]
    ]
  },
  {
    id: "4-4", module: 4, week: 2, title: "Rational Numbers", pages: "215–224", published: true,
    ican: "I can graph, compare and order rational numbers. I can find their absolute value.",
    video: "assets/4-4/video.mp4", poster: "assets/4-4/poster.jpg",
    slides: Array.from({ length: 11 }, (_, i) => `assets/4-4/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/4-4/Lesson_4-4_Rational_Numbers_Slides.pdf",
    words: [
      ["Rational number", "عدد نسبي", "A number you can write as a fraction a/b.  −0.7, 2 3/5"],
      ["Fraction", "كسر", "Part of a whole: 3/4"],
      ["Decimal", "عدد عشري", "A number with a point: 2.6"],
      ["Absolute value", "القيمة المطلقة", "The distance from 0. |−2.5| = 2.5"],
      ["Order", "رتّب", "Put numbers from least to greatest."]
    ],
    notes: [
      "A rational number is any number you can write as a fraction. Integers, fractions and decimals are all rational.",
      "To graph, change fractions to decimals, then put a dot. Label it in its first form.",
      "Absolute value is the distance from 0: |−53.4| = 53.4.",
      "To compare, write both as decimals. Farther right = greater.",
      "To order, write all as decimals, graph, and read left to right."
    ],
    quizzes: [
      [
        { q: "Is −3.77 a rational number?", o: ["Yes. It can be written as a fraction.", "No. It is a decimal.", "No. It is negative.", "No. It is not a whole number."], a: 0, why: "−3.77 = −377/100. Any number you can write as a fraction is rational.", p: 215, ex: [4, "Rational Numbers · p. 215"], t: 7.3 },
        { q: "Write −1/5 as a decimal.", o: ["−0.15", "−1.5", "−0.2", "−0.5"], a: 2, why: "1 ÷ 5 = 0.2, so −1/5 = −0.2.", p: 216, ex: [5, "Example 1 · p. 216"], t: 16.2 },
        { q: "The lowest point in a cave is −53.4 meters. How many meters does a hiker go down?", o: ["−53.4 m", "53.4 m", "0 m", "106.8 m"], a: 1, why: "Distance is the absolute value: |−53.4| = 53.4.", p: 217, ex: [6, "Example 2 · p. 217"], t: 34.3 },
        { q: "Compare −0.51 and −12/25.", o: ["−0.51 > −12/25", "−0.51 < −12/25", "−0.51 = −12/25"], a: 1, why: "−12/25 = −0.48. −0.51 is farther left, so it is less.", p: 219, ex: [7, "Example 3 · p. 219"], t: 45.0 },
        { q: "Order {−2.46, −2 22/25, −2 1/10} from least to greatest.", o: ["−2 1/10, −2.46, −2 22/25", "−2 22/25, −2.46, −2 1/10", "−2.46, −2 22/25, −2 1/10", "−2 22/25, −2 1/10, −2.46"], a: 1, why: "As decimals: −2.88, −2.46, −2.1. Least to greatest: −2.88, −2.46, −2.1.", p: 220, ex: [8, "Example 4 · p. 220"], t: 45.0 }
      ],
      [
        { q: "Mammoth Cave goes down to −124.1 meters. A hiker goes to the bottom. How many meters did the hiker travel?", o: ["−124.1 m", "0 m", "124.1 m", "248.2 m"], a: 2, why: "Distance is the absolute value: |−124.1| = 124.1.", p: 223, ex: [6, "Example 2 · p. 217"], t: 34.3 },
        { q: "A scuba diver is at −80 1/2 feet. How many feet must the diver travel to reach the surface?", o: ["80 1/2 ft", "−80 1/2 ft", "0 ft", "161 ft"], a: 0, why: "The surface is 0. The distance is |−80 1/2| = 80 1/2 feet.", p: 223, ex: [6, "Example 2 · p. 217"], t: 34.3 },
        { q: "Which sign makes this true?  −0.24 ___ −3/16", o: ["<", ">", "="], a: 0, why: "−3/16 = −0.1875. −0.24 is farther left, so −0.24 < −3/16.", p: 223, ex: [7, "Example 3 · p. 219"], t: 45.0 },
        { q: "Which sign makes this true?  −4 4/25 ___ −4.16", o: ["<", ">", "="], a: 2, why: "4/25 = 0.16, so −4 4/25 = −4.16. They are equal.", p: 223, ex: [7, "Example 3 · p. 219"], t: 45.0 },
        { q: "Test Practice: Order −1.75, 2, 1.25, −2, 0 from least to greatest.", o: ["−1.75, −2, 0, 1.25, 2", "−2, −1.75, 0, 1.25, 2", "0, 1.25, −1.75, 2, −2", "2, 1.25, 0, −1.75, −2"], a: 1, why: "−2 is farther left than −1.75. Then 0, 1.25, 2.", p: 223, ex: [8, "Example 4 · p. 220"], t: 45.0 }
      ],
      [
        { q: "Change in rainfall from the average: Week 1 +1/2 in., Week 2 −1.6 in., Week 3 +0.3 in., Week 4 −1 1/2 in. Which week was closest to the average?", o: ["Week 1", "Week 2", "Week 3", "Week 4"], a: 2, why: "Closest to average means closest to 0. The absolute values are 0.5, 1.6, 0.3, 1.5. 0.3 is the least.", p: 222, ex: [6, "Example 2 · p. 217"], t: 34.3 },
        { q: "Change in pumpkin weight from the class record: Ricky +1/5 lb, Debbie −0.18 lb, Suni +3 1/4 oz, Leonora −3 oz. Whose pumpkins broke the record?", o: ["Ricky and Suni", "Debbie and Leonora", "Only Suni", "Only Debbie"], a: 0, why: "Breaking the record means more than the record: a positive change. Ricky and Suni are positive.", p: 221, ex: [7, "Example 3 · p. 219"], t: 45.0 },
        { q: "A student says −2 1/4 < −2.2 and |−2 1/4| < |−2.2|. Is the student correct?", o: ["Yes, both are true", "No: |−2 1/4| is greater than |−2.2|", "No: −2 1/4 is greater than −2.2", "No: both are false"], a: 1, why: "−2.25 < −2.2 is true. But |−2.25| = 2.25 is greater than 2.2.", p: 224, ex: [7, "Example 3 · p. 219"], t: 45.0 },
        { q: "x and y are both less than 0, and x < y. Is −x > −y true?", o: ["Always", "Sometimes", "Never"], a: 0, why: "Try x = −3, y = −1: −x = 3 and −y = 1, and 3 > 1. The opposites swap order every time.", p: 224, ex: [8, "Example 4 · p. 220"], t: 45.0 },
        { q: "Order {−4.25, −4 7/10, −4 3/20} from least to greatest.", o: ["−4.25, −4 7/10, −4 3/20", "−4 3/20, −4.25, −4 7/10", "−4 7/10, −4.25, −4 3/20", "−4 7/10, −4 3/20, −4.25"], a: 2, why: "As decimals: −4.7, −4.25, −4.15. Least to greatest: −4.7, −4.25, −4.15.", p: 223, ex: [8, "Example 4 · p. 220"], t: 45.0 }
      ]
    ]
  },
  {
    id: "4-5", module: 4, week: 2, title: "The Coordinate Plane", pages: "225–236", published: true,
    ican: "I can name and graph points with fractions and decimals on the coordinate plane.",
    video: "assets/4-5/video.mp4", poster: "assets/4-5/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/4-5/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/4-5/Lesson_4-5_The_Coordinate_Plane_Slides.pdf",
    words: [
      ["Coordinate plane", "المستوى الإحداثي", "Two number lines that cross at 0."],
      ["x-axis", "المحور السيني", "The horizontal number line (left and right)."],
      ["y-axis", "المحور الصادي", "The vertical number line (up and down)."],
      ["Origin", "نقطة الأصل", "Where the axes cross: (0, 0)."],
      ["Ordered pair", "زوج مرتب", "(x, y). x first, then y."],
      ["Quadrant", "الربع", "One of the 4 parts: I, II, III, IV."]
    ],
    notes: [
      "Ordered pair (x, y): x first (left/right), then y (up/down).",
      "Quadrant I (+, +), Quadrant II (−, +), Quadrant III (−, −), Quadrant IV (+, −).",
      "x = 0 → on the y-axis. y = 0 → on the x-axis. Points on an axis are in no quadrant.",
      "To graph: start at the origin, move x, then move y, then put a dot."
    ],
    quizzes: [
      [
        { q: "In which quadrant is the point (−3/4, 1 1/2)?", o: ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"], a: 1, why: "x is negative and y is positive: (−, +) is Quadrant II.", p: 226, ex: [5, "Example 1 · p. 226"], t: 21.3 },
        { q: "In which quadrant is the point (−2 1/2, −2 1/2)?", o: ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"], a: 2, why: "Both are negative: (−, −) is Quadrant III.", p: 226, ex: [5, "Example 1 · p. 226"], t: 57.2 },
        { q: "On which axis is the point (0, 2/5)?", o: ["x-axis", "y-axis", "In Quadrant I"], a: 1, why: "x = 0, so you only move up. The point is on the y-axis.", p: 226, ex: [6, "Example 2 · p. 226"], t: 7.4 },
        { q: "On which axis is the point (0.25, 0)?", o: ["x-axis", "y-axis", "In Quadrant I"], a: 0, why: "y = 0, so you only move right. The point is on the x-axis.", p: 226, ex: [6, "Example 2 · p. 226"], t: 7.4 },
        { q: "From the origin, point D is 1 1/2 units right and 1 unit down. What ordered pair names point D?", o: ["(−1, 1 1/2)", "(1 1/2, −1)", "(1 1/2, 1)", "(−1 1/2, −1)"], a: 1, why: "x comes first: right 1 1/2. Then y: down 1. D(1 1/2, −1).", p: 228, ex: [7, "Example 3 · p. 228"], t: 31.5 }
      ],
      [
        { q: "In which quadrant is (−1 1/2, −2 1/4)?", o: ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"], a: 2, why: "(−, −) is Quadrant III.", p: 235, ex: [5, "Example 1 · p. 226"], t: 21.3 },
        { q: "In which quadrant is (5 3/4, −6 1/5)?", o: ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"], a: 3, why: "(+, −) is Quadrant IV.", p: 235, ex: [5, "Example 1 · p. 226"], t: 21.3 },
        { q: "In which quadrant is (−3 1/2, 2 4/5)?", o: ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"], a: 1, why: "(−, +) is Quadrant II.", p: 235, ex: [5, "Example 1 · p. 226"], t: 21.3 },
        { q: "On which axis is the point (−2/3, 0)?", o: ["x-axis", "y-axis", "In Quadrant II"], a: 0, why: "y = 0, so the point is on the x-axis.", p: 235, ex: [6, "Example 2 · p. 226"], t: 7.4 },
        { q: "Test Practice: How do you graph X(−1 1/2, 2) from the origin?", o: ["Right 1 1/2, up 2", "Left 1 1/2, up 2", "Up 1 1/2, left 2", "Left 2, up 1 1/2"], a: 1, why: "x = −1 1/2: move left 1 1/2. y = 2: move up 2.", p: 235, ex: [8, "Example 5 · p. 232"], t: 44.2 }
      ],
      [
        { q: "The library is at (0, −3/4). The dry cleaner is 3 blocks west and 5 blocks north of the library. Where is the dry cleaner?", o: ["(3, 4 1/4)", "(−3, 4 1/4)", "(−3, 5)", "(5, −3 3/4)"], a: 1, why: "West = left: x = 0 − 3 = −3. North = up: y = −3/4 + 5 = 4 1/4.", p: 233, ex: [9, "Apply · p. 233"], t: 44.2 },
        { q: "The post office is at (−1, 1 1/4). The market is 6 blocks east and 2 blocks south of it. Where is the market?", o: ["(5, −3/4)", "(−7, −3/4)", "(5, 3 1/4)", "(−7, 3 1/4)"], a: 0, why: "East = right: −1 + 6 = 5. South = down: 1 1/4 − 2 = −3/4.", p: 234, ex: [9, "Apply · p. 233"], t: 44.2 },
        { q: "The point (a, b) is in Quadrant I. In which quadrant is (a, −b)?", o: ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"], a: 3, why: "a is positive. −b is negative. (+, −) is Quadrant IV.", p: 236, ex: [4, "The Four Quadrants · p. 225"], t: 7.4 },
        { q: "The point (−m, n) is in Quadrant I. What must be true?", o: ["m is positive, n is positive", "m is negative, n is positive", "m is negative, n is negative", "m is positive, n is negative"], a: 1, why: "In Quadrant I, −m is positive, so m is negative. n is positive.", p: 236, ex: [4, "The Four Quadrants · p. 225"], t: 7.4 },
        { q: "True or false? A point can be named by more than one ordered pair.", o: ["True", "False"], a: 1, why: "Each point has exactly one x and one y, so it has only one ordered pair.", p: 236, ex: [7, "Example 3 · p. 228"], t: 31.5 }
      ]
    ]
  },
  {
    id: "4-6", module: 4, week: 3, title: "Graph Reflections of Points", pages: "237–244", published: true,
    ican: "I can reflect a point across the x-axis or the y-axis.",
    video: "assets/4-6/video.mp4", poster: "assets/4-6/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/4-6/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/4-6/Lesson_4-6_Graph_Reflections_of_Points_Slides.pdf",
    words: [
      ["Reflection", "الانعكاس", "A mirror image. You flip a point across a line."],
      ["x-axis", "المحور السيني", "The horizontal number line."],
      ["y-axis", "المحور الصادي", "The vertical number line."],
      ["Opposites", "الأعداد المتعاكسة", "Same distance from 0, different sides: 4 and −4."],
      ["Prime ( ' )", "شرطة", "A' means \"the new A\" after the reflection."]
    ],
    notes: [
      "Reflection: a mirror image across a line.",
      "Across the x-axis: (x, y) becomes (x, −y). y changes sign.",
      "Across the y-axis: (x, y) becomes (−x, y). x changes sign.",
      "Which axis? If x changed sign, the mirror is the y-axis. If y changed sign, the mirror is the x-axis.",
      "Two reflections: do them one at a time, in order."
    ],
    quizzes: [
      [
        { q: "Reflect A(−3 1/2, 2) across the x-axis.", o: ["(3 1/2, 2)", "(−3 1/2, −2)", "(3 1/2, −2)", "(2, −3 1/2)"], a: 1, why: "Across the x-axis, x stays the same and y changes sign: (−3 1/2, −2).", p: 238, ex: [6, "Example 1 · p. 238"], t: 22.8 },
        { q: "Reflect Q(1 1/2, 2 1/4) across the x-axis.", o: ["(1 1/2, −2 1/4)", "(−1 1/2, 2 1/4)", "(−1 1/2, −2 1/4)"], a: 0, why: "x stays 1 1/2. y changes sign: −2 1/4.", p: 238, ex: [6, "Example 1 · p. 238"], t: 22.8 },
        { q: "A fence post is at S(−2, 2). Where is the post that reflects S across the y-axis?", o: ["(−2, −2)", "(2, −2)", "(2, 2)"], a: 2, why: "Across the y-axis, x changes sign and y stays the same: (2, 2).", p: 239, ex: [7, "Example 2 · p. 239"], t: 39.0 },
        { q: "A corner post is at (10.2, −5.3). Reflect it across the y-axis.", o: ["(−10.2, −5.3)", "(10.2, 5.3)", "(−10.2, 5.3)"], a: 0, why: "x changes sign: −10.2. y stays −5.3.", p: 239, ex: [7, "Example 2 · p. 239"], t: 39.0 },
        { q: "M(−2 1/3, −1) is reflected to M'(2 1/3, −1). Which axis is the mirror?", o: ["The x-axis", "The y-axis"], a: 1, why: "x changed sign and y stayed the same, so the mirror is the y-axis.", p: 240, ex: [8, "Example 3 · p. 240"], t: 52.4 }
      ],
      [
        { q: "Reflect B(1 1/4, −1/2) across the x-axis.", o: ["(−1 1/4, −1/2)", "(1 1/4, 1/2)", "(−1 1/4, 1/2)", "(1/2, 1 1/4)"], a: 1, why: "x stays 1 1/4. y changes sign: −1/2 becomes 1/2.", p: 243, ex: [6, "Example 1 · p. 238"], t: 22.8 },
        { q: "Aika puts a garden post at (3.5, 3.5). Reflect it across the y-axis.", o: ["(3.5, −3.5)", "(−3.5, −3.5)", "(−3.5, 3.5)"], a: 2, why: "Across the y-axis, x changes sign: (−3.5, 3.5).", p: 243, ex: [7, "Example 2 · p. 239"], t: 39.0 },
        { q: "C(4, −2) is reflected to C'(−4, −2). Which axis is the mirror?", o: ["The x-axis", "The y-axis"], a: 1, why: "x changed sign (4 to −4). y stayed −2. So the mirror is the y-axis.", p: 243, ex: [8, "Example 3 · p. 240"], t: 52.4 },
        { q: "B(−5 1/4, 3 1/2) is reflected to B'(−5 1/4, −3 1/2). Which axis is the mirror?", o: ["The x-axis", "The y-axis"], a: 0, why: "y changed sign and x stayed the same, so the mirror is the x-axis.", p: 243, ex: [8, "Example 3 · p. 240"], t: 52.4 },
        { q: "Test Practice: Which ordered pair is the reflection of Y(1 3/4, −4) across the x-axis?", o: ["(−4, 1 3/4)", "(1 3/4, −4)", "(1 3/4, 4)", "(−1 3/4, 4)"], a: 2, why: "Across the x-axis, x stays 1 3/4 and y changes sign: (1 3/4, 4).", p: 243, ex: [6, "Example 1 · p. 238"], t: 22.8 }
      ],
      [
        { q: "The dining hall is at D(−4.5, 4.5). The flag pole D' is D reflected across the y-axis. The campfire D'' is D' reflected across the x-axis. Where is the campfire?", o: ["(−4.5, −4.5)", "(4.5, 4.5)", "(4.5, −4.5)", "(−4.5, 4.5)"], a: 2, why: "Across the y-axis: D'(4.5, 4.5). Then across the x-axis: D''(4.5, −4.5).", p: 244, ex: [9, "Apply · p. 241"], t: 22.8 },
        { q: "The swings are at S(2 1/2, −2). S' is S reflected across the x-axis. The lake S'' is S' reflected across the y-axis. Where is the lake?", o: ["(−2 1/2, 2)", "(2 1/2, 2)", "(−2 1/2, −2)", "(2, −2 1/2)"], a: 0, why: "Across the x-axis: S'(2 1/2, 2). Then across the y-axis: S''(−2 1/2, 2).", p: 244, ex: [9, "Apply · p. 241"], t: 39.0 },
        { q: "Find the error. A student reflected Y(1.5, −2) across the x-axis and wrote Y'(−1.5, −2). What is the correct answer?", o: ["(−1.5, 2)", "(1.5, 2)", "(1.5, −2)", "(−1.5, −2)"], a: 1, why: "Across the x-axis, y changes sign, not x. The student changed the wrong coordinate. Y'(1.5, 2).", p: 244, ex: [5, "The Two Rules · p. 237"], t: 22.8 },
        { q: "Always, sometimes or never true? When a point is reflected across the x-axis, the new point has a negative y-coordinate.", o: ["Always", "Sometimes", "Never"], a: 1, why: "Sometimes. (3, 2) becomes (3, −2): negative. But (3, −2) becomes (3, 2): positive.", p: 244, ex: [5, "The Two Rules · p. 237"], t: 22.8 },
        { q: "A point is on the y-axis. It is reflected across the x-axis. What is the x-coordinate of the new point?", o: ["0", "The same as the y-coordinate", "A negative number", "You cannot tell"], a: 0, why: "A point on the y-axis has x = 0. Across the x-axis, x stays the same, so x is still 0.", p: 244, ex: [5, "The Two Rules · p. 237"], t: 22.8 }
      ]
    ]
  },
  {
    id: "4-7", module: 4, week: 3, title: "Absolute Value and Distance", pages: "245–254", published: true,
    ican: "I can find the distance between two points with the same x or the same y.",
    video: "assets/4-7/video.mp4", poster: "assets/4-7/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/4-7/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/4-7/Lesson_4-7_Absolute_Value_and_Distance_Slides.pdf",
    words: [
      ["Distance", "المسافة", "How far apart two points are. Never negative."],
      ["Absolute value", "القيمة المطلقة", "Distance from 0. |−4| = 4"],
      ["Horizontal", "أفقي", "Left and right (same y)."],
      ["Vertical", "رأسي", "Up and down (same x)."],
      ["Quadrant", "الربع", "One of the 4 parts of the coordinate plane."]
    ],
    notes: [
      "Same y: horizontal distance. Use the x-coordinates.",
      "Same x: vertical distance. Use the y-coordinates.",
      "Same quadrant: SUBTRACT the absolute values.",
      "Different quadrants: ADD the absolute values.",
      "Distance is never negative."
    ],
    quizzes: [
      [
        { q: "How far apart are (−4, 2) and (1, 2)?", o: ["3 units", "5 units", "6 units"], a: 1, why: "Same y. Different quadrants, so add: |−4| + |1| = 4 + 1 = 5 units.", p: 246, ex: [4, "Horizontal Distance · p. 246"], t: 8.0 },
        { q: "How far apart are (−5, −4) and (−1, −4)?", o: ["4 units", "6 units", "1 unit"], a: 0, why: "Same y. Same quadrant, so subtract: |−5| − |−1| = 5 − 1 = 4 units.", p: 245, ex: [4, "Horizontal Distance · p. 245"], t: 24.8 },
        { q: "Find the distance between E(−0.75, 1) and F(0.25, 1).", o: ["0.5 unit", "0.25 unit", "1 unit"], a: 2, why: "Different quadrants, so add: 0.75 + 0.25 = 1 unit.", p: 247, ex: [6, "Example 2 · p. 247"], t: 8.0 },
        { q: "Find the distance between D(−1, −1/2) and C(−1, −2).", o: ["2 1/2 units", "1 1/2 units", "1/2 unit"], a: 1, why: "Same x. Both are in Quadrant III, so subtract: 2 − 1/2 = 1 1/2 units.", p: 249, ex: [7, "Example 3 · p. 249"], t: 24.8 },
        { q: "Find the distance between E(0.5, 1.5) and F(0.5, −2).", o: ["3.5 units", "0.5 unit", "2 units"], a: 0, why: "Same x. Different quadrants, so add: 1.5 + 2 = 3.5 units.", p: 250, ex: [8, "Example 4 · p. 250"], t: 41.8 }
      ],
      [
        { q: "Find the distance between X(−2, 3) and Y(−2, 1 1/4).", o: ["4 1/4 units", "1 3/4 units", "2 units"], a: 1, why: "Same x. Same quadrant, so subtract: 3 − 1 1/4 = 1 3/4 units.", p: 253, ex: [7, "Example 3 · p. 249"], t: 24.8 },
        { q: "Find the distance between Y(1, −3/4) and Z(−1, −3/4).", o: ["2 units", "0 units", "1 1/2 units"], a: 0, why: "Same y. Different quadrants, so add: 1 + 1 = 2 units.", p: 253, ex: [6, "Example 2 · p. 247"], t: 8.0 },
        { q: "Find the distance between A(−1, 1.5) and B(−1, −1.5).", o: ["0 units", "1.5 units", "3 units"], a: 2, why: "Same x. Different quadrants, so add: 1.5 + 1.5 = 3 units.", p: 253, ex: [8, "Example 4 · p. 250"], t: 41.8 },
        { q: "Find the distance between C(3.5, −0.25) and D(0.5, −0.25).", o: ["4 units", "3 units", "3.25 units"], a: 1, why: "Same y. Same quadrant, so subtract: 3.5 − 0.5 = 3 units.", p: 253, ex: [4, "Horizontal Distance · p. 245"], t: 24.8 },
        { q: "Test Practice: What is the vertical distance between C(2, −0.8) and D(2, 1.2)?", o: ["0 units", "0.4 unit", "1 unit", "2 units"], a: 3, why: "Different quadrants, so add: 0.8 + 1.2 = 2 units.", p: 253, ex: [8, "Example 4 · p. 250"], t: 41.8 }
      ],
      [
        { q: "Kennedy's house is at (2, −3/4). Maple Avenue Park is at (2, 1 1/2). Oak Woods Park is at (−1/2, −3/4). Which park is closer to her house?", o: ["Maple Avenue Park", "Oak Woods Park", "They are the same distance"], a: 0, why: "Maple: 3/4 + 1 1/2 = 2 1/4. Oak: 2 + 1/2 = 2 1/2. Maple Avenue Park is closer.", p: 254, ex: [9, "Apply · p. 251"], t: 41.8 },
        { q: "The dog park is at (2, 4). James lives at (−1.5, 4). Amber lives at (2, 0.25). Who walks farther to the dog park?", o: ["James", "Amber", "They walk the same distance"], a: 1, why: "James: 1.5 + 2 = 3.5 blocks. Amber: 4 − 0.25 = 3.75 blocks. Amber walks farther.", p: 254, ex: [9, "Apply · p. 251"], t: 8.0 },
        { q: "Fernando lives at (−2 1/2, 2 1/4). Cobblestone Park is at (1 3/4, 2 1/4). Blue Limestone Park is at (−2 1/2, −1 1/2). Which park gives the longer walk?", o: ["Cobblestone Park", "Blue Limestone Park", "They are the same distance"], a: 0, why: "Cobblestone: 2 1/2 + 1 3/4 = 4 1/4. Blue Limestone: 2 1/4 + 1 1/2 = 3 3/4. Cobblestone is longer.", p: 252, ex: [9, "Apply · p. 251"], t: 8.0 },
        { q: "Yara says the vertical distance between two points is −1.5 units. Why is Yara wrong?", o: ["The points must be in the same quadrant", "She should add, not subtract", "Distance is never negative", "Vertical distance uses x"], a: 2, why: "Distance is how far apart the points are. It is never negative. The distance is 1.5 units.", p: 254, ex: [10, "Key Notes · p. 245"], t: 41.8 },
        { q: "Which two points have a vertical distance of 1.5 units?", o: ["(0, 0) and (1.5, 0)", "(2, 1) and (2, −0.5)", "(1, 1) and (1, 2)", "(0, 1.5) and (0, −1.5)"], a: 1, why: "Same x, different quadrants: 1 + 0.5 = 1.5. (0, 0) and (1.5, 0) are 1.5 apart, but that is horizontal.", p: 254, ex: [5, "Vertical Distance · p. 248"], t: 41.8 }
      ]
    ]
  },
  /* TERM2 START (generated by build/write_data.py) */
  {
    id: "5-1", module: 5, week: 4, title: "Powers and Exponents", pages: "261–268", published: true,
    ican: "I can write a product as a power, and write a power as a product.",
    video: "assets/5-1/video.mp4", poster: "assets/5-1/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/5-1/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/5-1/Lesson_5-1_Powers_and_Exponents_Slides.pdf",
    words: [["Base", "الأساس", "The number that is multiplied again and again."], ["Exponent", "الأس", "How many times the base is used as a factor."], ["Power", "القوة", "A number written with an exponent, like 3⁴."], ["Factor", "العامل", "A number that is multiplied."], ["Evaluate", "يحسب القيمة", "Find the value."]],
    notes: ["Power: a base and an exponent, like 3⁴.", "Base: the factor that repeats. Exponent: how many times it is a factor.", "Evaluate: write the power as a product, then multiply. 2³ = 2 × 2 × 2 = 8, not 6!", "Fraction base: use brackets, like (2/5)³."],
    quizzes: [
      [
        {"q": "Write 7 × 7 × 7 × 7 × 7 using an exponent.", "o": ["5⁷", "7⁵", "35", "7 × 5"], "a": 1, "why": "The base 7 is used as a factor 5 times: 7⁵.", "p": 262, "ex": [5, "Example 1 · p. 262"], "t": 19.9},
        {"q": "Write (2/5) × (2/5) × (2/5) using an exponent.", "o": ["(2/5)³", "2/5³", "(3/5)²", "6/15"], "a": 0, "why": "The base 2/5 is used 3 times. Use brackets: (2/5)³.", "p": 262, "ex": [6, "Example 2 · p. 262"], "t": 19.9},
        {"q": "Evaluate 4⁵.", "o": ["20", "625", "1,024", "45"], "a": 2, "why": "4 × 4 × 4 × 4 × 4 = 1,024. It is not 4 × 5.", "p": 263, "ex": [7, "Example 3 · p. 263"], "t": 31.4},
        {"q": "Evaluate (1/3)⁴.", "o": ["4/3", "1/81", "1/12", "4/81"], "a": 1, "why": "1/3 × 1/3 × 1/3 × 1/3 = 1/81.", "p": 264, "ex": [8, "Example 4 · p. 264"], "t": 48.6},
        {"q": "Evaluate (2.5)³.", "o": ["7.5", "6.25", "25.3", "15.625"], "a": 3, "why": "2.5 × 2.5 = 6.25. Then 6.25 × 2.5 = 15.625.", "p": 264, "ex": [8, "Example 4 · p. 264"], "t": 48.6}
      ],
      [
        {"q": "Write 15 × 15 × 15 × 15 using an exponent.", "o": ["4¹⁵", "15⁴", "60", "15 × 4"], "a": 1, "why": "The base 15 is used 4 times: 15⁴.", "p": 267, "ex": [5, "Example 1 · p. 262"], "t": 19.9},
        {"q": "Evaluate 5³.", "o": ["125", "15", "25", "53"], "a": 0, "why": "5 × 5 × 5 = 125.", "p": 267, "ex": [7, "Example 3 · p. 263"], "t": 31.4},
        {"q": "Evaluate 10⁴.", "o": ["40", "1,000", "10,000", "100,000"], "a": 2, "why": "10 × 10 × 10 × 10 = 10,000.", "p": 267, "ex": [7, "Example 3 · p. 263"], "t": 31.4},
        {"q": "Evaluate (0.4)³.", "o": ["1.2", "0.064", "0.64", "0.12"], "a": 1, "why": "0.4 × 0.4 = 0.16. Then 0.16 × 0.4 = 0.064.", "p": 267, "ex": [8, "Example 4 · p. 264"], "t": 48.6},
        {"q": "Test Practice: Which value is equal to 7 × 7 × 7 × 7?", "o": ["28", "2,401", "47", "16,384"], "a": 1, "why": "7 × 7 = 49, 49 × 7 = 343, 343 × 7 = 2,401.", "p": 267, "ex": [7, "Example 3 · p. 263"], "t": 31.4}
      ],
      [
        {"q": "Willa puts 2 cells in a dish. After 2 hours: 2 × 2. After 4 hours: 2 × 2 × 2. After 6 hours: 2⁴. After 8 hours: 2⁵. How many cells after 12 hours?", "o": ["24", "64", "128", "4,096"], "a": 2, "why": "Every 2 hours the exponent goes up by 1. 10 hours: 2⁶. 12 hours: 2⁷ = 128.", "p": 268, "ex": [9, "Apply · p. 265"], "t": 31.4},
        {"q": "Day 1: 4 cells. Day 2: 4 × 4. Day 3: 4 × 4 × 4. How many cells on day 5?", "o": ["1,024", "20", "256", "625"], "a": 0, "why": "Day 5 is 4⁵ = 4 × 4 × 4 × 4 × 4 = 1,024.", "p": 268, "ex": [9, "Apply · p. 265"], "t": 31.4},
        {"q": "Find the error. A student wrote 2³ = 3 × 3 = 9. What is the correct value of 2³?", "o": ["6", "8", "9", "5"], "a": 1, "why": "The base is 2, not 3. 2³ = 2 × 2 × 2 = 8.", "p": 268, "ex": [7, "Example 3 · p. 263"], "t": 65.1},
        {"q": "Which power has a value greater than 500 but less than 1,000?", "o": ["10³", "2⁹", "3⁵", "4⁴"], "a": 1, "why": "2⁹ = 512. 10³ = 1,000 (not less than 1,000), 3⁵ = 243, 4⁴ = 256.", "p": 268, "ex": [7, "Example 3 · p. 263"], "t": 31.4},
        {"q": "Bacteria: 5 hours: 3². 10 hours: 3³. 15 hours: 3⁴. 20 hours: 3⁵. How many bacteria after 30 hours?", "o": ["729", "2,187", "90", "6,561"], "a": 1, "why": "Every 5 hours the exponent goes up by 1. 30 hours: 3⁷ = 2,187.", "p": 265, "ex": [9, "Apply · p. 265"], "t": 31.4}
      ]
    ]
  },
  {
    id: "5-2", module: 5, week: 4, title: "Numerical Expressions", pages: "269–276", published: true,
    ican: "I can write and evaluate a numerical expression using the order of operations.",
    video: "assets/5-2/video.mp4", poster: "assets/5-2/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/5-2/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/5-2/Lesson_5-2_Numerical_Expressions_Slides.pdf",
    words: [["Numerical expression", "عبارة عددية", "Numbers and operations, like 4 + 7 × 2."], ["Evaluate", "يحسب القيمة", "Find the value."], ["Order of operations", "ترتيب العمليات", "The rules for what to do first."], ["Parentheses ( )", "الأقواس", "Grouping symbols. Do inside them first."]],
    notes: ["1. Parentheses ( ) first.", "2. Powers, like 3² = 9.", "3. × and ÷ from left to right.", "4. + and − from left to right.", "Real problems: (number × price) + (number × price) + …"],
    quizzes: [
      [
        {"q": "Evaluate 100 − 3² × (6 + 4) + 2.", "o": ["912", "12", "8", "92"], "a": 1, "why": "6 + 4 = 10. 3² = 9. 9 × 10 = 90. 100 − 90 + 2 = 12.", "p": 270, "ex": [6, "Example 1 · p. 270"], "t": 21.8},
        {"q": "Evaluate 6² − 12 ÷ 3 + (14 − 9) × 2.", "o": ["42", "18", "54", "30"], "a": 0, "why": "14 − 9 = 5. 6² = 36. 12 ÷ 3 = 4 and 5 × 2 = 10. 36 − 4 + 10 = 42.", "p": 269, "ex": [5, "Watch the Order · p. 269"], "t": 7.6},
        {"q": "What do you do first in 4 + 3 × (5 − 1)²?", "o": ["4 + 3", "3 × 5", "5 − 1", "1²"], "a": 2, "why": "Parentheses come first: 5 − 1 = 4.", "p": 269, "ex": [4, "Order of Operations · p. 269"], "t": 7.6},
        {"q": "Lotion costs $5.00, a candle $7.80 and lip balm $2.49. What is the cost of 5 lotions, 2 candles and 4 lip balms?", "o": ["$15.29", "$50.56", "$76.45", "$40.60"], "a": 1, "why": "(5 × 5.00) + (2 × 7.80) + (4 × 2.49) = 25 + 15.60 + 9.96 = $50.56.", "p": 271, "ex": [7, "Example 3 · p. 271"], "t": 40.4},
        {"q": "Tickets: non-members $19.95, members $10.50, students $8. Which expression is the cost of 4 non-member, 2 member and 8 student tickets?", "o": ["4(19.95 + 10.50 + 8)", "(4 × 19.95) + (2 × 10.50) + (8 × 8)", "(2 × 19.95) + (4 × 10.50) + (8 × 8)", "4 + 19.95 + 2 + 10.50 + 8 + 8"], "a": 1, "why": "Multiply the number of each ticket by its price, then add.", "p": 272, "ex": [8, "Check · p. 272"], "t": 40.4}
      ],
      [
        {"q": "Evaluate 64 ÷ (15 − 7) × 2 − 9.", "o": ["−5", "7", "23", "3"], "a": 1, "why": "15 − 7 = 8. 64 ÷ 8 = 8. 8 × 2 = 16. 16 − 9 = 7.", "p": 275, "ex": [6, "Example 1 · p. 270"], "t": 21.8},
        {"q": "Evaluate 13 + (4 ÷ 2) × 5 − 17.", "o": ["6", "58", "−4", "21"], "a": 0, "why": "4 ÷ 2 = 2. 2 × 5 = 10. 13 + 10 − 17 = 6.", "p": 275, "ex": [6, "Example 1 · p. 270"], "t": 21.8},
        {"q": "Bubbles cost $1.49, a beach ball $2.00 and a sand bucket $3.50. What is the cost of 6 bubbles, 2 beach balls and 3 sand buckets?", "o": ["$6.99", "$20.94", "$23.44", "$41.94"], "a": 2, "why": "(6 × 1.49) + (2 × 2.00) + (3 × 3.50) = 8.94 + 4 + 10.50 = $23.44.", "p": 275, "ex": [7, "Example 3 · p. 271"], "t": 40.4},
        {"q": "Roy and 2 friends each buy a hot dog ($3), fries ($2.49) and a drink ($2.50). They have $1 off each drink. What is the total cost?", "o": ["$23.97", "$20.97", "$6.99", "$17.97"], "a": 1, "why": "Each person: 3 + 2.49 + (2.50 − 1) = 6.99. For 3 people: 3 × 6.99 = $20.97.", "p": 275, "ex": [7, "Example 3 · p. 271"], "t": 40.4},
        {"q": "Test Practice: At each class, Alice buys juice for $1.25 and pretzels for $0.85. Which expression shows what she spends at 8 classes?", "o": ["8(1.25)(0.85)", "8(1.25 + 0.85)", "8 + 1.25 + 0.85", "(8 + 1.25) + (8 + 0.85)"], "a": 1, "why": "Each class costs 1.25 + 0.85. For 8 classes: 8(1.25 + 0.85) = $16.80.", "p": 275, "ex": [7, "Example 3 · p. 271"], "t": 40.4}
      ],
      [
        {"q": "Pencil boxes: small 12, medium 64, large 100 pencils. A teacher buys 24 small, 12 medium and 5 large boxes. She returns 3 small boxes. How many pencils does she have?", "o": ["1,556", "176", "1,520", "1,484"], "a": 2, "why": "(24 − 3) × 12 + 12 × 64 + 5 × 100 = 252 + 768 + 500 = 1,520.", "p": 276, "ex": [9, "Apply · p. 273"], "t": 40.4},
        {"q": "Muffin boxes: mini 6, dozen 12, jumbo 24 muffins. The bakery sold 15 minis, 8 dozens and 6 jumbos, but 6 minis were free. How many muffins were paid for?", "o": ["330", "294", "42", "288"], "a": 1, "why": "Paid minis: 15 − 6 = 9. 9 × 6 + 8 × 12 + 6 × 24 = 54 + 96 + 144 = 294.", "p": 276, "ex": [9, "Apply · p. 273"], "t": 40.4},
        {"q": "Where do the parentheses go so that 2 + 6 ÷ 2 + 4 × 3 = 16?", "o": ["(2 + 6) ÷ 2 + 4 × 3", "2 + 6 ÷ (2 + 4) × 3", "2 + (6 ÷ 2 + 4) × 3", "2 + 6 ÷ 2 + (4 × 3)"], "a": 0, "why": "(2 + 6) ÷ 2 + 4 × 3 = 8 ÷ 2 + 12 = 4 + 12 = 16.", "p": 276, "ex": [4, "Order of Operations · p. 269"], "t": 7.6},
        {"q": "Find the error. A student wrote 42 + 6 ÷ 2 = 48 ÷ 2 = 24. What is the correct value?", "o": ["24", "45", "27", "48"], "a": 1, "why": "Divide before you add: 6 ÷ 2 = 3. 42 + 3 = 45.", "p": 276, "ex": [4, "Order of Operations · p. 269"], "t": 57.2},
        {"q": "Kits: small 16 + 20 items, medium 24 + 40, large 68 + 100. A school buys 30 small, 35 medium and 10 large, then returns 11 medium. How many items in all?", "o": ["4,296", "4,999", "2,760", "5,000"], "a": 0, "why": "30 × 36 + 24 × 64 + 10 × 168 = 1,080 + 1,536 + 1,680 = 4,296.", "p": 273, "ex": [9, "Apply · p. 273"], "t": 40.4}
      ]
    ]
  },
  {
    id: "5-3", module: 5, week: 5, title: "Write Algebraic Expressions", pages: "277–286", published: true,
    ican: "I can write an algebraic expression from words, using a variable for the unknown number.",
    video: "assets/5-3/video.mp4", poster: "assets/5-3/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/5-3/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/5-3/Lesson_5-3_Write_Algebraic_Expressions_Slides.pdf",
    words: [["Variable", "المتغير", "A letter that stands for a number, like x."], ["Algebraic expression", "عبارة جبرية", "Variables, numbers and operations, like 3x + 2."], ["Term", "الحد", "A part of the expression between + and − signs."], ["Coefficient", "المعامل", "The number in front of a variable. In 6n, it is 6."], ["Constant", "الثابت", "A term with no variable, like 4."], ["Like terms", "الحدود المتشابهة", "Terms with the same variable: 6n and 2n."]],
    notes: ["Variable: a letter for an unknown number. 5x means 5 × x.", "Terms are split by + and −. Coefficient: the number in front of the variable. Constant: a term with no variable.", "+ more than, increased by, sum. − less than, fewer, decreased by. × times, product, twice. ÷ divided by, quotient, one-third of.", "\"five less than 3p\" is 3p − 5, not 5 − 3p."],
    quizzes: [
      [
        {"q": "What is the constant in 6n + 7n + 4 + 2n?", "o": ["6", "4", "2", "n"], "a": 1, "why": "A constant has no variable. The constant is 4.", "p": 279, "ex": [5, "Example 1 · p. 279"], "t": 19.1},
        {"q": "Which are like terms in 3x + 2 + 10 + 4x?", "o": ["3x and 4x", "2 and 3x", "10 and 4x", "3x and 10"], "a": 0, "why": "Like terms have the same variable: 3x and 4x.", "p": 279, "ex": [5, "Example 1 · p. 279"], "t": 19.1},
        {"q": "Let d be the dollars Anthony earned. Write: ten dollars more than Anthony earned.", "o": ["10d", "d − 10", "d + 10", "10 − d"], "a": 2, "why": "\"more than\" means add: d + 10.", "p": 281, "ex": [7, "Examples 2 and 3 · p. 281"], "t": 8.2},
        {"q": "Let p be the original price. Write: twelve dollars less than the original price.", "o": ["12 − p", "p − 12", "12p", "p + 12"], "a": 1, "why": "\"less than the price\" means subtract 12 from p: p − 12.", "p": 281, "ex": [7, "Examples 2 and 3 · p. 281"], "t": 35.3},
        {"q": "Let p be the number of points. Write: five less than three times the number of points.", "o": ["3p − 5", "5 − 3p", "3(p − 5)", "5p − 3"], "a": 0, "why": "Three times the points is 3p. Five less than that: 3p − 5.", "p": 283, "ex": [8, "Example 4 · p. 283"], "t": 35.3}
      ],
      [
        {"q": "What are the coefficients in 4e + 7e + 5 + 2e?", "o": ["4, 7 and 2", "4, 7, 5 and 2", "5", "e"], "a": 0, "why": "Coefficients are the numbers in front of e: 4, 7 and 2. 5 is the constant.", "p": 285, "ex": [5, "Example 1 · p. 279"], "t": 19.1},
        {"q": "Let p be the pancakes Hector ate. Write: three more pancakes than Hector ate.", "o": ["3p", "p + 3", "p − 3", "3 − p"], "a": 1, "why": "\"more than\" means add: p + 3.", "p": 285, "ex": [7, "Examples 2 and 3 · p. 281"], "t": 8.2},
        {"q": "Let y be the number of yards. Write: one-third the number of yards.", "o": ["3y", "y − 3", "y ÷ 3", "y + 1/3"], "a": 2, "why": "One-third of y means divide by 3: y ÷ 3 (or y/3).", "p": 285, "ex": [6, "Words for Operations · p. 280"], "t": 8.2},
        {"q": "Let a be Lynn's age. Write: four less than seven times Lynn's age.", "o": ["4 − 7a", "7a − 4", "7(a − 4)", "4a − 7"], "a": 1, "why": "Seven times her age is 7a. Four less than that: 7a − 4.", "p": 285, "ex": [8, "Example 4 · p. 283"], "t": 35.3},
        {"q": "Test Practice: Nate scored 5 more than twice the points Jake scored, p. Which expression shows Nate's points?", "o": ["5p + 2", "2(p + 5)", "p + 7", "2p + 5"], "a": 3, "why": "Twice Jake's points is 2p. Five more: 2p + 5.", "p": 286, "ex": [8, "Example 4 · p. 283"], "t": 35.3}
      ],
      [
        {"q": "A plumber charges $50 to visit plus $40 for every hour, h. Which expression shows the total cost?", "o": ["90h", "40 + 50h", "50 + 40h", "50h + 40h"], "a": 2, "why": "$50 one time, plus $40 for each hour: 50 + 40h.", "p": 285, "ex": [8, "Example 4 · p. 283"], "t": 35.3},
        {"q": "A gym charges a $35 yearly fee plus $20 per class, c. Which expression shows the total cost?", "o": ["35 + 20c", "55c", "20 + 35c", "35c + 20"], "a": 0, "why": "$35 one time, plus $20 for each class: 35 + 20c.", "p": 285, "ex": [8, "Example 4 · p. 283"], "t": 35.3},
        {"q": "A rectangle's length is half its width, w. Which expression shows the perimeter?", "o": ["w + w + 2w + 2w", "w + w + 0.5w + 0.5w", "w + 0.5w", "2 + w + w"], "a": 1, "why": "Length = half of w = 0.5w. Add all four sides: w + w + 0.5w + 0.5w.", "p": 285, "ex": [9, "Example 5 · p. 284"], "t": 35.3},
        {"q": "A triangle has two sides of length s. The third side is 1.5 times as long. Which expression shows the perimeter?", "o": ["s + s + 1.5s", "s + 1.5s", "1.5 + s + s", "3s × 1.5"], "a": 0, "why": "Two sides are s. The third is 1.5s. Add the three sides: s + s + 1.5s.", "p": 285, "ex": [9, "Example 5 · p. 284"], "t": 35.3},
        {"q": "Why is 5 − 3p NOT correct for \"five less than three times p\"?", "o": ["We must take 5 away from 3p, so it is 3p − 5", "It should be 3p + 5", "It should be 5p − 3", "5 − 3p is correct"], "a": 0, "why": "\"Five less than 3p\" starts with 3p and takes away 5: 3p − 5.", "p": 283, "ex": [8, "Example 4 · p. 283"], "t": 35.3}
      ]
    ]
  },
  {
    id: "5-4", module: 5, week: 5, title: "Evaluate Algebraic Expressions", pages: "287–294", published: true,
    ican: "I can evaluate an algebraic expression when I know the value of the variable.",
    video: "assets/5-4/video.mp4", poster: "assets/5-4/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/5-4/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/5-4/Lesson_5-4_Evaluate_Algebraic_Expressions_Slides.pdf",
    words: [["Evaluate", "يحسب القيمة", "Find the value."], ["Variable", "المتغير", "A letter that stands for a number."], ["Replace", "يستبدل", "Put the number where the letter is."], ["Algebraic expression", "عبارة جبرية", "Variables, numbers and operations, like 4x + 2."]],
    notes: ["Step 1: replace each variable with its number. Use ( ).", "Step 2: use the order of operations.", "3n means 3 × n. If n = 4, 3n = 12, not 34!", "Formulas like 2ℓ + 2w and 1/2 a(b + c) work the same way."],
    quizzes: [
      [
        {"q": "Evaluate 4x + 2 when x = 5.", "o": ["47", "22", "11", "30"], "a": 1, "why": "4(5) + 2 = 20 + 2 = 22.", "p": 287, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": 8.5},
        {"q": "Evaluate 6b when b = 1/2.", "o": ["6 1/2", "12", "3", "61/2"], "a": 2, "why": "6b means 6 × b. 6 × 1/2 = 3.", "p": 288, "ex": [5, "Example 1 · p. 288"], "t": 21.0},
        {"q": "Evaluate x/6 when x = 33.", "o": ["5 1/2", "27", "198", "39"], "a": 0, "why": "x/6 means x ÷ 6. 33 ÷ 6 = 5 1/2.", "p": 288, "ex": [5, "Example 1 · p. 288"], "t": 21.0},
        {"q": "Evaluate x + y when x = 3/4 and y = 2/3.", "o": ["5/7", "1 5/12", "5/12", "1/2"], "a": 1, "why": "3/4 + 2/3 = 9/12 + 8/12 = 17/12 = 1 5/12.", "p": 288, "ex": [6, "Example 2 · p. 288"], "t": 21.0},
        {"q": "Evaluate (5x − 4y) ÷ z² when x = 4, y = 1/2 and z = 3.", "o": ["6", "18", "2", "1/2"], "a": 2, "why": "(20 − 2) ÷ 3² = 18 ÷ 9 = 2.", "p": 289, "ex": [7, "Example 3 · p. 289"], "t": 31.5}
      ],
      [
        {"q": "Evaluate a + b when a = 2/3 and b = 4/5.", "o": ["6/8", "1 7/15", "6/15", "2/15"], "a": 1, "why": "2/3 + 4/5 = 10/15 + 12/15 = 22/15 = 1 7/15.", "p": 293, "ex": [6, "Example 2 · p. 288"], "t": 21.0},
        {"q": "Evaluate b − a when a = 2/3 and b = 4/5.", "o": ["2/15", "1/5", "2/2", "1 7/15"], "a": 0, "why": "4/5 − 2/3 = 12/15 − 10/15 = 2/15.", "p": 293, "ex": [6, "Example 2 · p. 288"], "t": 21.0},
        {"q": "Evaluate (3a + 18c) ÷ b² when a = 4, b = 3 and c = 1/3.", "o": ["6", "2", "18", "4"], "a": 1, "why": "3(4) + 18(1/3) = 12 + 6 = 18. b² = 9. 18 ÷ 9 = 2.", "p": 293, "ex": [7, "Example 3 · p. 289"], "t": 31.5},
        {"q": "The area of a trapezoid is 1/2 a(b + c). Find the area when a = 4.4, b = 8 and c = 3.", "o": ["48.4", "20.6", "24.2", "15.4"], "a": 2, "why": "1/2 · 4.4(8 + 3) = 2.2 × 11 = 24.2.", "p": 293, "ex": [8, "Example 4 · p. 290"], "t": 31.5},
        {"q": "Test Practice: What is the value of (24y + 2x) ÷ (1/4 z) when x = 7, y = 1/2 and z = 8?", "o": ["13", "26", "6.5", "52"], "a": 0, "why": "24(1/2) + 2(7) = 12 + 14 = 26. 1/4 of 8 = 2. 26 ÷ 2 = 13.", "p": 293, "ex": [7, "Example 3 · p. 289"], "t": 31.5}
      ],
      [
        {"q": "Fencing: 2 rabbit pens are 3.5 ft by 4.5 ft. A garden is 12 ft by 10 ft. Perimeter = 2ℓ + 2w. How much fencing for 2 pens and the garden?", "o": ["60 ft", "76 ft", "44 ft", "92 ft"], "a": 1, "why": "Pen: 2(3.5) + 2(4.5) = 16 ft, two pens = 32 ft. Garden: 2(12) + 2(10) = 44 ft. 32 + 44 = 76 ft.", "p": 294, "ex": [9, "Apply · p. 291"], "t": 8.5},
        {"q": "Company A: 50 + 12x. Company B: 10 + 15x. For x = 40 shirts, what is the difference in cost?", "o": ["$80", "$530", "$610", "$40"], "a": 0, "why": "A: 50 + 480 = $530. B: 10 + 600 = $610. 610 − 530 = $80.", "p": 294, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": 8.5},
        {"q": "Find the error. For b = 2 and c = 3, a student wrote 4b + c = 4(3) + 2 = 14. What is the correct value?", "o": ["14", "11", "9", "24"], "a": 1, "why": "The student switched b and c. 4(2) + 3 = 8 + 3 = 11.", "p": 294, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": 47.9},
        {"q": "Frames: small 3 in. by 5 in., large 8 in. by 10 in. Perimeter = 2ℓ + 2w. How much wood for 2 small and 3 large frames?", "o": ["52 in.", "124 in.", "140 in.", "70 in."], "a": 2, "why": "Small: 16 in. Large: 36 in. 2(16) + 3(36) = 32 + 108 = 140 in.", "p": 291, "ex": [9, "Apply · p. 291"], "t": 8.5},
        {"q": "Which expression does NOT equal 13 when x = 3?", "o": ["5x − 2", "2x + 7", "x² + 4", "4x + 3"], "a": 3, "why": "4(3) + 3 = 15. The others: 15 − 2 = 13, 6 + 7 = 13, 9 + 4 = 13.", "p": 294, "ex": [4, "Replace, Then Evaluate · p. 287"], "t": 8.5}
      ]
    ]
  },
  {
    id: "5-5", module: 5, week: 6, title: "Factors and Multiples", pages: "295–304", published: true,
    ican: "I can find the greatest common factor and the least common multiple of two whole numbers.",
    video: "assets/5-5/video.mp4", poster: "assets/5-5/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/5-5/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/5-5/Lesson_5-5_Factors_and_Multiples_Slides.pdf",
    words: [["Factor", "العامل", "A number that divides another with no remainder."], ["Multiple", "المضاعف", "The answer when you multiply by 1, 2, 3 …"], ["Common factor", "عامل مشترك", "A factor of both numbers."], ["GCF", "القاسم المشترك الأكبر", "Greatest common factor: the biggest common factor."], ["LCM", "المضاعف المشترك الأصغر", "Least common multiple: the smallest common multiple."]],
    notes: ["GCF: list the factors, find the common ones, pick the greatest.", "LCM: list the multiples, find the common ones, pick the least.", "Split into equal groups? Use the GCF.", "Happens at the same time again? Use the LCM."],
    quizzes: [
      [
        {"q": "What is the GCF of 12 and 28?", "o": ["2", "4", "84", "1"], "a": 1, "why": "12: 1, 2, 3, 4, 6, 12. 28: 1, 2, 4, 7, 14, 28. Common: 1, 2, 4. GCF = 4.", "p": 296, "ex": [5, "Example 1 · p. 296"], "t": 7.7},
        {"q": "What is the GCF of 9 and 20?", "o": ["1", "3", "180", "9"], "a": 0, "why": "9: 1, 3, 9. 20: 1, 2, 4, 5, 10, 20. The only common factor is 1.", "p": 296, "ex": [5, "Example 1 · p. 296"], "t": 7.7},
        {"q": "What is the GCF of 52 and 78?", "o": ["2", "13", "26", "4"], "a": 2, "why": "52 = 2 × 2 × 13 and 78 = 2 × 3 × 13. Shared: 2 × 13 = 26.", "p": 298, "ex": [6, "Example 2 · p. 297"], "t": 7.7},
        {"q": "Ernesto has class every 8 weeks. Kamala has class every 6 weeks. In how many weeks are they in the same week again?", "o": ["24 weeks", "14 weeks", "48 weeks", "2 weeks"], "a": 0, "why": "Same time again: LCM. 8, 16, 24 and 6, 12, 18, 24. LCM = 24.", "p": 300, "ex": [8, "Example 3 · p. 299"], "t": 20.9},
        {"q": "Tamika visits the zoo every 10th week and the pet rescue every 12th week. When does she visit both in the same week again?", "o": ["2 weeks", "120 weeks", "22 weeks", "60 weeks"], "a": 3, "why": "LCM of 10 and 12: 10, 20, 30, 40, 50, 60 and 12, 24, 36, 48, 60. LCM = 60.", "p": 300, "ex": [8, "Example 3 · p. 299"], "t": 20.9}
      ],
      [
        {"q": "What is the GCF of 35 and 63?", "o": ["5", "7", "9", "315"], "a": 1, "why": "35 = 5 × 7 and 63 = 9 × 7. GCF = 7.", "p": 303, "ex": [5, "Example 1 · p. 296"], "t": 7.7},
        {"q": "What is the GCF of 42 and 56?", "o": ["7", "2", "14", "28"], "a": 2, "why": "42 = 2 × 3 × 7 and 56 = 2 × 2 × 2 × 7. Shared: 2 × 7 = 14.", "p": 303, "ex": [6, "Example 2 · p. 297"], "t": 7.7},
        {"q": "Margot gets a discount every 4th visit and a free product every 10th visit. After how many visits does she get both?", "o": ["40", "20", "14", "2"], "a": 1, "why": "LCM of 4 and 10: 4, 8, 12, 16, 20 and 10, 20. LCM = 20.", "p": 303, "ex": [8, "Example 3 · p. 299"], "t": 20.9},
        {"q": "Bus A comes every 25 minutes. Bus B comes every 15 minutes. Both are here now. In how many minutes are both here again?", "o": ["75", "5", "40", "375"], "a": 0, "why": "LCM of 25 and 15: 25, 50, 75 and 15, 30, 45, 60, 75. LCM = 75.", "p": 303, "ex": [8, "Example 3 · p. 299"], "t": 20.9},
        {"q": "Test Practice: What is the greatest common factor of 35 and 28?", "o": ["4", "5", "7", "140"], "a": 2, "why": "35 = 5 × 7 and 28 = 4 × 7. GCF = 7.", "p": 303, "ex": [5, "Example 1 · p. 296"], "t": 7.7}
      ],
      [
        {"q": "A store has 48 pencils and 36 notepads. It makes the most bags possible, with the same number of each in every bag. Each bag costs $4. How much money if it sells all the bags?", "o": ["$48", "$12", "$336", "$144"], "a": 0, "why": "Equal groups: GCF of 48 and 36 = 12 bags. 12 × $4 = $48.", "p": 301, "ex": [9, "Apply · p. 301"], "t": 37.5},
        {"q": "A gardener plants 27 pansies and 36 daisies in identical rows with none left over. Each row costs $5. What is the cost for the most rows possible?", "o": ["$9", "$45", "$315", "$180"], "a": 1, "why": "GCF of 27 and 36 = 9 rows. 9 × $5 = $45.", "p": 302, "ex": [9, "Apply · p. 301"], "t": 37.5},
        {"q": "A baker has 26 chocolate chip and 39 sugar cookies. She makes the most boxes possible with the same cookies in each. Each box costs $5. How much money if she sells all the boxes?", "o": ["$13", "$390", "$65", "$25"], "a": 2, "why": "GCF of 26 and 39 = 13 boxes. 13 × $5 = $65.", "p": 304, "ex": [9, "Apply · p. 301"], "t": 37.5},
        {"q": "Notebooks come in packs of 6 for $5. Pencils come in packs of 10 for $2. What is the least she can spend to have the same number of notebooks and pencils?", "o": ["$7", "$31", "$50", "$60"], "a": 1, "why": "LCM of 6 and 10 = 30. 5 packs of notebooks ($25) + 3 packs of pencils ($6) = $31.", "p": 304, "ex": [8, "Example 3 · p. 299"], "t": 20.9},
        {"q": "True or false? If one number is a multiple of another, the LCM is the smaller number.", "o": ["True", "False: the LCM is the greater number. For 3 and 6, the LCM is 6."], "a": 1, "why": "6 is already a multiple of 3, so the LCM of 3 and 6 is 6, the greater number.", "p": 304, "ex": [7, "Least Common Multiple · p. 299"], "t": 37.5}
      ]
    ]
  },
  {
    id: "5-6", module: 5, week: 6, title: "Use the Distributive Property", pages: "305–314", published: true,
    ican: "I can use the Distributive Property to expand and to factor expressions.",
    video: "assets/5-6/video.mp4", poster: "assets/5-6/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/5-6/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/5-6/Lesson_5-6_Use_the_Distributive_Property_Slides.pdf",
    words: [["Distributive Property", "خاصية التوزيع", "a(b + c) = ab + ac"], ["Expand", "يفك", "Remove the ( ) by multiplying each term."], ["Factor", "يحلل", "Write as a product: 8 + 56 = 8(1 + 7)."], ["GCF", "القاسم المشترك الأكبر", "The greatest common factor."]],
    notes: ["Distributive Property: a(b + c) = ab + ac. Multiply EACH term inside the ( ).", "Mental math: 8 · 3 1/2 = 8(3) + 8(1/2) = 24 + 4 = 28.", "Factor: find the GCF and put it outside: 45 + 72 = 9(5 + 8).", "Check by expanding your answer."],
    quizzes: [
      [
        {"q": "Expand 2(x + 3).", "o": ["2x + 3", "2x + 6", "x + 6", "5x"], "a": 1, "why": "2 · x + 2 · 3 = 2x + 6.", "p": 307, "ex": [5, "Example 1 · p. 307"], "t": 7.8},
        {"q": "Expand 8(x + 3).", "o": ["8x + 24", "8x + 3", "11x", "x + 24"], "a": 0, "why": "8 · x + 8 · 3 = 8x + 24.", "p": 307, "ex": [5, "Example 1 · p. 307"], "t": 7.8},
        {"q": "Use the Distributive Property to find 8 · 3 1/2.", "o": ["24 1/2", "28", "11 1/2", "32"], "a": 1, "why": "8(3 + 1/2) = 24 + 4 = 28.", "p": 307, "ex": [6, "Example 2 · p. 307"], "t": 18.5},
        {"q": "Use the GCF to factor 45 + 72.", "o": ["3(15 + 24)", "9(5 + 8)", "5(9 + 14)", "9(45 + 72)"], "a": 1, "why": "The GCF is 9. 45 = 9 × 5 and 72 = 9 × 8. So 9(5 + 8).", "p": 309, "ex": [7, "Example 3 · p. 309"], "t": 33.1},
        {"q": "Use the GCF to factor 6x + 15.", "o": ["6(x + 15)", "3(2x + 15)", "3(2x + 5)", "15(6x + 1)"], "a": 2, "why": "The GCF is 3. 6x = 3(2x) and 15 = 3(5). So 3(2x + 5).", "p": 310, "ex": [8, "Example 4 · p. 310"], "t": 33.1}
      ],
      [
        {"q": "Expand 5(6 + x).", "o": ["30 + x", "30 + 5x", "11 + 5x", "6 + 5x"], "a": 1, "why": "5 · 6 + 5 · x = 30 + 5x.", "p": 313, "ex": [5, "Example 1 · p. 307"], "t": 7.8},
        {"q": "Use the Distributive Property to find 12 · 3 3/4.", "o": ["45", "36 3/4", "39", "48"], "a": 0, "why": "12(3 + 3/4) = 36 + 9 = 45.", "p": 313, "ex": [6, "Example 2 · p. 307"], "t": 18.5},
        {"q": "Use the GCF to factor 35 + 63.", "o": ["5(7 + 63)", "7(5 + 9)", "9(4 + 7)", "7(35 + 63)"], "a": 1, "why": "The GCF is 7. 35 = 7 × 5 and 63 = 7 × 9. So 7(5 + 9).", "p": 313, "ex": [7, "Example 3 · p. 309"], "t": 33.1},
        {"q": "Use the GCF to factor 8x + 16.", "o": ["2(4x + 8)", "8(x + 16)", "8(x + 2)", "16(x + 1)"], "a": 2, "why": "The GCF is 8. 8x = 8(x) and 16 = 8(2). So 8(x + 2).", "p": 313, "ex": [8, "Example 4 · p. 310"], "t": 33.1},
        {"q": "Test Practice: Which expression has the same value as 9 + 24?", "o": ["3(3 + 24)", "3(3 + 8)", "3(9 + 8)", "9(1 + 24)"], "a": 1, "why": "The GCF of 9 and 24 is 3. 9 = 3(3) and 24 = 3(8). 3(3 + 8) = 33.", "p": 313, "ex": [7, "Example 3 · p. 309"], "t": 33.1}
      ],
      [
        {"q": "Wen buys 5 bottles of juice at $2.15 each. How much change does he get from $20?", "o": ["$10.75", "$9.25", "$9.75", "$8.25"], "a": 1, "why": "5(2 + 0.15) = 10 + 0.75 = $10.75. $20 − $10.75 = $9.25.", "p": 311, "ex": [9, "Apply · p. 311"], "t": 18.5},
        {"q": "Mrs. Cooper buys 6 nachos at $4.10 each. How much change does she get from $30?", "o": ["$5.90", "$24.60", "$6.00", "$5.40"], "a": 3, "why": "6(4 + 0.10) = 24 + 0.60 = $24.60. $30 − $24.60 = $5.40.", "p": 314, "ex": [9, "Apply · p. 311"], "t": 18.5},
        {"q": "Martin exercised 65 minutes a day for 4 days. His goal is 300 minutes in 5 days. How many minutes on day 5?", "o": ["40", "35", "60", "65"], "a": 0, "why": "4(60 + 5) = 240 + 20 = 260. 300 − 260 = 40 minutes.", "p": 312, "ex": [9, "Apply · p. 311"], "t": 18.5},
        {"q": "A student wrote 4(5 + x) = 20 + x. Is the student correct?", "o": ["Yes", "No, it should be 20 + 4x", "No, it should be 9 + x", "No, it should be 20x"], "a": 1, "why": "The 4 multiplies each term: 4 · 5 + 4 · x = 20 + 4x.", "p": 314, "ex": [4, "The Distributive Property · p. 305"], "t": 47.8},
        {"q": "Is 2(6x) the same as (2 · 6)(2 · x)?", "o": ["Yes, both are 24x", "No. 2(6x) = 12x, but (2 · 6)(2 · x) = 24x", "Yes, both are 12x", "No. 2(6x) = 8x"], "a": 1, "why": "6x is one term, not a sum. 2(6x) = 12x. The Distributive Property is for sums like 2(6 + x).", "p": 314, "ex": [4, "The Distributive Property · p. 305"], "t": 7.8}
      ]
    ]
  },
  {
    id: "5-7", module: 5, week: 7, title: "Equivalent Algebraic Expressions", pages: "315–328", published: true,
    ican: "I can write expressions in simplest form and check if two expressions are equivalent.",
    video: "assets/5-7/video.mp4", poster: "assets/5-7/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/5-7/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/5-7/Lesson_5-7_Equivalent_Algebraic_Expressions_Slides.pdf",
    words: [["Equivalent expressions", "عبارات متكافئة", "Expressions that always have the same value."], ["Like terms", "الحدود المتشابهة", "Terms with the same variable: 3x and 5x."], ["Simplest form", "أبسط صورة", "No like terms and no parentheses."], ["Commutative Property", "خاصية الإبدال", "Order does not matter: a + b = b + a."], ["Associative Property", "خاصية التجميع", "Grouping does not matter: (a + b) + c = a + (b + c)."]],
    notes: ["Equivalent expressions have the same value for every value of the variable.", "Check 1: simplify both. Same terms? Equivalent.", "Check 2: substitute 2 or 3 values. Different even once? Not equivalent.", "Combine like terms: 2x + 4 + 3x = 5x + 4. x terms and numbers are not like terms."],
    quizzes: [
      [
        {"q": "Are 3(x + 7) + 2 and 5 + 3(x + 6) equivalent?", "o": ["Yes, both are 3x + 23", "No: 3x + 23 and 3x + 11", "No: 3x + 9 and 3x + 11", "Yes, both are 3x + 9"], "a": 0, "why": "3x + 21 + 2 = 3x + 23. 5 + 3x + 18 = 3x + 23. Same terms, so equivalent.", "p": 317, "ex": [5, "Example 1 · p. 317"], "t": 19.2},
        {"q": "Are 4(2x + 3) + 5 and (4x + 3) + 5 equivalent?", "o": ["Yes, both are 8x + 17", "No: 8x + 17 and 4x + 8"], "a": 1, "why": "4(2x + 3) + 5 = 8x + 17, but (4x + 3) + 5 = 4x + 8. Different terms.", "p": 316, "ex": [6, "Not Equivalent · p. 316"], "t": 19.2},
        {"q": "Use substitution. Are 2x + x + x and 4x equivalent?", "o": ["Yes: both are 4 when x = 1 and 8 when x = 2", "No: 2x + x + x = 3x", "No: 4x is always greater", "Only when x = 0"], "a": 0, "why": "x = 0: 0 and 0. x = 1: 4 and 4. x = 2: 8 and 8. They are equivalent.", "p": 319, "ex": [7, "Example 2 · p. 319"], "t": 37.9},
        {"q": "Simplify 2x + 4 + 3x.", "o": ["9x", "5x + 4", "6x + 3", "5x + 4x"], "a": 1, "why": "2x + 3x = 5x. The 4 stays: 5x + 4.", "p": 321, "ex": [8, "Combine Like Terms · p. 321"], "t": 7.7},
        {"q": "Are 5(x + 4) and 5x + 4 equivalent?", "o": ["Yes, always", "No: when x = 0, one is 20 and the other is 4", "Only when x = 1"], "a": 1, "why": "5(0 + 4) = 20 but 5(0) + 4 = 4. Different, so not equivalent.", "p": 318, "ex": [7, "Example 2 · p. 319"], "t": 37.9}
      ],
      [
        {"q": "Are (x + 10) + x + 9 and 2(x + 7) + 5 equivalent?", "o": ["Yes, both are 2x + 19", "No: 2x + 19 and 2x + 12", "No: x + 19 and 2x + 19"], "a": 0, "why": "x + x + 10 + 9 = 2x + 19. 2x + 14 + 5 = 2x + 19. Equivalent.", "p": 327, "ex": [5, "Example 1 · p. 317"], "t": 19.2},
        {"q": "Are 3x + 2x + x and 7x equivalent?", "o": ["Yes", "No: 3x + 2x + x = 6x, not 7x", "Only when x = 1"], "a": 1, "why": "3x + 2x + x = 6x. When x = 1: 6 and 7. Not equivalent.", "p": 327, "ex": [7, "Example 2 · p. 319"], "t": 37.9},
        {"q": "Simplify 3x + 4 + 5x − 1.", "o": ["8x + 5", "11x", "8x + 3", "2x + 3"], "a": 2, "why": "3x + 5x = 8x and 4 − 1 = 3. So 8x + 3.", "p": 327, "ex": [9, "Example 4 · p. 323"], "t": 7.7},
        {"q": "Simplify 10 + 7x − 5 + 4x.", "o": ["11x + 5", "16x", "11x + 15", "3x + 5"], "a": 0, "why": "7x + 4x = 11x and 10 − 5 = 5. So 11x + 5.", "p": 327, "ex": [9, "Example 4 · p. 323"], "t": 7.7},
        {"q": "Test Practice: Which is equivalent to 3/4(8x + 1) + 3x + 1/4?", "o": ["6x + 1", "9x + 1", "9x + 2", "11x + 1"], "a": 1, "why": "3/4(8x) = 6x and 3/4(1) = 3/4. 6x + 3x = 9x and 3/4 + 1/4 = 1. So 9x + 1.", "p": 327, "ex": [9, "Example 4 · p. 323"], "t": 7.7}
      ],
      [
        {"q": "A student says 1/2x + 2 + 1 1/2x and 2x + 2 are equivalent. Is the student correct?", "o": ["Yes: 1/2x + 1 1/2x = 2x", "No: they are never equal", "Only when x = 0"], "a": 0, "why": "1/2x + 1 1/2x = 2x. So the first expression is 2x + 2. Equivalent.", "p": 328, "ex": [8, "Combine Like Terms · p. 321"], "t": 7.7},
        {"q": "Which expression is equivalent to 3(n + 1) + 7?", "o": ["3n + 8", "8 + 3n + 2", "3n + 4", "10n"], "a": 1, "why": "3(n + 1) + 7 = 3n + 3 + 7 = 3n + 10. And 8 + 3n + 2 = 3n + 10.", "p": 316, "ex": [5, "Example 1 · p. 317"], "t": 19.2},
        {"q": "Are y + 2y + 3 and 1 + y + 2(y + 1) equivalent?", "o": ["No: 3y + 3 and 3y + 2", "No: 3y + 3 and 2y + 3", "Yes: both simplify to 3y + 3"], "a": 2, "why": "y + 2y + 3 = 3y + 3. 1 + y + 2y + 2 = 3y + 3. Equivalent.", "p": 320, "ex": [5, "Example 1 · p. 317"], "t": 19.2},
        {"q": "Which expression is NOT equivalent to 6x + 12?", "o": ["6(x + 2)", "3(2x + 4)", "2x + 12 + 4x", "6x + 2"], "a": 3, "why": "6(x + 2), 3(2x + 4) and 2x + 12 + 4x all equal 6x + 12. 6x + 2 does not.", "p": 328, "ex": [6, "Not Equivalent · p. 316"], "t": 37.9},
        {"q": "Records cost $10.50 each (good), $19.95 each (like new) and $5 each (fair). Mrs. Watson buys 3 good, 2 like new and 1 fair. Shipping is $8. What is the total cost?", "o": ["$84.40", "$76.40", "$43.45", "$92.40"], "a": 0, "why": "3(10.50) + 2(19.95) + 1(5) + 8 = 31.50 + 39.90 + 5 + 8 = $84.40.", "p": 328, "ex": [9, "Example 4 · p. 323"], "t": 7.7}
      ]
    ]
  },
  {
    id: "6-1", module: 6, week: 7, title: "Use Substitution to Solve One-Step Equations", pages: "335–340", published: true,
    ican: "I can use substitution to check if a number is a solution of an equation.",
    video: "assets/6-1/video.mp4", poster: "assets/6-1/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/6-1/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/6-1/Lesson_6-1_Use_Substitution_to_Solve_Equations_Slides.pdf",
    words: [["Equation", "المعادلة", "A math sentence with an equals sign: 3x = 6."], ["Solution", "الحل", "The value that makes the equation true."], ["Substitute", "يعوض", "Put a number in place of the variable."], ["Guess, check, revise", "خمّن وتحقق وعدّل", "Try a value, check it, then try a better one."]],
    notes: ["An equation has an = sign. An expression does not.", "The solution is the value that makes the equation true.", "Substitute each value and check if both sides are equal.", "Guess, check, revise: too small? Guess bigger. Too big? Guess smaller."],
    quizzes: [
      [
        {"q": "Which value is the solution of x + 3.5 = 7.9?", "o": ["3.4", "4.2", "4.4"], "a": 2, "why": "4.4 + 3.5 = 7.9. The others give 6.9 and 7.7.", "p": 335, "ex": [5, "Test Each Value · p. 335"], "t": 9.2},
        {"q": "Is 3, 4 or 5 the solution of p + 9.7 = 13.7?", "o": ["3", "4", "5"], "a": 1, "why": "4 + 9.7 = 13.7. 3 gives 12.7 and 5 gives 14.7.", "p": 336, "ex": [6, "Example 1 · p. 336"], "t": 9.2},
        {"q": "Which value is the solution of m + 4/5 = 2 4/5?", "o": ["2", "1", "3"], "a": 0, "why": "2 + 4/5 = 2 4/5.", "p": 336, "ex": [6, "Example 1 · p. 336"], "t": 9.2},
        {"q": "Solve 4.5x = 135. You know 4.5(20) = 90 is too small. What is x?", "o": ["25", "30", "35", "40"], "a": 1, "why": "4.5 × 30 = 135. (4.5 × 25 = 112.5 is still too small.)", "p": 336, "ex": [7, "Guess, Check and Revise · p. 336"], "t": 30.2},
        {"q": "A door is 36 inches wide. Each plank is 4 1/2 inches wide. Solve 4 1/2 p = 36 to find the number of planks.", "o": ["6", "7", "8", "9"], "a": 2, "why": "4 1/2 × 8 = 36. (6 planks = 27 and 7 planks = 31 1/2 are too small.)", "p": 337, "ex": [8, "Example 2 · p. 337"], "t": 30.2}
      ],
      [
        {"q": "Which value is the solution of x + 5.6 = 11.6: 5, 6 or 7?", "o": ["5", "6", "7"], "a": 1, "why": "6 + 5.6 = 11.6.", "p": 339, "ex": [6, "Example 1 · p. 336"], "t": 9.2},
        {"q": "Which value is the solution of b − 9.7 = 13.3: 23, 24 or 25?", "o": ["23", "24", "25"], "a": 0, "why": "23 − 9.7 = 13.3.", "p": 339, "ex": [6, "Example 1 · p. 336"], "t": 9.2},
        {"q": "Which value is the solution of 2.25c = 27: 12, 13 or 14?", "o": ["14", "13", "12"], "a": 2, "why": "2.25 × 12 = 27.", "p": 339, "ex": [7, "Guess, Check and Revise · p. 336"], "t": 30.2},
        {"q": "Which value is the solution of d ÷ 5.5 = 4: 22, 23 or 24?", "o": ["24", "22", "23"], "a": 1, "why": "22 ÷ 5.5 = 4.", "p": 339, "ex": [7, "Guess, Check and Revise · p. 336"], "t": 30.2},
        {"q": "Test Practice: Which value makes x + 9 = 17 true?", "o": ["7", "8", "9", "26"], "a": 1, "why": "8 + 9 = 17.", "p": 340, "ex": [6, "Example 1 · p. 336"], "t": 46.3}
      ],
      [
        {"q": "Each headband needs 16 1/2 inches of elastic. Brinley has 132 inches. Solve 16 1/2 h = 132.", "o": ["6", "7", "8", "9"], "a": 2, "why": "16 1/2 × 8 = 132.", "p": 339, "ex": [8, "Example 2 · p. 337"], "t": 30.2},
        {"q": "Maddox has $12.25. Each sports drink costs $1.75. Solve 1.75d = 12.25.", "o": ["6", "7", "8", "9"], "a": 1, "why": "1.75 × 7 = 12.25.", "p": 339, "ex": [8, "Example 2 · p. 337"], "t": 30.2},
        {"q": "A recipe uses 1 1/4 cups of chocolate chips per batch. Manuel has 8 3/4 cups. Solve 1 1/4 b = 8 3/4.", "o": ["7", "5", "6", "8"], "a": 0, "why": "1 1/4 × 7 = 8 3/4.", "p": 339, "ex": [8, "Example 2 · p. 337"], "t": 30.2},
        {"q": "A student says that in x + 7 = 11, x can be any value. Is the student correct?", "o": ["Yes, x can be anything", "No: only x = 4 makes it true", "No: x = 18"], "a": 1, "why": "4 + 7 = 11. Any other value makes the equation false.", "p": 340, "ex": [4, "Expression or Equation? · p. 335"], "t": 9.2},
        {"q": "Which one is an equation, not an expression?", "o": ["x + 1", "3x", "x + 1 = 2", "5 − y"], "a": 2, "why": "An equation has an equals sign: x + 1 = 2.", "p": 340, "ex": [4, "Expression or Equation? · p. 335"], "t": 9.2}
      ]
    ]
  },
  {
    id: "6-2", module: 6, week: 8, title: "One-Step Addition Equations", pages: "341–352", published: true,
    ican: "I can write and solve addition equations by subtracting the same number from each side.",
    video: "assets/6-2/video.mp4", poster: "assets/6-2/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/6-2/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/6-2/Lesson_6-2_One-Step_Addition_Equations_Slides.pdf",
    words: [["Equation", "المعادلة", "A math sentence with an = sign."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: + and −."], ["Subtraction Property of Equality", "خاصية الطرح للمساواة", "Subtract the same number from each side. It stays equal."], ["Define the variable", "تحديد المتغير", "Say what the letter stands for."]],
    notes: ["Write: words, then define the variable, then the equation.", "Addition equation: x + 4 = 7.", "Undo + with −: subtract the same number from EACH side.", "Check: put your answer back in. Is it true?"],
    quizzes: [
      [
        {"q": "The U.S. won 23 more swimming medals than Australia. The U.S. won 33. Let m = Australia's medals. Which equation fits?", "o": ["m − 23 = 33", "m + 23 = 33", "23m = 33", "m + 33 = 23"], "a": 1, "why": "Australia's medals plus 23 equals 33: m + 23 = 33.", "p": 342, "ex": [4, "Write an Addition Equation · p. 342"], "t": 7.9},
        {"q": "Ruben and Tariq downloaded 245.5 MB in total. Ruben downloaded 132 MB. Which equation finds Tariq's MB, m?", "o": ["132 + m = 245.5", "m − 132 = 245.5", "132m = 245.5", "m + 245.5 = 132"], "a": 0, "why": "Ruben's MB plus Tariq's MB equals the total: 132 + m = 245.5.", "p": 342, "ex": [5, "Example 1 · p. 342"], "t": 7.9},
        {"q": "Solve x + 4 = 7.", "o": ["11", "3", "28", "4"], "a": 1, "why": "Subtract 4 from each side: x = 7 − 4 = 3.", "p": 344, "ex": [6, "Undo Addition · p. 344"], "t": 20.6},
        {"q": "Solve 8 = x + 3.", "o": ["11", "24", "5", "3"], "a": 2, "why": "Subtract 3 from each side: 8 − 3 = 5, so x = 5.", "p": 345, "ex": [7, "Example 2 · p. 345"], "t": 32.1},
        {"q": "Solve 3 3/4 + m = 7 1/2.", "o": ["3 3/4", "4 1/4", "11 1/4", "3 1/4"], "a": 0, "why": "m = 7 1/2 − 3 3/4 = 7 2/4 − 3 3/4 = 3 3/4.", "p": 346, "ex": [8, "Example 3 · p. 346"], "t": 32.1}
      ],
      [
        {"q": "Solve 9 = 3 + a.", "o": ["12", "6", "3", "27"], "a": 1, "why": "Subtract 3 from each side: a = 9 − 3 = 6.", "p": 349, "ex": [7, "Example 2 · p. 345"], "t": 32.1},
        {"q": "Solve 570 = 33 + x.", "o": ["537", "603", "547", "18,810"], "a": 0, "why": "Subtract 33 from each side: x = 570 − 33 = 537.", "p": 346, "ex": [7, "Example 2 · p. 345"], "t": 32.1},
        {"q": "A gift costs $54.75. Maggie paid $26. Solve 26 + s = 54.75 to find what her sister paid.", "o": ["$80.75", "$28.75", "$26.00", "$38.75"], "a": 1, "why": "s = 54.75 − 26 = $28.75.", "p": 349, "ex": [5, "Example 1 · p. 342"], "t": 20.6},
        {"q": "Solve 18.35 = c + 5.1.", "o": ["23.45", "13.3", "12.25", "13.25"], "a": 3, "why": "c = 18.35 − 5.1 = 13.25. Line up the decimal points.", "p": 349, "ex": [7, "Example 2 · p. 345"], "t": 32.1},
        {"q": "Test Practice: Solve x + 5.15 = 23.85.", "o": ["29", "18.7", "18.3", "28.7"], "a": 1, "why": "x = 23.85 − 5.15 = 18.70.", "p": 349, "ex": [7, "Example 2 · p. 345"], "t": 32.1}
      ],
      [
        {"q": "Abigail has $70. She buys 2 paperbacks at $8.25, 1 hardcover at $19.49 and 1 e-book at $10.99. How much more can she spend?", "o": ["$23.02", "$31.27", "$46.98", "$33.02"], "a": 0, "why": "Spent: 16.50 + 19.49 + 10.99 = 46.98. 46.98 + m = 70, so m = $23.02.", "p": 347, "ex": [9, "Apply · p. 347"], "t": 20.6},
        {"q": "Jeremiah has $35. He buys a collar ($8.99), 2 toys ($5.75 each), 2 biscuits ($1.15 each) and a ball ($3.45). How much more can he spend?", "o": ["$10.06", "$26.24", "$8.76", "$14.51"], "a": 2, "why": "Spent: 8.99 + 11.50 + 2.30 + 3.45 = 26.24. 35 − 26.24 = $8.76.", "p": 350, "ex": [9, "Apply · p. 347"], "t": 20.6},
        {"q": "Jasmine has $30. She buys 5 quarts of ice cream ($3.35 each) and 1 gallon ($6.99). How much more can she spend?", "o": ["$6.26", "$19.66", "$23.74", "$10.34"], "a": 0, "why": "Spent: 16.75 + 6.99 = 23.74. 30 − 23.74 = $6.26.", "p": 350, "ex": [9, "Apply · p. 347"], "t": 20.6},
        {"q": "Find the error. A student solved x + 9 = 14 by adding 9 to each side and got x = 23. What is the correct answer?", "o": ["23", "5", "14", "−5"], "a": 1, "why": "To undo + 9, subtract 9 from each side: x = 14 − 9 = 5.", "p": 350, "ex": [6, "Undo Addition · p. 344"], "t": 43.1},
        {"q": "Miguel has 2 1/2 hours (150 minutes). English takes 45 min, math 28 min and a snack break 15 min. How many minutes are left for his science project?", "o": ["77", "62", "88", "47"], "a": 1, "why": "45 + 28 + 15 + s = 150. 88 + s = 150, so s = 62 minutes.", "p": 348, "ex": [9, "Apply · p. 347"], "t": 20.6}
      ]
    ]
  },
  {
    id: "6-3", module: 6, week: 8, title: "One-Step Subtraction Equations", pages: "353–358", published: true,
    ican: "I can write and solve subtraction equations by adding the same number to each side.",
    video: "assets/6-3/video.mp4", poster: "assets/6-3/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/6-3/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/6-3/Lesson_6-3_One-Step_Subtraction_Equations_Slides.pdf",
    words: [["Subtraction equation", "معادلة طرح", "An equation like x − 15 = 11."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: − and +."], ["Addition Property of Equality", "خاصية الجمع للمساواة", "Add the same number to each side. It stays equal."], ["Check", "يتحقق", "Put the answer back in the equation."]],
    notes: ["Subtraction equation: x − 15 = 11.", "Undo − with +: add the same number to EACH side.", "x − 3.2 = 5.5 means add 3.2: x = 8.7.", "Check: put your answer back in. Is it true?"],
    quizzes: [
      [
        {"q": "Caroline gave Everly 8 beads and has 37 left. Let t = her total beads. Which equation fits?", "o": ["t + 8 = 37", "t − 8 = 37", "8 − t = 37", "37 − t = 8"], "a": 1, "why": "Total minus 8 given away equals 37 left: t − 8 = 37.", "p": 352, "ex": [4, "Write a Subtraction Equation · p. 352"], "t": 8.2},
        {"q": "The youngest astronaut was 25. That is 52 years less than John Glenn's age, a. Which equation fits?", "o": ["a − 52 = 25", "a + 52 = 25", "52 − a = 25", "25 − a = 52"], "a": 0, "why": "52 years less than Glenn's age is a − 52. That equals 25.", "p": 352, "ex": [5, "Example 1 · p. 352"], "t": 8.2},
        {"q": "Solve x − 15 = 11.", "o": ["4", "26", "165", "−4"], "a": 1, "why": "Add 15 to each side: x = 11 + 15 = 26.", "p": 353, "ex": [6, "Undo Subtraction · p. 353"], "t": 20.4},
        {"q": "Solve 32 = x − 7.", "o": ["25", "224", "39", "32"], "a": 2, "why": "Add 7 to each side: 32 + 7 = 39, so x = 39.", "p": 354, "ex": [7, "Example 2 · p. 354"], "t": 33.0},
        {"q": "Solve 2,019 = x − 731.", "o": ["1,288", "2,750", "2,740", "1,388"], "a": 1, "why": "Add 731 to each side: 2,019 + 731 = 2,750.", "p": 354, "ex": [7, "Example 2 · p. 354"], "t": 33.0}
      ],
      [
        {"q": "Solve 24 = x − 5.", "o": ["19", "29", "120", "30"], "a": 1, "why": "Add 5 to each side: x = 24 + 5 = 29.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": 33.0},
        {"q": "Solve z − 7 = 19.", "o": ["26", "12", "133", "25"], "a": 0, "why": "Add 7 to each side: z = 19 + 7 = 26.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": 20.4},
        {"q": "Solve 67.9 = c − 4.45.", "o": ["63.45", "72.35", "71.35", "64.45"], "a": 1, "why": "Add 4.45 to each side: c = 67.90 + 4.45 = 72.35.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": 33.0},
        {"q": "Izan's youngest relative is 5. That is 79 years less than his oldest relative's age. How old is the oldest relative?", "o": ["74", "395", "79", "84"], "a": 3, "why": "a − 79 = 5, so a = 5 + 79 = 84.", "p": 357, "ex": [5, "Example 1 · p. 352"], "t": 8.2},
        {"q": "Test Practice: Solve x − 7.49 = 87.3.", "o": ["79.81", "94.79", "94.72", "80.81"], "a": 1, "why": "x = 87.30 + 7.49 = 94.79.", "p": 357, "ex": [7, "Example 2 · p. 354"], "t": 33.0}
      ],
      [
        {"q": "Gus spent $94.50, $44.25 and $11.25. He has $517.92 left. How much did he have at first?", "o": ["$367.92", "$667.92", "$517.92", "$150.00"], "a": 1, "why": "He spent $150. x − 150 = 517.92, so x = $667.92.", "p": 358, "ex": [9, "Apply · Golf Outing · p. 357"], "t": 20.4},
        {"q": "Nina used 12 1/3 yards of ribbon for bows and 5 2/3 yards for gifts. She has 17 2/3 yards left. How much did she have at the start?", "o": ["35 2/3 yards", "18 yards", "17 2/3 yards", "5 2/3 yards"], "a": 0, "why": "She used 12 1/3 + 5 2/3 = 18 yards. r − 18 = 17 2/3, so r = 35 2/3.", "p": 356, "ex": [9, "Apply · Golf Outing · p. 357"], "t": 20.4},
        {"q": "Find the error. A student solved x − 3.2 = 5.5 by subtracting 3.2 and got x = 2.3. What is the correct answer?", "o": ["2.3", "8.7", "5.5", "17.6"], "a": 1, "why": "To undo − 3.2, add 3.2 to each side: x = 5.5 + 3.2 = 8.7.", "p": 358, "ex": [6, "Undo Subtraction · p. 353"], "t": 44.6},
        {"q": "Jeri's rocket reached 18 yards. That is 7 yards less than Devon's rocket. Did Devon's rocket go higher than 23 yards?", "o": ["No, it reached 11 yards", "No, it reached exactly 23 yards", "Yes, it reached 25 yards"], "a": 2, "why": "d − 7 = 18, so d = 25 yards. 25 is greater than 23.", "p": 358, "ex": [5, "Example 1 · p. 352"], "t": 8.2},
        {"q": "Rose needed 1 1/2 cups of sugar. That is 1 1/4 cups less than the flour, f. How much flour did she need?", "o": ["1/4 cup", "2 3/4 cups", "2 1/2 cups", "3 cups"], "a": 1, "why": "f − 1 1/4 = 1 1/2, so f = 1 1/2 + 1 1/4 = 2 3/4 cups.", "p": 357, "ex": [8, "Example 3 · p. 354"], "t": 33.0}
      ]
    ]
  },
  {
    id: "6-4", module: 6, week: 9, title: "One-Step Multiplication Equations", pages: "359–368", published: true,
    ican: "I can write and solve multiplication equations by dividing each side by the same number.",
    video: "assets/6-4/video.mp4", poster: "assets/6-4/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/6-4/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/6-4/Lesson_6-4_One-Step_Multiplication_Equations_Slides.pdf",
    words: [["Multiplication equation", "معادلة ضرب", "An equation like 4x = 12."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: × and ÷."], ["Division Property of Equality", "خاصية القسمة للمساواة", "Divide each side by the same number. It stays equal."], ["Coefficient", "المعامل", "The number in front of x. In 4x, it is 4."]],
    notes: ["Multiplication equation: 4x = 12.", "Undo × with ÷: divide EACH side by the coefficient.", "3x = 9 means divide by 3: x = 3, not 27.", "Fractions: dividing by 2/3 is the same as multiplying by 3/2.", "Check: put your answer back in."],
    quizzes: [
      [
        {"q": "Kosumi saves the same amount each week for 4 weeks. She saves $55 in all. Let a = amount each week. Which equation fits?", "o": ["a + 4 = 55", "4a = 55", "a ÷ 4 = 55", "55a = 4"], "a": 1, "why": "4 weeks times a equals 55: 4a = 55.", "p": 360, "ex": [4, "Write a Multiplication Equation · p. 360"], "t": 8.4},
        {"q": "A ticket package cost $745. Each friend paid $186.25. Let f = number of friends. Which equation fits?", "o": ["186.25f = 745", "f + 186.25 = 745", "745f = 186.25", "f ÷ 186.25 = 745"], "a": 0, "why": "Number of friends times $186.25 equals $745.", "p": 360, "ex": [5, "Example 1 · p. 360"], "t": 8.4},
        {"q": "Solve 4x = 12.", "o": ["48", "8", "3", "16"], "a": 2, "why": "Divide each side by 4: x = 12 ÷ 4 = 3.", "p": 361, "ex": [6, "Undo Multiplication · p. 362"], "t": 21.5},
        {"q": "Solve 84 = 7x.", "o": ["12", "77", "588", "91"], "a": 0, "why": "Divide each side by 7: x = 84 ÷ 7 = 12.", "p": 363, "ex": [7, "Example 2 · p. 362"], "t": 33.3},
        {"q": "Solve 2/3 m = 5/8.", "o": ["5/12", "15/16", "10/24", "1 1/3"], "a": 1, "why": "m = 5/8 ÷ 2/3 = 5/8 × 3/2 = 15/16.", "p": 364, "ex": [8, "Example 3 · p. 364"], "t": 33.3}
      ],
      [
        {"q": "Solve 12 = 6x.", "o": ["72", "6", "2", "18"], "a": 2, "why": "Divide each side by 6: x = 2.", "p": 367, "ex": [7, "Example 2 · p. 362"], "t": 33.3},
        {"q": "Solve 3z = 15.", "o": ["5", "45", "12", "18"], "a": 0, "why": "Divide each side by 3: z = 5.", "p": 367, "ex": [7, "Example 2 · p. 362"], "t": 21.5},
        {"q": "Tickets cost $374 in all. Each person paid $46.75. Solve 46.75p = 374 to find the number of people.", "o": ["6", "7", "8", "9"], "a": 2, "why": "p = 374 ÷ 46.75 = 8.", "p": 367, "ex": [5, "Example 1 · p. 360"], "t": 8.4},
        {"q": "Mailing costs $3.25 per pound. Georgia paid $9.75. Solve 3.25w = 9.75 to find the weight.", "o": ["13 pounds", "6.5 pounds", "3 pounds", "31.7 pounds"], "a": 2, "why": "w = 9.75 ÷ 3.25 = 3 pounds.", "p": 367, "ex": [5, "Example 1 · p. 360"], "t": 8.4},
        {"q": "Test Practice: Solve 3.9x = 16.068.", "o": ["4.12", "62.67", "12.168", "41.2"], "a": 0, "why": "x = 16.068 ÷ 3.9 = 4.12.", "p": 367, "ex": [7, "Example 2 · p. 362"], "t": 33.3}
      ],
      [
        {"q": "Brand A iced tea has 63 g of sugar in 3 servings. Brand B has 74 g in 4 servings. Which has more sugar per serving, and how much more?", "o": ["Brand B, 11 g more", "Brand A, 2.5 g more", "Brand A, 21 g more", "They are the same"], "a": 1, "why": "A: 63 ÷ 3 = 21 g. B: 74 ÷ 4 = 18.5 g. 21 − 18.5 = 2.5 g.", "p": 365, "ex": [9, "Apply · p. 365"], "t": 21.5},
        {"q": "Chips: Northern has 1,530 mg of sodium in 9 servings. Heartland has 1,211 mg in 7 servings. Which has more sodium per serving?", "o": ["Northern, 170 mg more", "Heartland, 3 mg more", "Northern, 319 mg more", "They are the same"], "a": 1, "why": "Northern: 1,530 ÷ 9 = 170 mg. Heartland: 1,211 ÷ 7 = 173 mg. Heartland has 3 mg more.", "p": 366, "ex": [9, "Apply · p. 365"], "t": 21.5},
        {"q": "Juice: Brand A has 120 g of carbohydrates in 4 servings. Brand B has 87 g in 3 servings. Which has more per serving?", "o": ["Brand B, 1 g more", "Brand A, 33 g more", "Brand A, 1 g more", "They are the same"], "a": 2, "why": "A: 120 ÷ 4 = 30 g. B: 87 ÷ 3 = 29 g. Brand A has 1 g more.", "p": 368, "ex": [9, "Apply · p. 365"], "t": 21.5},
        {"q": "Earline needs $367.50. She saves $52.50 each week. Will she have enough in 6 weeks?", "o": ["Yes, she will have $367.50", "No, she will have $315. She needs 7 weeks.", "Yes, she will have $420"], "a": 1, "why": "52.50 × 6 = $315. 52.5w = 367.5 gives w = 7 weeks.", "p": 368, "ex": [7, "Example 2 · p. 362"], "t": 33.3},
        {"q": "Find the error. A student solved 3x = 9 by multiplying each side by 3 and got x = 27. What is the correct answer?", "o": ["27", "6", "3", "12"], "a": 2, "why": "To undo × 3, divide each side by 3: x = 9 ÷ 3 = 3.", "p": 368, "ex": [6, "Undo Multiplication · p. 362"], "t": 43.3}
      ]
    ]
  },
  {
    id: "6-5", module: 6, week: 9, title: "One-Step Division Equations", pages: "369–376", published: true,
    ican: "I can write and solve division equations by multiplying each side by the same number.",
    video: "assets/6-5/video.mp4", poster: "assets/6-5/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/6-5/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/6-5/Lesson_6-5_One-Step_Division_Equations_Slides.pdf",
    words: [["Division equation", "معادلة قسمة", "An equation like x ÷ 4 = 6 or x/4 = 6."], ["Inverse operations", "العمليات العكسية", "Operations that undo each other: ÷ and ×."], ["Multiplication Property of Equality", "خاصية الضرب للمساواة", "Multiply each side by the same number. It stays equal."], ["Bar diagram", "نموذج الشريط", "A bar split into equal parts."]],
    notes: ["Division equation: x ÷ 4 = 6, or x/4 = 6.", "Undo ÷ with ×: multiply EACH side by the same number.", "x/3 = 6 means multiply by 3: x = 18, not 2.", "Check: put your answer back in."],
    quizzes: [
      [
        {"q": "3 students share a pack of stickers. Each gets 9. Let s = total stickers. Which equation fits?", "o": ["s × 3 = 9", "s ÷ 3 = 9", "s − 3 = 9", "9 ÷ s = 3"], "a": 1, "why": "The total divided by 3 students is 9 each: s ÷ 3 = 9.", "p": 370, "ex": [4, "Write a Division Equation · p. 370"], "t": 8.0},
        {"q": "Benji rode for 3 days, an average of 48.5 miles a day. Let b = total distance. Which equation fits?", "o": ["b ÷ 3 = 48.5", "3 ÷ b = 48.5", "b + 3 = 48.5", "b − 48.5 = 3"], "a": 0, "why": "The total divided by 3 days is 48.5 miles a day.", "p": 370, "ex": [5, "Example 1 · p. 370"], "t": 8.0},
        {"q": "Solve x ÷ 4 = 6.", "o": ["1.5", "10", "24", "2"], "a": 2, "why": "Multiply each side by 4: x = 6 × 4 = 24.", "p": 371, "ex": [6, "Undo Division · p. 371"], "t": 20.6},
        {"q": "Solve x/9 = 13.", "o": ["117", "4", "22", "1 4/9"], "a": 0, "why": "Multiply each side by 9: x = 13 × 9 = 117.", "p": 372, "ex": [7, "Example 2 · p. 372"], "t": 33.5},
        {"q": "Solve c/3 = 2/5.", "o": ["2/15", "1 1/5", "5/6", "2 3/5"], "a": 1, "why": "Multiply each side by 3: c = 2/5 × 3 = 6/5 = 1 1/5.", "p": 372, "ex": [8, "Example 3 · p. 372"], "t": 33.5}
      ],
      [
        {"q": "Solve 6 = j/8.", "o": ["14", "2", "48", "3/4"], "a": 2, "why": "Multiply each side by 8: j = 6 × 8 = 48.", "p": 375, "ex": [7, "Example 2 · p. 372"], "t": 33.5},
        {"q": "Solve k/7 = 7.", "o": ["49", "1", "14", "0"], "a": 0, "why": "Multiply each side by 7: k = 49.", "p": 375, "ex": [7, "Example 2 · p. 372"], "t": 20.6},
        {"q": "Solve 9 = x/17.", "o": ["26", "153", "8", "1 8/9"], "a": 1, "why": "Multiply each side by 17: x = 9 × 17 = 153.", "p": 372, "ex": [7, "Example 2 · p. 372"], "t": 33.5},
        {"q": "Solve k/4 = 2/3.", "o": ["1/6", "8/12", "2 2/3", "4 2/3"], "a": 2, "why": "Multiply each side by 4: k = 2/3 × 4 = 8/3 = 2 2/3.", "p": 372, "ex": [8, "Example 3 · p. 372"], "t": 33.5},
        {"q": "Test Practice: Solve x/1.3 = 1.94.", "o": ["2.522", "1.492", "0.64", "3.24"], "a": 0, "why": "Multiply each side by 1.3: x = 1.94 × 1.3 = 2.522.", "p": 375, "ex": [7, "Example 2 · p. 372"], "t": 33.5}
      ],
      [
        {"q": "Dario serves 5.5-ounce chicken servings to 12 guests and 5.25-ounce fish servings to 9 guests. Which did he serve more of, and how much more?", "o": ["Fish, 18.75 oz more", "Chicken, 18.75 oz more", "Chicken, 0.25 oz more", "Chicken, 3 oz more"], "a": 1, "why": "Chicken: 5.5 × 12 = 66 oz. Fish: 5.25 × 9 = 47.25 oz. 66 − 47.25 = 18.75 oz.", "p": 373, "ex": [9, "Apply · p. 373"], "t": 20.6},
        {"q": "Marcel uses three 4.5-foot pine boards and four 3.25-foot oak boards. Which is longer in total, and by how much?", "o": ["Oak, 0.5 ft more", "Pine, 1.25 ft more", "Pine, 0.5 ft more", "They are the same"], "a": 2, "why": "Pine: 3 × 4.5 = 13.5 ft. Oak: 4 × 3.25 = 13 ft. Pine is 0.5 ft longer.", "p": 374, "ex": [9, "Apply · p. 373"], "t": 20.6},
        {"q": "50 bags of crackers (2.25 oz each) and 65 bags of pretzels (3.5 oz each) were sold. What is the difference in total ounces?", "o": ["115 oz", "112.5 oz", "227.5 oz", "1.25 oz"], "a": 0, "why": "Crackers: 50 × 2.25 = 112.5 oz. Pretzels: 65 × 3.5 = 227.5 oz. 227.5 − 112.5 = 115 oz.", "p": 376, "ex": [9, "Apply · p. 373"], "t": 20.6},
        {"q": "The ocean is 40 miles from Shawna's house. That is one fifth of the distance to the mountains, m. Solve m/5 = 40.", "o": ["8 miles", "45 miles", "200 miles", "35 miles"], "a": 2, "why": "Multiply each side by 5: m = 40 × 5 = 200 miles.", "p": 376, "ex": [7, "Example 2 · p. 372"], "t": 33.5},
        {"q": "Find the error. A student solved x/3 = 6 by dividing each side by 3 and got x = 2. What is the correct answer?", "o": ["2", "9", "3", "18"], "a": 3, "why": "To undo ÷ 3, multiply each side by 3: x = 6 × 3 = 18.", "p": 376, "ex": [6, "Undo Division · p. 371"], "t": 47.4}
      ]
    ]
  },
  {
    id: "6-6", module: 6, week: 10, title: "Inequalities", pages: "377–390", published: true,
    ican: "I can write inequalities, find their solutions and graph them on a number line.",
    video: "assets/6-6/video.mp4", poster: "assets/6-6/poster.jpg",
    slides: Array.from({ length: 12 }, (_, i) => `assets/6-6/slides/s-${String(i + 1).padStart(2, "0")}.jpg`),
    pdf: "assets/6-6/Lesson_6-6_Inequalities_Slides.pdf",
    words: [["Inequality", "المتباينة", "A math sentence with <, >, ≤ or ≥."], ["Solution", "الحل", "A value that makes the inequality true."], ["Open dot", "نقطة مفرغة", "The number is NOT included (< or >)."], ["Closed dot", "نقطة مظللة", "The number IS included (≤ or ≥)."], ["At least / at most", "على الأقل / على الأكثر", "≥ and ≤"]],
    notes: ["< less than, fewer than. ≤ at most, no more than.", "> greater than, more than. ≥ at least, no less than.", "Open dot for < or >. Closed dot for ≤ or ≥.", "Arrow left for less, right for greater.", "To find solutions, substitute. True? It is a solution."],
    quizzes: [
      [
        {"q": "You must be at least 16 years old to drive. Let a = age. Which inequality fits?", "o": ["a > 16", "a ≥ 16", "a < 16", "a ≤ 16"], "a": 1, "why": "\"At least 16\" means 16 or more: a ≥ 16.", "p": 379, "ex": [5, "Example 1 · p. 379"], "t": 8.7},
        {"q": "A hotel allows dogs that weigh less than 50 pounds. Let w = weight. Which inequality fits?", "o": ["w ≤ 50", "w > 50", "w < 50", "w ≥ 50"], "a": 2, "why": "\"Less than 50\" means 50 is not allowed: w < 50.", "p": 379, "ex": [5, "Example 1 · p. 379"], "t": 8.7},
        {"q": "Which graph shows x > 3?", "o": [{"fig": [-1, 6, [], [3, "r", true]]}, {"fig": [-1, 6, [], [3, "r", false]]}, {"fig": [-1, 6, [], [3, "l", false]]}, {"fig": [-1, 6, [], [3, "l", true]]}], "a": 1, "why": "> means an open dot at 3 (3 is not included) and an arrow to the right.", "p": 380, "ex": [6, "Graph an Inequality · p. 380"], "t": 24.1},
        {"q": "Which graph shows x < −5.75?", "o": [{"fig": [-8, 0, [], [-5.75, "r", false]]}, {"fig": [-8, 0, [], [-5.75, "l", true]]}, {"fig": [-8, 0, [], [-5.75, "l", false]]}], "a": 2, "why": "< means an open dot at −5.75 and an arrow to the left.", "p": 381, "ex": [7, "Example 2 · p. 381"], "t": 24.1},
        {"q": "Which values are solutions of a + 4 ≤ 11: 6, 7 or 8?", "o": ["6 only", "6 and 7", "7 and 8", "6, 7 and 8"], "a": 1, "why": "6 + 4 = 10 ≤ 11 and 7 + 4 = 11 ≤ 11 are true. 8 + 4 = 12 is not.", "p": 383, "ex": [8, "Example 4 · p. 383"], "t": 40.1}
      ],
      [
        {"q": "The minimum deposit for a new account is $75. Let a = the deposit. Which inequality fits?", "o": ["a ≤ 75", "a ≥ 75", "a < 75", "a > 75"], "a": 1, "why": "Minimum $75 means $75 or more: a ≥ 75.", "p": 389, "ex": [5, "Example 1 · p. 379"], "t": 8.7},
        {"q": "To win a medal, a runner's time must be less than 22 minutes. Let m = time. Which inequality fits?", "o": ["m < 22", "m ≤ 22", "m > 22", "m ≥ 22"], "a": 0, "why": "Less than 22: m < 22.", "p": 389, "ex": [5, "Example 1 · p. 379"], "t": 8.7},
        {"q": "Which graph shows b < −1.5?", "o": [{"fig": [-4, 2, [], [-1.5, "l", true]]}, {"fig": [-4, 2, [], [-1.5, "r", false]]}, {"fig": [-4, 2, [], [-1.5, "l", false]]}], "a": 2, "why": "< means an open dot at −1.5 and an arrow to the left.", "p": 389, "ex": [7, "Example 2 · p. 381"], "t": 24.1},
        {"q": "Which graph shows d ≥ 4.75?", "o": [{"fig": [1, 7, [], [4.75, "r", false]]}, {"fig": [1, 7, [], [4.75, "l", true]]}, {"fig": [1, 7, [], [4.75, "r", true]]}], "a": 2, "why": "≥ means a closed dot at 4.75 (it is included) and an arrow to the right.", "p": 389, "ex": [6, "Graph an Inequality · p. 380"], "t": 24.1},
        {"q": "Test Practice: Stanley has $18. Card packs cost $1.50 each. 18 ≥ 1.5p. What is the greatest number of packs he can buy?", "o": ["10", "12", "13", "15"], "a": 1, "why": "1.5 × 12 = 18 and 18 ≥ 18 is true. 1.5 × 13 = 19.5 is too much.", "p": 389, "ex": [9, "Example 6 · p. 385"], "t": 40.1}
      ],
      [
        {"q": "Which values are solutions of t + 7 ≤ 12: 4, 5 or 6?", "o": ["4 and 5", "5 and 6", "4 only", "4, 5 and 6"], "a": 0, "why": "4 + 7 = 11 and 5 + 7 = 12 are ≤ 12. 6 + 7 = 13 is not.", "p": 389, "ex": [8, "Example 4 · p. 383"], "t": 40.1},
        {"q": "Which value is a solution of h − 4 > 9: 12, 13 or 14?", "o": ["12", "13", "14", "13 and 14"], "a": 2, "why": "14 − 4 = 10 > 9. 13 − 4 = 9 is not greater than 9.", "p": 389, "ex": [8, "Example 4 · p. 383"], "t": 40.1},
        {"q": "Jessica has $32. Movie tickets cost $5.25 each. 32 ≥ 5.25t. What is the greatest number of tickets she can buy?", "o": ["5", "6", "7", "8"], "a": 1, "why": "5.25 × 6 = 31.50 ≤ 32. 5.25 × 7 = 36.75 is too much.", "p": 389, "ex": [9, "Example 6 · p. 385"], "t": 40.1},
        {"q": "Mr. Otey has $55. Frames cost $12.75 each. 12.75f < 55. What is the greatest number of frames he can buy?", "o": ["4", "3", "5", "43"], "a": 0, "why": "12.75 × 4 = 51 < 55. 12.75 × 5 = 63.75 is too much.", "p": 386, "ex": [9, "Example 6 · p. 385"], "t": 40.1},
        {"q": "Find the error. For \"a minimum donation of $25\", a student wrote d ≤ 25. What is correct?", "o": ["d ≤ 25 is correct", "d ≥ 25, because minimum means at least", "d < 25", "d > 25"], "a": 1, "why": "Minimum $25 means $25 or more: d ≥ 25.", "p": 390, "ex": [4, "Inequality Symbols · p. 377"], "t": 8.7}
      ]
    ]
  }
  /* TERM2 END */
];
