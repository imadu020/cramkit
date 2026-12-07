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

console.log(`\nCramKit engine tests: ${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
