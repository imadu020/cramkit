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
     Returns { cards: [{front, back, kind}], skipped: <count of non-empty lines not used>,
               duplicates: <count of cards dropped by the front de-dupe> } */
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

      // Cloze with [answer] — one card per bracket when a line has several:
      // the target bracket becomes _____, other brackets show as plain text.
      var bracketRe = /\[([^\]]{1,80})\]/g, bracketMatch, brackets = [];
      while ((bracketMatch = bracketRe.exec(line)) !== null) {
        if (clean(bracketMatch[1])) brackets.push({ text: bracketMatch[0], answer: clean(bracketMatch[1]), index: bracketMatch.index });
      }
      if (brackets.length) {
        brackets.forEach(function (target, ti) {
          var front = "", pos = 0;
          brackets.forEach(function (b, bi) {
            front += line.slice(pos, b.index) + (bi === ti ? "_____" : b.answer);
            pos = b.index + b.text.length;
          });
          front += line.slice(pos);
          cards.push({ front: clean(front), back: target.answer, kind: "cloze" });
        });
        i++; continue;
      }
      // Cloze with ____ and ":: answer"
      var cloze2 = line.match(/^(.*____.*?)::\s*(.+)$/);
      if (cloze2) { cards.push({ front: clean(cloze2[1]), back: clean(cloze2[2]), kind: "cloze" }); i++; continue; }

      // Definition: Term <sep> definition. Scan for the EARLIEST separator
      // (colon, em-dash, en-dash, or spaced hyphen) instead of excluding "-"
      // from the term, so hyphenated terms (X-ray, well-known) parse. A colon
      // with a digit on both sides is a time (10:30), never a separator.
      var def = null, candidates = [], ci;
      for (ci = 0; ci < line.length; ci++) {
        var ch = line[ci];
        if (ch === ":") {
          var timeColon = ci > 0 && ci + 1 < line.length && /\d/.test(line[ci - 1]) && /\d/.test(line[ci + 1]);
          if (!timeColon) candidates.push({ start: ci, end: ci + 1 });
        } else if (ch === "—" || ch === "–") {
          candidates.push({ start: ci, end: ci + 1 });
        } else if (ch === "-" && ci > 0 && ci + 1 < line.length && /\s/.test(line[ci - 1]) && /\s/.test(line[ci + 1])) {
          candidates.push({ start: ci - 1, end: ci + 2 });
        }
      }
      for (ci = 0; ci < candidates.length; ci++) {
        var term = clean(line.slice(0, candidates[ci].start));
        var defn = clean(line.slice(candidates[ci].end));
        if (term.length >= 2 && term.length <= 60 && defn.length >= 3) {
          if (!/^https?$/i.test(term)) def = { front: term, back: defn };
          break;
        }
      }
      if (def) {
        cards.push({ front: def.front, back: def.back, kind: "definition" });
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
    // de-duplicate identical fronts (keep first); dropped ones are counted, not silent
    var seen = {}, out = [], duplicates = 0;
    cards.forEach(function (c) {
      var k = c.front.toLowerCase();
      if (!seen[k]) { seen[k] = 1; out.push(c); } else { duplicates++; }
    });
    return { cards: out, skipped: skipped, duplicates: duplicates };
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
  function makeQuiz(cards, seed, opts) {
    var rand = mulberry32(seed == null ? 1234567 : seed);
    var types = ["mcq"];
    if (opts && Array.isArray(opts.types)) {
      var wanted = opts.types.filter(function (t) { return t === "mcq" || t === "tf" || t === "typed"; });
      if (wanted.length) types = wanted;
    }
    var backs = cards.map(function (c) { return c.back; });
    var questions = [];
    if (types.indexOf("mcq") !== -1) {
      // MCQ generation is the original algorithm, unchanged (plus type:"mcq"),
      // so the default quiz for a given seed is identical to before.
      questions = questions.concat(cards.map(function (card, idx) {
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
        return { type: "mcq", front: card.front, answer: card.back, options: options, answerIndex: options.indexOf(card.back) };
      }).filter(function (q) { return q.options.length >= 2; }));
    }
    if (types.indexOf("tf") !== -1) {
      // True/false needs at least 2 cards with different backs; a false
      // statement pairs the front with another card's (different) back.
      var distinctBacks = [];
      backs.forEach(function (b) { if (distinctBacks.indexOf(b) === -1) distinctBacks.push(b); });
      if (cards.length >= 2 && distinctBacks.length >= 2) {
        cards.forEach(function (card, idx) {
          var isTrue = rand() < 0.5;
          if (isTrue) {
            questions.push({ type: "tf", front: card.front, statement: card.front + " → " + card.back, answer: true });
          } else {
            var pool = distinctBacks.filter(function (b) { return b !== card.back; });
            var other = pool[Math.floor(rand() * pool.length)];
            questions.push({ type: "tf", front: card.front, statement: card.front + " → " + other, answer: false });
          }
        });
      }
    }
    if (types.indexOf("typed") !== -1 && cards.length >= 1) {
      cards.forEach(function (card) {
        questions.push({ type: "typed", front: card.front, answer: card.back });
      });
    }
    return questions;
  }
  /* Typed-answer grading: case-insensitive, trims, collapses internal
     whitespace, ignores trailing punctuation (.,!?). A leading "the " is
     NOT stripped. */
  function normalizeTyped(s) {
    return String(s == null ? "" : s).replace(/\s+/g, " ").trim().replace(/[.!?]+$/, "").trim().toLowerCase();
  }
  function checkTyped(input, expected) {
    return normalizeTyped(input) === normalizeTyped(expected);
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

  /* ---------- Exam-date plan ----------
     Pure forecast for a deck {cards:[{id,...}], srs:{cardId:{box,due}}}.
     examDate/now are epoch ms. */
  function planFor(deck, examDate, now) {
    var cardsArr = (deck && deck.cards) || [];
    var srs = (deck && deck.srs) || {};
    var daysLeft = Math.max(0, Math.ceil((examDate - now) / DAY));
    var newCards = 0, dueNow = 0, dueTomorrow = 0;
    cardsArr.forEach(function (c) {
      var s = srs[c.id];
      if (!s || s.box === 0) newCards++;
      if (s && s.due <= now) dueNow++;
      else if (s && s.due <= now + DAY) dueTomorrow++;
    });
    return { daysLeft: daysLeft, totalCards: cardsArr.length, newCards: newCards,
             dueNow: dueNow, dueTomorrow: dueTomorrow,
             dailyNewTarget: daysLeft > 0 ? Math.ceil(newCards / daysLeft) : newCards };
  }

  var api = { parseNotes: parseNotes, makeQuiz: makeQuiz, checkTyped: checkTyped, planFor: planFor, mulberry32: mulberry32,
              reviewCard: reviewCard, dueCards: dueCards, boxCounts: boxCounts, INTERVALS: INTERVALS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.CramKit = api;
})(typeof window !== "undefined" ? window : globalThis);
