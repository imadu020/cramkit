// CramKit engine tests — node tests/run_tests.mjs
import { createRequire } from "module";
const require = createRequire(import.meta.url);
const E = require("../assets/js/engine.js");

let pass = 0, fail = 0;
function eq(name, got, want) {
  const ok = JSON.stringify(got) === JSON.stringify(want);
  if (ok) { pass++; } else { fail++; console.log("FAIL", name, "got", JSON.stringify(got), "want", JSON.stringify(want)); }
}
function ok(name, cond) { if (cond) pass++; else { fail++; console.log("FAIL", name); } }

// --- Parsing: definitions ---
let r = E.parseNotes("Photosynthesis: the process plants use to make food");
eq("definition count", r.cards.length, 1);
eq("definition front", r.cards[0].front, "Photosynthesis");
eq("definition kind", r.cards[0].kind, "definition");

// em dash + bullet + hyphen forms
r = E.parseNotes("- Mitochondria — the powerhouse of the cell\n* Osmosis - movement of water");
eq("dash forms", r.cards.map(c => c.front), ["Mitochondria", "Osmosis"]);

// Q/A inline and split
r = E.parseNotes("Q: Capital of France? A: Paris\nQ: 2 + 2?\nA: 4");
eq("qa count", r.cards.length, 2);
eq("qa split back", r.cards[1].back, "4");

// Cloze [answer]
r = E.parseNotes("The French Revolution began in [1789].");
eq("cloze back", r.cards[0].back, "1789");
ok("cloze front blanked", r.cards[0].front.includes("_____") && !r.cards[0].front.includes("1789"));

// Cloze ____ with :: answer
r = E.parseNotes("Water is made of hydrogen and ____. :: oxygen");
eq("cloze2 back", r.cards[0].back, "oxygen");

// Term block
r = E.parseNotes("Evaporation\nThe process by which water turns into vapour and rises into the air.");
eq("block kind", r.cards[0].kind, "block");

// Skipped lines + dedupe
r = E.parseNotes("just a random sentence with nothing useful in it at all\nTerm: one\nTerm: one");
eq("dedupe", r.cards.length, 1);
ok("skipped counted", r.skipped >= 1);

// Sample notes from the app produce 6 cards
const SAMPLE = [
  "Photosynthesis: the process plants use to turn sunlight, water and carbon dioxide into oxygen and glucose",
  "Mitochondria — the organelle that produces most of the cell's ATP, its energy currency",
  "Q: What is the powerhouse of the cell? A: The mitochondria",
  "The French Revolution began in [1789].",
  "Osmosis - the movement of water across a semi-permeable membrane from low to high solute concentration",
  "Pythagoras' theorem: in a right-angled triangle, a² + b² = c²"
].join("\n");
r = E.parseNotes(SAMPLE);
eq("sample cards", r.cards.length, 6);

// --- Quiz ---
const cards = [
  { front: "A?", back: "alpha" }, { front: "B?", back: "beta" },
  { front: "C?", back: "gamma" }, { front: "D?", back: "delta" }
];
const quiz = E.makeQuiz(cards, 42);
eq("quiz length", quiz.length, 4);
ok("quiz options contain answer", quiz.every(q => q.options[q.answerIndex] === q.answer && q.options.length === 4));
ok("quiz deterministic", JSON.stringify(E.makeQuiz(cards, 42)) === JSON.stringify(quiz));
eq("quiz too-small deck", E.makeQuiz([{ front: "x", back: "y" }], 1).length, 0);

// --- Leitner SRS ---
let state = {};
const now = 1700000000000;
E.reviewCard(state, "a", true, now);
eq("box after known", state.a.box, 2);
eq("due after known", state.a.due, now + 1 * 86400000);
E.reviewCard(state, "a", true, now);
eq("box 3", state.a.box, 3);
E.reviewCard(state, "a", false, now);
eq("miss resets to box 1, due now", [state.a.box, state.a.due], [1, now]);
eq("due includes new + due", E.dueCards(state, ["a", "b"], now), ["a", "b"]);
eq("not due before its time", E.dueCards(state, ["a"], now - 1).length, 0); // a.due == now, not yet due at now-1
eq("box counts", E.boxCounts(state, ["a", "b"]), [1, 1, 0, 0, 0, 0]);

// --- A: hyphenated terms parse in all 4 definition formats ---
r = E.parseNotes("X-ray: a form of radiation");
eq("hyphen colon front", r.cards.map(c => c.front), ["X-ray"]);
r = E.parseNotes("well-known — famous and widely recognised");
eq("hyphen em-dash front", r.cards.map(c => c.front), ["well-known"]);
r = E.parseNotes("mother-in-law – the mother of a spouse");
eq("hyphen en-dash front", r.cards.map(c => c.front), ["mother-in-law"]);
r = E.parseNotes("follow-up - a check on progress");
eq("hyphen spaced-hyphen front", r.cards.map(c => c.front), ["follow-up"]);
r = E.parseNotes("X-ray: a form of radiation\nwell-known — famous and widely recognised\nmother-in-law – the mother of a spouse\nfollow-up - a check on progress");
eq("hyphen all formats count", r.cards.length, 4);
eq("hyphen all formats kind", r.cards.map(c => c.kind), ["definition", "definition", "definition", "definition"]);

// --- B: duplicates counted, first kept ---
r = E.parseNotes("Term: one\nTERM: two");
eq("duplicates count", r.duplicates, 1);
eq("duplicates keep first", [r.cards.length, r.cards[0].back], [1, "one"]);
r = E.parseNotes("Term: one");
eq("no duplicates", r.duplicates, 0);

// --- C: time-colon guard (no card mangled at the time colon) ---
r = E.parseNotes("Meeting at 10:30 in the morning: bring notes");
ok("time-colon no mangled front", r.cards.every(c => c.front !== "Meeting at 10"));
ok("time-colon sane split or skipped",
  r.cards.length === 0 || (r.cards.length === 1 && r.cards[0].front === "Meeting at 10:30 in the morning" && r.cards[0].back === "bring notes"));

// --- D: multi-cloze — one card per bracket ---
r = E.parseNotes("The capital of France is [Paris] and the capital of Spain is [Madrid].");
eq("multi-cloze count", r.cards.length, 2);
eq("multi-cloze backs", r.cards.map(c => c.back), ["Paris", "Madrid"]);
eq("multi-cloze fronts", r.cards.map(c => c.front), [
  "The capital of France is _____ and the capital of Spain is Madrid.",
  "The capital of France is Paris and the capital of Spain is _____."
]);
eq("multi-cloze kinds", r.cards.map(c => c.kind), ["cloze", "cloze"]);

// --- E: quiz TF + typed types ---
ok("mcq default type field", quiz.every(q => q.type === "mcq"));
const tf = E.makeQuiz(cards, 7, { types: ["tf"] });
eq("tf count", tf.length, 4);
ok("tf all typed tf", tf.every(q => q.type === "tf"));
ok("tf deterministic", JSON.stringify(E.makeQuiz(cards, 7, { types: ["tf"] })) === JSON.stringify(tf));
ok("tf has true and false", tf.some(q => q.answer === true) && tf.some(q => q.answer === false));
ok("tf answer flags correct", tf.every(q => {
  const card = cards.find(c => c.front === q.front);
  const shownBack = q.statement.slice(q.front.length + 3); // after "front → "
  return q.answer ? shownBack === card.back : (shownBack !== card.back && cards.some(c => c.front !== q.front && c.back === shownBack));
}));
eq("tf too few distinct backs", E.makeQuiz([{ front: "x", back: "same" }, { front: "y", back: "same" }], 1, { types: ["tf"] }).length, 0);
const typed = E.makeQuiz(cards, 3, { types: ["typed"] });
eq("typed count", typed.length, 4);
ok("typed shape", typed.every((q, i) => q.type === "typed" && q.front === cards[i].front && q.answer === cards[i].back));
ok("checkTyped case", E.checkTyped("  PARIS ", "Paris"));
ok("checkTyped extra spaces", E.checkTyped("new   york", "New York"));
ok("checkTyped trailing period", E.checkTyped("Paris.", "Paris"));
ok("checkTyped trailing punctuation", E.checkTyped("Paris?!", "Paris"));
ok("checkTyped wrong rejected", !E.checkTyped("London", "Paris"));
ok("checkTyped leading 'the' not stripped", !E.checkTyped("Hague", "The Hague"));

// --- F: planFor on a hand-computed fixture ---
const P_NOW = 1700000000000, P_DAY = 86400000;
const planDeck = {
  cards: [{ id: "a" }, { id: "b" }, { id: "c" }, { id: "d" }, { id: "e" }, { id: "f" }, { id: "g" }],
  srs: {
    a: { box: 1, due: P_NOW },                    // due now
    b: { box: 2, due: P_NOW + P_DAY },            // due tomorrow (boundary, inclusive)
    c: { box: 3, due: P_NOW + P_DAY + 1 },        // neither
    d: { box: 0, due: P_NOW + 2 * P_DAY },        // new (box 0)
    // e, f: no SRS entry -> new
    g: { box: 1, due: P_NOW - 1000 }              // due now (overdue)
  }
};
eq("planFor fixture", E.planFor(planDeck, P_NOW + 6 * P_DAY, P_NOW),
  { daysLeft: 6, totalCards: 7, newCards: 3, dueNow: 2, dueTomorrow: 1, dailyNewTarget: 1 });
eq("planFor exam passed", E.planFor(planDeck, P_NOW - P_DAY, P_NOW),
  { daysLeft: 0, totalCards: 7, newCards: 3, dueNow: 2, dueTomorrow: 1, dailyNewTarget: 3 });


// --- G: delimited paste (pipe / tab = Quizlet export) ---
r = E.parseNotes("hola | hello\nCapital of France\tParis\nOsmosis: movement of water");
eq("pipe+tab+def count", r.cards.length, 3);
eq("pipe pair", [r.cards[0].front, r.cards[0].back], ["hola", "hello"]);
eq("tab pair", [r.cards[1].front, r.cards[1].back], ["Capital of France", "Paris"]);

// --- H: CSV/TSV import + export round-trip ---
r = E.parseDelimited('front,back\n"What is H2O, exactly?","Water, mostly"\nCapital of France,Paris\nbadrow');
eq("csv count", r.cards.length, 2);
eq("csv quoted commas", [r.cards[0].front, r.cards[0].back], ["What is H2O, exactly?", "Water, mostly"]);
eq("csv skipped", r.skipped, 1);
r = E.parseDelimited("term\tdefinition\nhola\thello\ngracias\tthank you");
eq("tsv header skipped", r.cards.map(c => c.front), ["hola", "gracias"]);
const rt = E.parseDelimited(E.toCSV(cards));
eq("csv round-trip", rt.cards.map(c => [c.front, c.back]), cards.map(c => [c.front, c.back]));
const rt2 = E.parseDelimited(E.toTSV(cards));
eq("tsv round-trip", rt2.cards.map(c => [c.front, c.back]), cards.map(c => [c.front, c.back]));
ok("csv escapes quotes", E.toCSV([{front:'say "hi"', back:"x"}]).includes('"say ""hi"""'));

// --- I: match game ---
const m = E.makeMatch(cards, 5, 3);
eq("match pairs", m.pairs, 3);
eq("match tiles", m.tiles.length, 6);
ok("match each pair once per side", [0,1,2].every(i =>
  m.tiles.filter(t => t.pair === i && t.side === "front").length === 1 &&
  m.tiles.filter(t => t.pair === i && t.side === "back").length === 1));
ok("match deterministic", JSON.stringify(E.makeMatch(cards, 5, 3)) === JSON.stringify(m));
eq("match caps at deck size", E.makeMatch(cards, 5, 99).pairs, 4);

console.log(`\nCramKit engine tests: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
