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
        { q: "Which number is neither positive nor negative?", o: ["−1", "0", "1", "10"], a: 1,
          why: "Zero is not less than 0 and not greater than 0. So it is neither.", p: 193, ex: EX41.big, t: T41.big },
        { q: "A football team has a 10-yard loss in one play. Which integer shows this?", o: ["10", "−10", "0", "−1"], a: 1,
          why: "Loss means negative. So the integer is −10.", p: 194, ex: EX41.ex1, t: T41.football },
        { q: "In the football example, what does 0 mean?", o: ["The team lost 10 yards", "No yards gained and no yards lost", "The team won", "10 yards gained"], a: 1,
          why: "0 is the middle: no yards gained and no yards lost.", p: 194, ex: EX41.ex1, t: T41.football },
        { q: "Death Valley is 282 feet below sea level. Which integer shows this?", o: ["282", "−282", "0", "−28"], a: 1,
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
  { id: "4-4", module: 4, week: 2, title: "Rational Numbers", pages: "215–224", published: false },
  { id: "4-5", module: 4, week: 2, title: "The Coordinate Plane", pages: "225–236", published: false },
  { id: "4-6", module: 4, week: 3, title: "Graph Reflections of Points", pages: "237–244", published: false },
  { id: "4-7", module: 4, week: 3, title: "Absolute Value and Distance", pages: "245–254", published: false }
];
