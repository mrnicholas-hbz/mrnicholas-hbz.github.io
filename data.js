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
    id: "4-1", module: 4, title: "Represent Integers", pages: "193–198", published: true,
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
  { id: "4-2", module: 4, title: "Opposites and Absolute Value", pages: "199–204", published: false },
  { id: "4-3", module: 4, title: "Compare and Order Integers", pages: "205–214", published: false },
  { id: "4-4", module: 4, title: "Rational Numbers", pages: "215–224", published: false },
  { id: "4-5", module: 4, title: "The Coordinate Plane", pages: "225–236", published: false },
  { id: "4-6", module: 4, title: "Graph Reflections of Points", pages: "237–244", published: false },
  { id: "4-7", module: 4, title: "Absolute Value and Distance", pages: "245–254", published: false }
];
