/* Grade 6 Math — lesson data. To publish a new lesson: fill its entry and set published: true.
   Quiz levels: 0 Warm-Up (green, the book's worked examples), 1 Test Ready (yellow, the book's Practice = test style),
   2 Boss Level (red, the book's Apply). Warm-Up + Test Ready unlock the next lesson; Boss Level is optional (trophy).
   Each question: q, o (options: text, or {fig:[lo,hi,[dots]]}), a (answer index), why, p (book page),
   ex: [slide number, label] for "See the example", t: video time for "Watch that part again". */
const MODULES = [
  { n: 4, title: "Integers, Rational Numbers, and the Coordinate Plane", pages: "191–258", open: true },
  { n: 5, title: "Numerical and Algebraic Expressions", pages: "259–332", open: false },
  { n: 6, title: "Equations and Inequalities", pages: "333–394", open: false }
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
  }
];
