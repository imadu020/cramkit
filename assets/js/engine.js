/* CramKit engine — turns a student's own notes into flashcards, auto-quizzes
   and a Leitner spaced-repetition schedule. Pure functions, no DOM, no network.
   Works in the browser (window.CramKit) and in Node for tests (module.exports). */
(function (global) {
  "use strict";

  function clean(s) { return String(s == null ? "" : s).replace(/\s+/g, " ").trim(); }

  /* ---------- Note parsing ----------
     Recognised patterns (checked in this order per block):
       1. Cloze:        "The capital of France is [Paris]."  -> front has _____, back = Paris
                        (also supports ____ already in the text, answer after "::" )
       2. Q/A pair:     "Q: ... " followed by "A: ..." (same line or next lines)
       3. Definition:   "Term: definition" / "Term — definition" / "Term – definition" / "Term - definition"
                        (term <= 60 chars, definition >= 3 chars)
       4. Term block:   a short line (<= 60 chars, no end punctuation) followed by a longer line.
     Returns { cards: [{front, back, kind}], skipped: <count of non-empty lines not used> } */
  function parseNotes(text) {
    var cards = [], skipped = 0;
    var raw = String(text || "").replace(/\r\n?/g, "\n");
    var lines = raw.split("\n");
    var i = 0;
    function stripBullet(l) { return l.replace(/^\s*(?:[-*•]|\d+[.)])\s+/, ""); }

    while (i < lines.length) {
      var line = clean(stripBullet(lines[i]));
      if (!line) { i++; continue; }

      // Q: ... A: ... on one line
      var qaInline = line.match(/^Q[:.)]\s*(.+?)\s*A[:.)]\s*(.+)$/i);
      if (qaInline) { cards.push({ front: clean(qaInline[1]), back: clean(qaInline[2]), kind: "qa" }); i++; continue; }

      // Q: ... then A: ... on a following line
      var qOnly = line.match(/^Q[:.)]\s*(.+)$/i);
      if (qOnly) {
        var j = i + 1, ans = "";
        while (j < lines.length && !clean(lines[j])) j++;
        if (j < lines.length) {
          var aMatch = clean(stripBullet(lines[j])).match(/^A[:.)]\s*(.+)$/i);
          if (aMatch) { ans = clean(aMatch[1]); }
        }
        if (ans) { cards.push({ front: clean(qOnly[1]), back: ans, kind: "qa" }); i = j + 1; continue; }
        skipped++; i++; continue;
      }

      // Cloze with [answer]
      var cloze = line.match(/^(.*?)\[([^\]]{1,80})\](.*)$/);
      if (cloze && clean(cloze[2])) {
        cards.push({ front: clean(cloze[1] + "_____" + cloze[3]), back: clean(cloze[2]), kind: "cloze" });
        i++; continue;
      }
      // Cloze with ____ and ":: answer"
      var cloze2 = line.match(/^(.*____.*?)::\s*(.+)$/);
      if (cloze2) { cards.push({ front: clean(cloze2[1]), back: clean(cloze2[2]), kind: "cloze" }); i++; continue; }

      // Definition: Term <sep> definition
      var def = line.match(/^([^:—–-]{2,60}?)\s*(?::|—|–|\s-\s)\s*(.{3,})$/);
      if (def && !/^https?$/i.test(clean(def[1]))) {
        cards.push({ front: clean(def[1]), back: clean(def[2]), kind: "definition" });
        i++; continue;
      }

      // Term block: short line, then a longer line as the answer
      if (line.length <= 60 && !/[.!?:;]$/.test(line) && i + 1 < lines.length) {
        var next = clean(stripBullet(lines[i + 1] || ""));
        if (next.length >= 10 && !/^Q[:.)]/i.test(next) && !/^A[:.)]/i.test(next)) {
          cards.push({ front: line, back: next, kind: "block" });
          i += 2; continue;
        }
      }
      skipped++; i++;
    }
    // de-duplicate identical fronts (keep first)
    var seen = {}, out = [];
    cards.forEach(function (c) {
      var k = c.front.toLowerCase();
      if (!seen[k]) { seen[k] = 1; out.push(c); }
    });
    return { cards: out, skipped: skipped };
  }

  /* ---------- Auto-quiz ----------
     Deterministic MCQ: for each card, the correct answer plus up to 3 distractors
     sampled from other cards' backs. `rand` is injectable for tests. */
  function mulberry32(seed) {
    var a = seed >>> 0;
    return function () {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function makeQuiz(cards, seed) {
    var rand = mulberry32(seed == null ? 1234567 : seed);
    var backs = cards.map(function (c) { return c.back; });
    return cards.map(function (card, idx) {
      var pool = backs.filter(function (b, bi) { return bi !== idx && b !== card.back; });
      // unique distractors
      var uniq = [], seen = {};
      pool.forEach(function (b) { if (!seen[b]) { seen[b] = 1; uniq.push(b); } });
      var picks = [];
      var copy = uniq.slice();
      while (picks.length < 3 && copy.length) {
        picks.push(copy.splice(Math.floor(rand() * copy.length), 1)[0]);
      }
      var options = picks.concat([card.back]);
      for (var k = options.length - 1; k > 0; k--) {
        var r = Math.floor(rand() * (k + 1)), tmp = options[k]; options[k] = options[r]; options[r] = tmp;
      }
      return { front: card.front, answer: card.back, options: options, answerIndex: options.indexOf(card.back) };
    }).filter(function (q) { return q.options.length >= 2; });
  }

  /* ---------- Leitner spaced repetition ----------
     Boxes 1..5, intervals in days [0, 1, 2, 4, 7]. State: { cardId: {box, due} } (due = epoch ms). */
  var INTERVALS = [0, 1, 2, 4, 7];
  var DAY = 86400000;
  function reviewCard(state, id, known, now) {
    var s = state[id] || { box: 1, due: 0 };
    var box = known ? Math.min(5, s.box + 1) : 1;
    state[id] = { box: box, due: now + INTERVALS[box - 1] * DAY };
    return state[id];
  }
  function dueCards(state, ids, now) {
    return ids.filter(function (id) {
      var s = state[id];
      return !s || s.due <= now;
    });
  }
  function boxCounts(state, ids) {
    var counts = [0, 0, 0, 0, 0, 0]; // index 0 = new (never reviewed)
    ids.forEach(function (id) {
      var s = state[id];
      if (!s) counts[0]++; else counts[s.box]++;
    });
    return counts;
  }

  var api = { parseNotes: parseNotes, makeQuiz: makeQuiz, mulberry32: mulberry32,
              reviewCard: reviewCard, dueCards: dueCards, boxCounts: boxCounts, INTERVALS: INTERVALS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.CramKit = api;
})(typeof window !== "undefined" ? window : globalThis);
