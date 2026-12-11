/* CramKit app — decks live only in this browser (localStorage). Nothing is uploaded. */
(function () {
  "use strict";
  var LS_KEY = "ck-decks-v1";
  var SAMPLE = [
    "Photosynthesis: the process plants use to turn sunlight, water and carbon dioxide into oxygen and glucose",
    "Mitochondria — the organelle that produces most of the cell's ATP, its energy currency",
    "Q: What is the powerhouse of the cell? A: The mitochondria",
    "The French Revolution began in [1789].",
    "Osmosis - the movement of water across a semi-permeable membrane from low to high solute concentration",
    "Pythagoras' theorem: in a right-angled triangle, a² + b² = c²"
  ].join("\n");

  function $(id) { return document.getElementById(id); }
  function uid() { return "c" + Date.now().toString(36) + Math.random().toString(36).slice(2, 7); }
  function load() { try { return JSON.parse(localStorage.getItem(LS_KEY)) || []; } catch (e) { return []; } }
  function save() { try { localStorage.setItem(LS_KEY, JSON.stringify(decks)); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (m) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]; }); }

  var decks = load();
  var currentId = decks.length ? decks[0].id : null;
  function current() { return decks.filter(function (d) { return d.id === currentId; })[0] || null; }

  /* ---------- Deck building ---------- */
  function buildDeck() {
    var text = $("notes").value;
    var res = window.CramKit.parseNotes(text);
    if (!res.cards.length) {
      $("build-msg").textContent = "No cards found in that text yet. Try one card per line — “Term: definition”, “Q: … A: …”, or hide an answer in [brackets]. You can also add cards by hand below.";
      return;
    }
    var name = $("deck-name").value.trim() || ("Deck " + (decks.length + 1));
    var deck = { id: uid(), name: name, created: Date.now(),
      cards: res.cards.map(function (c) { return { id: uid(), front: c.front, back: c.back, kind: c.kind }; }),
      srs: {}, quiz: [] };
    decks.unshift(deck); currentId = deck.id; save();
    var notes = [];
    if (res.skipped) notes.push(res.skipped + " line" + (res.skipped === 1 ? "" : "s") + " didn't match a pattern");
    if (res.duplicates) notes.push(res.duplicates + " duplicate term" + (res.duplicates === 1 ? "" : "s") + " dropped — first version kept");
    $("build-msg").textContent = "Made " + deck.cards.length + " cards." + (notes.length ? " (" + notes.join(" · ") + ".)" : "") + " Your deck is saved in this browser.";
    render();
  }

  /* ---------- Rendering ---------- */
  function render() {
    var sel = $("deck-select");
    sel.innerHTML = decks.map(function (d) { return '<option value="' + d.id + '"' + (d.id === currentId ? " selected" : "") + ">" + esc(d.name) + " (" + d.cards.length + ")</option>"; }).join("");
    var d = current();
    $("deck-area").style.display = d ? "" : "none";
    $("empty-area").style.display = d ? "none" : "";
    if (!d) return;
    $("card-list").innerHTML = d.cards.map(function (c, i) {
      return '<div class="card-row"><span class="card-n">' + (i + 1) + '</span>' +
        '<input class="f-in" data-i="' + i + '" value="' + esc(c.front) + '" aria-label="Card front">' +
        '<input class="b-in" data-i="' + i + '" value="' + esc(c.back) + '" aria-label="Card back">' +
        '<button class="star' + (c.star ? " on" : "") + '" data-i="' + i + '" aria-label="Star this card as weak" title="Star as weak">★</button>' +
        '<button class="del" data-i="' + i + '" aria-label="Delete card">×</button></div>';
    }).join("");
    var counts = window.CramKit.boxCounts(d.srs, d.cards.map(function (c) { return c.id; }));
    var now = Date.now();
    var due = window.CramKit.dueCards(d.srs, d.cards.map(function (c) { return c.id; }), now).length;
    $("srs-summary").textContent = "Review queue: " + due + " due · New " + counts[0] + " · Learning " + (counts[1] + counts[2]) + " · Strong " + (counts[3] + counts[4]) + " · Mastered " + counts[5];
    var total = d.cards.length;
    var mastery = total ? Math.round((counts[4] + counts[5]) / total * 100) : 0;
    var dueTomorrow = 0;
    d.cards.forEach(function (c) {
      var s = d.srs[c.id];
      if (s && s.due > now && s.due <= now + 86400000) dueTomorrow++;
    });
    $("progress-summary").textContent = "Mastery: " + mastery + "% · due tomorrow: " + dueTomorrow;
    renderPlan(d);
    var last = d.quiz[d.quiz.length - 1];
    $("quiz-summary").textContent = last ? ("Last quiz: " + last.score + "/" + last.total + " on " + new Date(last.at).toLocaleDateString()) : "No quiz taken on this deck yet.";
    renderPrint(d);
  }

  /* ---------- Exam-date planner (all arithmetic lives in engine planFor) ---------- */
  function renderPlan(d) {
    var input = $("exam-date"), line = $("plan-line");
    if (!input || !line) return;
    if (document.activeElement !== input) input.value = d.examDate || "";
    if (!d.examDate) {
      line.textContent = "Set your exam date and CramKit will pace the new cards for you.";
      return;
    }
    var examMs = Date.parse(d.examDate);
    if (isNaN(examMs)) { line.textContent = "Set your exam date and CramKit will pace the new cards for you."; return; }
    var plan = window.CramKit.planFor(d, examMs, Date.now());
    if (plan.daysLeft === 0) {
      line.textContent = "Exam day — just review what's due.";
    } else {
      line.textContent = "Exam in " + plan.daysLeft + " day" + (plan.daysLeft === 1 ? "" : "s") + " · " +
        plan.newCards + " new cards to learn · about " + plan.dailyNewTarget + " new cards a day + reviews (" +
        plan.dueNow + " due now, " + plan.dueTomorrow + " due tomorrow)";
    }
  }
  function renderPrint(d) {
    $("print-sheet").innerHTML =
      '<div class="print-table"><h2>' + esc(d.name) + " — CramKit print sheet</h2><table>" +
      d.cards.map(function (c, i) { return "<tr><td>" + (i + 1) + "</td><td>" + esc(c.front) + "</td><td>" + esc(c.back) + "</td></tr>"; }).join("") + "</table></div>" +
      '<div class="print-cards"><h2>' + esc(d.name) + " — cut-out flashcards (fold on the dashed line)</h2>" +
      d.cards.map(function (c) {
        return '<div class="cut-card"><div class="cut-front">' + esc(c.front) + '</div><div class="cut-back">' + esc(c.back) + "</div></div>";
      }).join("") + "</div>";
  }

  /* ---------- Study mode ---------- */
  var study = { list: [], pos: 0, flipped: false };
  function startStudy(shuffle, starredOnly) {
    var d = current(); if (!d) return;
    study.list = starredOnly ? d.cards.filter(function (c) { return c.star; }) : d.cards.slice();
    if (starredOnly && !study.list.length) { alert("No starred cards yet — tap the ★ next to a card to mark it weak."); return; }
    if (shuffle) { for (var i = study.list.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = study.list[i]; study.list[i] = study.list[j]; study.list[j] = t; } }
    study.pos = 0;
    $("study-area").style.display = "";
    $("study-done").style.display = "none";
    if (!study.list.length) {
      $("study-card").style.display = "none";
      $("study-pos").textContent = "This deck has no cards yet — add some above.";
    } else {
      $("study-card").style.display = "";
      showCard();
    }
    $("study-area").scrollIntoView({ behavior: "smooth", block: "center" });
  }
  function showCard() {
    var c = study.list[study.pos]; if (!c) return;
    study.flipped = false;
    $("study-card").classList.remove("flipped");
    var rev = $("reverse-toggle") && $("reverse-toggle").checked;
    $("study-front").textContent = rev ? c.back : c.front;
    $("study-back").textContent = rev ? c.front : c.back;
    $("study-pos").textContent = "Card " + (study.pos + 1) + " of " + study.list.length + " — tap the card to flip";
  }
  function finishStudy() {
    $("study-card").style.display = "none";
    $("study-pos").textContent = "";
    $("study-done").style.display = "";
  }

  /* ---------- Quiz mode ---------- */
  var quiz = { qs: [], pos: 0, score: 0 };
  function selectedQuizTypes() {
    var types = [];
    if ($("qt-mcq").checked) types.push("mcq");
    if ($("qt-tf").checked) types.push("tf");
    if ($("qt-typed").checked) types.push("typed");
    return types;
  }
  function startQuiz() {
    var d = current(); if (!d) return;
    var types = selectedQuizTypes();
    var fellBack = false;
    if (!types.length) { types = ["mcq"]; fellBack = true; }
    quiz.qs = window.CramKit.makeQuiz(d.cards, Date.now() % 100000, { types: types });
    if (quiz.qs.length < 1) { alert("Add at least 2 cards with different answers to run a quiz."); return; }
    quiz.pos = 0; quiz.score = 0;
    $("quiz-note").textContent = fellBack ? "No question type was selected, so this quiz is multiple choice." : "";
    $("quiz-area").style.display = ""; showQuestion();
    $("quiz-area").scrollIntoView({ behavior: "smooth", block: "center" });
  }
  function advanceQuiz(delay) {
    setTimeout(function () {
      quiz.pos++;
      if (quiz.pos < quiz.qs.length) showQuestion();
      else {
        var d = current();
        d.quiz.push({ at: Date.now(), score: quiz.score, total: quiz.qs.length }); save();
        $("quiz-q").textContent = "Quiz finished — " + quiz.score + "/" + quiz.qs.length + ".";
        $("quiz-opts").innerHTML = "";
        $("quiz-status").textContent = "";
        render();
      }
    }, delay);
  }
  function typedIsRight(input, expected) {
    if (window.CramKit.checkTyped) return window.CramKit.checkTyped(input, expected);
    var norm = function (s) { return String(s).toLowerCase().replace(/\s+/g, " ").trim().replace(/[.!?]+$/, ""); };
    return norm(input) === norm(expected);
  }
  function showQuestion() {
    var q = quiz.qs[quiz.pos];
    var type = q.type || "mcq";
    $("quiz-status").textContent = "Question " + (quiz.pos + 1) + " of " + quiz.qs.length + " · Score " + quiz.score;
    if (type === "tf") {
      $("quiz-q").textContent = q.front + " — true or false: “" + q.statement + "”";
      $("quiz-opts").innerHTML = '<button class="opt" data-v="true">True</button><button class="opt" data-v="false">False</button>';
      Array.prototype.forEach.call($("quiz-opts").children, function (btn) {
        btn.addEventListener("click", function () {
          var right = (btn.getAttribute("data-v") === "true") === q.answer;
          if (right) quiz.score++;
          btn.classList.add(right ? "right" : "wrong");
          Array.prototype.forEach.call($("quiz-opts").children, function (b) {
            b.disabled = true;
            if ((b.getAttribute("data-v") === "true") === q.answer) b.classList.add("right");
          });
          $("quiz-status").textContent = (right ? "Correct. " : "Not quite — that statement is " + (q.answer ? "true" : "false") + ". ") + "Score " + quiz.score + " of " + quiz.qs.length;
          advanceQuiz(1100);
        });
      });
      return;
    }
    if (type === "typed") {
      $("quiz-q").textContent = q.front;
      $("quiz-opts").innerHTML = '<div class="row" style="margin-top:0"><input type="text" id="typed-in" placeholder="Type the answer" autocomplete="off" style="flex:1;min-width:0"><button class="btn" id="typed-check">Check</button></div>';
      var input = $("typed-in");
      input.focus();
      var submit = function () {
        if (input.disabled) return;
        var right = typedIsRight(input.value, q.answer);
        if (right) quiz.score++;
        input.disabled = true; $("typed-check").disabled = true;
        input.classList.add(right ? "right" : "wrong");
        $("quiz-status").textContent = right ? ("Correct. Score " + quiz.score + " of " + quiz.qs.length)
          : ("Not quite — the answer is: " + q.answer + ". Score " + quiz.score + " of " + quiz.qs.length);
        advanceQuiz(right ? 1100 : 1800);
      };
      $("typed-check").addEventListener("click", submit);
      input.addEventListener("keydown", function (e) { if (e.key === "Enter") submit(); });
      return;
    }
    // Multiple choice (default)
    $("quiz-q").textContent = q.front;
    $("quiz-opts").innerHTML = q.options.map(function (o, i) { return '<button class="opt" data-i="' + i + '">' + esc(o) + "</button>"; }).join("");
    Array.prototype.forEach.call($("quiz-opts").children, function (btn) {
      btn.addEventListener("click", function () {
        var pick = parseInt(btn.getAttribute("data-i"), 10);
        var right = pick === q.answerIndex;
        if (right) quiz.score++;
        btn.classList.add(right ? "right" : "wrong");
        if (!right) $("quiz-opts").children[q.answerIndex].classList.add("right");
        Array.prototype.forEach.call($("quiz-opts").children, function (b) { b.disabled = true; });
        $("quiz-status").textContent = (right ? "Correct. " : "Not quite — the answer is highlighted. ") + "Score " + quiz.score + " of " + quiz.qs.length;
        advanceQuiz(1100);
      });
    });
  }

  /* ---------- SRS review ---------- */
  var review = { queue: [], pos: 0, shown: false };
  function startReview() {
    var d = current(); if (!d) return;
    var ids = window.CramKit.dueCards(d.srs, d.cards.map(function (c) { return c.id; }), Date.now());
    review.queue = ids.map(function (id) { return d.cards.filter(function (c) { return c.id === id; })[0]; }).filter(Boolean);
    review.pos = 0;
    if (!review.queue.length) { alert("Nothing due — every card is scheduled for later. Nice work."); return; }
    $("review-area").style.display = ""; showReview();
    $("review-area").scrollIntoView({ behavior: "smooth", block: "center" });
  }
  function showReview() {
    var c = review.queue[review.pos]; if (!c) return;
    review.shown = false;
    $("review-card").textContent = c.front;
    $("review-pos").textContent = "Review " + (review.pos + 1) + " of " + review.queue.length + " — recall the answer, then reveal";
    $("review-btns").style.display = "none";
  }

  /* ---------- Read aloud (on-device speech synthesis) ---------- */
  function speak(text) {
    if (!("speechSynthesis" in window)) { alert("Read-aloud is not supported in this browser."); return; }
    window.speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(text);
    window.speechSynthesis.speak(u);
  }

  /* ---------- Match game ---------- */
  var match = { tiles: [], first: null, matched: 0, pairs: 0, started: 0, timer: null, tries: 0 };
  function startMatch() {
    var d = current(); if (!d) return;
    if (d.cards.length < 3) { alert("Add at least 3 cards to play Match."); return; }
    var m = window.CramKit.makeMatch(d.cards, Date.now() % 100000, 6);
    match.tiles = m.tiles; match.pairs = m.pairs; match.matched = 0; match.first = null; match.tries = 0;
    match.started = Date.now();
    $("match-area").style.display = "";
    $("match-grid").innerHTML = m.tiles.map(function (t, i) {
      return '<button class="match-tile" data-i="' + i + '">' + esc(t.text) + "</button>";
    }).join("");
    clearInterval(match.timer);
    var tick = function () {
      $("match-status").textContent = match.matched + " of " + match.pairs + " pairs · " +
        Math.floor((Date.now() - match.started) / 1000) + "s · " + match.tries + " tries";
    };
    tick(); match.timer = setInterval(tick, 500);
    $("match-area").scrollIntoView({ behavior: "smooth", block: "center" });
  }

  /* ---------- Wiring ---------- */
  document.addEventListener("DOMContentLoaded", function () {
    $("sample-btn").addEventListener("click", function () { $("notes").value = SAMPLE; $("notes").focus(); });
    $("build-btn").addEventListener("click", buildDeck);
    $("deck-select").addEventListener("change", function () { currentId = this.value; render(); });
    $("card-list").addEventListener("change", function (e) {
      var d = current(); if (!d) return;
      var i = parseInt(e.target.getAttribute("data-i"), 10);
      if (e.target.classList.contains("f-in")) d.cards[i].front = e.target.value;
      if (e.target.classList.contains("b-in")) d.cards[i].back = e.target.value;
      save(); renderPrint(d);
    });
    $("card-list").addEventListener("click", function (e) {
      if (!e.target.classList.contains("del")) return;
      var d = current(); var i = parseInt(e.target.getAttribute("data-i"), 10);
      delete d.srs[d.cards[i].id]; d.cards.splice(i, 1); save(); render();
    });
    $("add-card").addEventListener("click", function () {
      var d = current(); if (!d) return;
      d.cards.push({ id: uid(), front: "New question", back: "New answer", kind: "manual" }); save(); render();
    });
    $("delete-deck").addEventListener("click", function () {
      if (!confirm("Delete this deck from this browser?")) return;
      decks = decks.filter(function (d) { return d.id !== currentId; });
      currentId = decks.length ? decks[0].id : null; save(); render();
    });
    $("export-btn").addEventListener("click", function () {
      var d = current(); if (!d) return;
      var blob = new Blob([JSON.stringify(d, null, 2)], { type: "application/json" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = d.name.replace(/[^\w-]+/g, "-").toLowerCase() + "-cramkit-deck.json";
      document.body.appendChild(a); a.click(); a.remove();
      if (window.noteGenuineDownload) window.noteGenuineDownload();
    });
    $("import-file").addEventListener("change", function () {
      var f = this.files[0]; if (!f) return;
      var r = new FileReader();
      r.onload = function () {
        var text = String(r.result);
        try {
          var d = JSON.parse(text);
          if (!d.cards || !Array.isArray(d.cards)) throw new Error("bad deck");
          d.id = uid(); d.srs = d.srs || {}; d.quiz = d.quiz || [];
          d.cards.forEach(function (c) { if (!c.id) c.id = uid(); });
          decks.unshift(d); currentId = d.id; save(); render();
          return;
        } catch (e) { /* not JSON — try CSV/TSV/pipe, then plain notes */ }
        var res = window.CramKit.parseDelimited(text);
        if (res.cards.length < 1) res = window.CramKit.parseNotes(text);
        if (!res.cards.length) { alert("No flashcards found in that file. CSV/TSV needs front,back columns; notes need “Term: definition” lines."); return; }
        var deck = { id: uid(), name: f.name.replace(/\.[^.]+$/, "") || "Imported deck", created: Date.now(),
          cards: res.cards.map(function (c) { return { id: uid(), front: c.front, back: c.back, kind: c.kind }; }),
          srs: {}, quiz: [] };
        decks.unshift(deck); currentId = deck.id; save(); render();
        $("build-msg").textContent = "Imported " + deck.cards.length + " cards from " + f.name + "." +
          (res.skipped ? " (" + res.skipped + " rows skipped.)" : "");
      };
      r.readAsText(f);
    });
    $("print-btn").addEventListener("click", function () { window.print(); });
    $("study-btn").addEventListener("click", function () { startStudy(false); });
    $("shuffle-btn").addEventListener("click", function () { startStudy(true); });
    $("study-card").addEventListener("click", function () {
      var c = study.list[study.pos]; if (!c) return;
      study.flipped = !study.flipped;
      $("study-card").classList.toggle("flipped", study.flipped);
    });
    $("study-next").addEventListener("click", function () {
      if (!study.list.length) return;
      if (study.pos < study.list.length - 1) { study.pos++; showCard(); }
      else finishStudy();
    });
    $("study-prev").addEventListener("click", function () {
      if (!study.list.length) return;
      if (study.pos > 0) { study.pos--; showCard(); }
      else $("study-pos").textContent = "Card 1 of " + study.list.length + " — you're on the first card. Tap the card to flip";
    });
    $("study-again-shuffle").addEventListener("click", function () { startStudy(true); });
    $("study-to-quiz").addEventListener("click", startQuiz);
    $("study-to-review").addEventListener("click", startReview);
    $("exam-date").addEventListener("change", function () {
      var d = current(); if (!d) return;
      d.examDate = this.value || null; save(); renderPlan(d);
    });
    $("quiz-btn").addEventListener("click", startQuiz);
    $("review-btn").addEventListener("click", startReview);
    $("review-card").addEventListener("click", function () {
      var c = review.queue[review.pos]; if (!c || review.shown) return;
      review.shown = true; $("review-card").textContent = c.front + "\n—\n" + c.back;
      $("review-btns").style.display = "";
    });
    function grade(known) {
      var d = current(); var c = review.queue[review.pos]; if (!d || !c) return;
      window.CramKit.reviewCard(d.srs, c.id, known, Date.now()); save();
      review.pos++;
      if (review.pos < review.queue.length) showReview();
      else { $("review-area").style.display = "none"; render(); alert("Review done. Cards you knew move up a box; cards you missed drop back to Box 1 and are due again straight away — later the same day."); }
    }
    $("know-btn").addEventListener("click", function () { grade(true); });
    $("dontknow-btn").addEventListener("click", function () { grade(false); });

    /* Live preview count while typing/pasting */
    var preview = function () {
      var el = $("preview-msg"); if (!el) return;
      var t = $("notes").value;
      if (!t.trim()) { el.textContent = ""; return; }
      var n = window.CramKit.parseNotes(t).cards.length;
      el.textContent = n ? ("≈ " + n + " card" + (n === 1 ? "" : "s") + " detected — press “Make my deck”.") : "No cards detected yet — try “Term: definition” lines.";
    };
    $("notes").addEventListener("input", preview);

    /* Drop a .txt/.csv/.tsv notes file onto the box */
    var notesEl = $("notes");
    ["dragover", "dragenter"].forEach(function (ev) {
      notesEl.addEventListener(ev, function (e) { e.preventDefault(); notesEl.classList.add("dropping"); });
    });
    ["dragleave", "drop"].forEach(function (ev) {
      notesEl.addEventListener(ev, function (e) { e.preventDefault(); notesEl.classList.remove("dropping"); });
    });
    notesEl.addEventListener("drop", function (e) {
      var f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
      if (!f) return;
      var r = new FileReader();
      r.onload = function () { notesEl.value = String(r.result); preview(); notesEl.focus(); };
      r.readAsText(f);
    });

    /* Star weak cards */
    $("card-list").addEventListener("click", function (e) {
      if (!e.target.classList.contains("star")) return;
      var d = current(); if (!d) return;
      var i = parseInt(e.target.getAttribute("data-i"), 10);
      d.cards[i].star = !d.cards[i].star; save(); render();
    });
    if ($("study-starred-btn")) $("study-starred-btn").addEventListener("click", function () { startStudy(true, true); });
    if ($("reverse-toggle")) $("reverse-toggle").addEventListener("change", function () {
      if ($("study-area").style.display !== "none" && study.list.length) showCard();
    });

    /* Read aloud */
    if ($("speak-study")) $("speak-study").addEventListener("click", function () {
      var c = study.list[study.pos]; if (c) speak(study.flipped ? $("study-back").textContent : $("study-front").textContent);
    });
    if ($("speak-review")) $("speak-review").addEventListener("click", function () {
      var c = review.queue[review.pos]; if (c) speak(review.shown ? c.front + ". " + c.back : c.front);
    });

    /* CSV / TSV export (Anki + Quizlet importable) — genuine downloads */
    function download(name, text, type) {
      var blob = new Blob([text], { type: type });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob); a.download = name;
      document.body.appendChild(a); a.click(); a.remove();
      if (window.noteGenuineDownload) window.noteGenuineDownload();
    }
    function slug(d) { return d.name.replace(/[^\w-]+/g, "-").toLowerCase(); }
    if ($("export-csv-btn")) $("export-csv-btn").addEventListener("click", function () {
      var d = current(); if (d) download(slug(d) + "-flashcards.csv", window.CramKit.toCSV(d.cards), "text/csv");
    });
    if ($("export-tsv-btn")) $("export-tsv-btn").addEventListener("click", function () {
      var d = current(); if (d) download(slug(d) + "-anki-quizlet.tsv", window.CramKit.toTSV(d.cards), "text/tab-separated-values");
    });
    if ($("print-cards-btn")) $("print-cards-btn").addEventListener("click", function () {
      document.body.classList.add("print-mode-cards");
      window.print();
      setTimeout(function () { document.body.classList.remove("print-mode-cards"); }, 500);
    });

    /* Match game */
    if ($("match-btn")) $("match-btn").addEventListener("click", startMatch);
    if ($("match-grid")) $("match-grid").addEventListener("click", function (e) {
      var btn = e.target.closest(".match-tile"); if (!btn || btn.disabled) return;
      var tile = match.tiles[parseInt(btn.getAttribute("data-i"), 10)];
      if (!match.first) { match.first = { btn: btn, tile: tile }; btn.classList.add("picked"); return; }
      if (match.first.btn === btn) { btn.classList.remove("picked"); match.first = null; return; }
      match.tries++;
      var first = match.first; match.first = null;
      if (first.tile.pair === tile.pair && first.tile.side !== tile.side) {
        [first.btn, btn].forEach(function (b) { b.disabled = true; b.classList.remove("picked"); b.classList.add("matched"); });
        match.matched++;
        if (match.matched === match.pairs) {
          clearInterval(match.timer);
          var secs = Math.floor((Date.now() - match.started) / 1000);
          $("match-status").textContent = "All " + match.pairs + " pairs matched in " + secs + "s with " + match.tries + " tries. Play again for a new shuffle.";
        }
      } else {
        btn.classList.add("wrong");
        setTimeout(function () { first.btn.classList.remove("picked"); btn.classList.remove("wrong"); }, 450);
      }
    });

    /* Keyboard: space flips, arrows move (study mode, not while typing) */
    document.addEventListener("keydown", function (e) {
      if ($("study-area").style.display === "none" || !study.list.length) return;
      var tag = (document.activeElement || {}).tagName;
      if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
      if (e.code === "Space") { e.preventDefault(); $("study-card").click(); }
      else if (e.key === "ArrowRight") $("study-next").click();
      else if (e.key === "ArrowLeft") $("study-prev").click();
    });
    render();
  });
})();
