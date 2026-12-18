#!/usr/bin/env python3
"""CramKit — paste your notes, get flashcards, auto-quizzes and a spaced-repetition plan.
Static build, fleet pattern. Colour #AD1457 (hard raspberry) on white.
Everything runs in the visitor's browser — notes never leave the device.
11 Dec 2026: enhancement + SEO/query pass — CSV/TSV/pipe import-export, Match game,
reverse/starred study, read-aloud, cut-out print cards, 7 query-led tool pages."""
import datetime
import json
import os

BASE = "https://cramkit.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "11 December 2026"
INDEXNOW_KEY = "bc14565c4bbdc78905aa59b4a6c2a00d"

NAV = [("Flashcard maker", "/flashcard-maker/"), ("Quiz maker", "/quiz-maker-from-notes/"),
       ("Study guide", "/guide/"), ("About", "/about/")]

HONEST = ("CramKit builds cards with patterns from your own text — it is not AI, and it never "
          "uploads your notes. Decks live only in this browser. Messy notes make messy cards, "
          "which is why every card is editable.")

SIBLINGS = [
    ("Test Arena", "https://test-arena-1nz.pages.dev"),
    ("Word Solver", "https://word-solver-94j.pages.dev"),
    ("Times Tables World", "https://times-tables-world.pages.dev"),
    ("Can Dogs Eat?", "https://can-dogs-eat.pages.dev"),
    ("Verb Conjugator", "https://verb-conjugator.pages.dev"),
    ("Typing Test Hub", "https://typingtesthub.pages.dev"),
    ("ScholarPath", "https://web.scholarpath.workers.dev"),
]

TOOL_PAGES = [
    ("Free flashcard maker", "/flashcard-maker/", "Make flashcards online from your notes — no sign-up, no card limit."),
    ("Quiz maker from notes", "/quiz-maker-from-notes/", "Turn a deck into multiple-choice, true/false and typed-answer quizzes."),
    ("Spaced repetition flashcards", "/spaced-repetition-flashcards/", "The 5-box Leitner schedule that brings cards back before you forget."),
    ("Printable flashcards", "/printable-flashcards/", "Print a Q/A sheet or cut-out fold-over cards for paper revision."),
    ("Import CSV / Quizlet / Anki", "/import-flashcards-csv/", "Bring decks in as CSV, TSV or pasted Quizlet export; export back out."),
    ("Flashcard match game", "/flashcard-match-game/", "Match fronts to backs against the clock — a fast final check."),
    ("Exam study planner", "/exam-study-planner/", "How many new cards a day to finish before your exam date."),
    ("Free Quizlet alternative", "/quizlet-alternative/", "No account, no credits, no caps — an honest side-by-side."),
    ("How many flashcards per day?", "/how-many-flashcards-per-day/", "Daily-load calculator: new cards in, peak reviews and minutes out."),
    ("Does spaced repetition work?", "/does-spaced-repetition-work/", "The evidence, the Leitner boxes, and honest limits."),
]


def head(title, desc, path, ld_extra="", noindex=False):
    url = BASE + path
    ld = '' if noindex else ('<script type="application/ld+json">'
                             '{"@context":"https://schema.org","@type":"WebSite","name":"CramKit","url":"' + BASE + '/","publisher":{"@type":"Organization","name":"CramKit","logo":{"@type":"ImageObject","url":"' + BASE + '/logo.png"}}}</script>')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta property="og:type" content="website">
<meta property="og:site_name" content="CramKit">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="CramKit — free flashcards, quizzes and spaced repetition from your own notes">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="theme-color" content="#4527a0">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18">
{ld}
{ld_extra}
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
"""


def header():
    links = "".join(f'<a href="{href}">{label}</a>' for label, href in NAV)
    return f"""<header class="site"><div class="wrap">
<a class="logo" href="/">Cram<span>Kit</span></a>
<nav class="main">{links}</nav>
</div></header>
"""


def footer():
    sib = " · ".join(f'<a href="{u}">{n}</a>' for n, u in SIBLINGS)
    tools = " · ".join(f'<a href="{u}">{n}</a>' for n, u, _ in TOOL_PAGES)
    return f"""<footer class="site"><div class="wrap">
<p><strong>CramKit</strong> — free flashcards, quizzes and spaced repetition from your own notes.
No sign-up. No credits. Nothing uploaded.</p>
<p class="fleet">Study tools: {tools} · <a href="/guide/">Study guide</a></p>
<p class="fleet">More free tools: {sib}</p>
<p>© 2026 CramKit · <a href="/privacy/">Privacy</a> · <a href="/about/">About</a></p>
</div></footer>
<script src="/assets/js/ads.js?v=2"></script>
</body>
</html>
"""


def ad_slot(name):
    return f'<div class="ad-slot" data-ad-slot="{name}"></div>'


def faq_ld(pairs):
    return ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs],
    }) + '</script>')


def faq_html(pairs):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in pairs)
    return f'<section class="faq"><h2>Frequently asked questions</h2>{items}</section>'


def app_ld(path, name, desc):
    return ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "WebApplication", "name": name,
        "url": BASE + path, "applicationCategory": "EducationalApplication",
        "operatingSystem": "Any", "browserRequirements": "Requires a web browser",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "description": desc}) + '</script>')


def tool_grid(exclude=""):
    cards = "".join(
        f'<a class="tool-card" href="{u}"><strong>{n}</strong><span>{d}</span></a>'
        for n, u, d in TOOL_PAGES if u != exclude)
    return f'<section><h2>More free study tools</h2><div class="tool-grid">{cards}</div></section>'

# The full working tool — shared by the homepage and every query-led tool page,
# so each landing page is a real tool, never a doorway. Decks are shared across
# pages (same origin localStorage).
TOOL_BODY = f"""
<section id="maker" style="padding-top:26px">
<div class="tool">
<label for="notes">Your notes — one card per line works best (see the <a href="/guide/">formats guide</a>). You can also drop a .txt, .csv or .tsv file here.</label>
<textarea id="notes" placeholder="Photosynthesis: the process plants use to turn sunlight, water and carbon dioxide into oxygen and glucose&#10;Q: What is the powerhouse of the cell? A: The mitochondria&#10;The French Revolution began in [1789].&#10;hola | hello"></textarea>
<p id="preview-msg" role="status"></p>
<div class="row">
<input type="text" id="deck-name" aria-label="Deck name (optional)" placeholder="Deck name (optional)" size="24">
<button class="btn" id="build-btn">Make my deck</button>
<button class="btn ghost" id="sample-btn">Try sample notes</button>
</div>
<p class="msg" id="build-msg" role="status"></p>
</div>

<div class="row" style="margin-top:22px">
<label for="deck-select" style="font-weight:700">Your decks (saved in this browser):</label>
<select id="deck-select"></select>
<label class="btn ghost small" for="import-file" style="cursor:pointer">Import deck / CSV / TSV</label>
<input type="file" id="import-file" accept="application/json,.json,.csv,.tsv,.txt,text/csv,text/tab-separated-values,text/plain" style="display:none">
</div>
<p id="empty-area" class="sub">No decks yet — paste notes above and make your first one.</p>

<div id="deck-area" style="display:none">
<h2 style="margin-top:26px">Your cards</h2>
<p class="small">Edit any card inline. Tap ★ to star a weak card, then study starred cards only.</p>
<div id="card-list"></div>
<div class="row">
<button class="btn ghost small" id="add-card">+ Add a card</button>
<button class="btn ghost small" id="export-btn">Export deck (JSON)</button>
<button class="btn ghost small" id="export-csv-btn">Export CSV</button>
<button class="btn ghost small" id="export-tsv-btn">Export for Anki / Quizlet (TSV)</button>
<button class="btn ghost small" id="print-btn">Print Q/A sheet</button>
<button class="btn ghost small" id="print-cards-btn">Print cut-out cards</button>
<button class="btn ghost small" id="delete-deck">Delete deck</button>
</div>

<h2 style="margin-top:34px">Study</h2>
<p class="sub" id="srs-summary"></p>
<p class="sub" id="progress-summary" title="Mastery = the share of this deck's cards sitting in Leitner boxes 4–5 (strong + mastered)"></p>
<div class="planner">
<label for="exam-date">My exam is on</label>
<input type="date" id="exam-date">
<p class="sub" id="plan-line"></p>
</div>
<div class="row">
<button class="btn" id="study-btn">Flip through cards</button>
<button class="btn ghost" id="shuffle-btn">Shuffle &amp; study</button>
<button class="btn ghost" id="study-starred-btn">Study ★ starred</button>
<button class="btn ghost" id="review-btn">Start review queue</button>
<label class="chip"><input type="checkbox" id="reverse-toggle"> Reverse cards (answer first)</label>
</div>
<div id="study-area" style="display:none;margin-top:18px">
<div class="flashcard" id="study-card" title="Tap to flip"><div class="fc-inner"><div class="fc-face fc-front" id="study-front"></div><div class="fc-face fc-back" id="study-back"></div></div></div>
<p class="small" id="study-pos"></p>
<div class="row"><button class="btn ghost small" id="study-prev">← Prev</button><button class="btn ghost small" id="study-next">Next →</button><button class="btn ghost small" id="speak-study">🔊 Read aloud</button></div>
<p class="small">Keyboard: Space flips, ← → move between cards.</p>
<div id="study-done" style="display:none">
<p class="done-msg">You finished this deck 🎉</p>
<div class="row">
<button class="btn" id="study-again-shuffle">Shuffle &amp; study again</button>
<button class="btn ghost" id="study-to-quiz">Start auto-quiz</button>
<button class="btn ghost" id="study-to-review">Start review queue</button>
</div>
</div>
</div>
<div id="review-area" style="display:none;margin-top:18px">
<div class="flashcard" id="review-card" title="Tap to reveal the answer"></div>
<p class="small" id="review-pos"></p>
<div class="row"><button class="btn ghost small" id="speak-review">🔊 Read aloud</button></div>
<div class="row" id="review-btns" style="display:none">
<button class="btn" id="know-btn">I knew it</button>
<button class="btn ghost" id="dontknow-btn">Didn't know</button>
</div>
</div>

<h2 style="margin-top:34px">Quiz me</h2>
<p class="sub" id="quiz-summary"></p>
<div class="row" id="quiz-types" role="group" aria-label="Question types">
<label class="chip"><input type="checkbox" id="qt-mcq" checked> Multiple choice</label>
<label class="chip"><input type="checkbox" id="qt-tf"> True or false</label>
<label class="chip"><input type="checkbox" id="qt-typed"> Type the answer</label>
</div>
<button class="btn" id="quiz-btn">Start auto-quiz</button>
<div id="quiz-area" style="display:none;margin-top:16px">
<p class="small" id="quiz-note"></p>
<h3 id="quiz-q"></h3>
<div id="quiz-opts"></div>
<p class="small" id="quiz-status"></p>
</div>

<h2 style="margin-top:34px">Match game</h2>
<p class="sub">Six pairs from this deck, shuffled. Tap a front, then its matching back — against the clock.</p>
<button class="btn ghost" id="match-btn">Play Match</button>
<div id="match-area" style="display:none">
<p class="small" id="match-status" role="status"></p>
<div class="match-grid" id="match-grid"></div>
</div>
</div>
{ad_slot("in-content")}
</section>
<div id="print-sheet"></div>
<script src="/assets/js/engine.js"></script>
<script src="/assets/js/app.js"></script>
"""

HOME_FAQ = [
    ("Is CramKit really free, with no sign-up?",
     "Yes. There is no account, no credit system and no card limit. Paste notes, make a deck, study it. CramKit runs entirely in your browser, so there is no per-student server cost to recover with a subscription."),
    ("How do I make flashcards from my notes?",
     "Paste your notes into the box — one card per line works best. CramKit understands definitions (Term: the definition), Q: … A: … pairs, fill-in-the-blank with the answer in [square brackets], front | back lines, and tab-separated lines pasted from Quizlet or a spreadsheet. Press Make my deck and every card is editable."),
    ("Does CramKit upload my notes?",
     "No. Parsing, quizzes and scheduling all happen on your device, and decks are stored only in your browser's local storage. There is no server copy of your course material."),
    ("Can I import a Quizlet set or export to Anki?",
     "Yes. Paste a Quizlet export (term and definition separated by a tab) straight into the notes box, or import a CSV/TSV file. Export your deck as CSV for spreadsheets, or as tab-separated TSV that Anki and Quizlet import directly."),
    ("What is spaced repetition in CramKit?",
     "CramKit uses the 5-box Leitner system. Cards you know move up a box and return later (same day, then 1, 2, 4 and 7 days); cards you miss drop to Box 1 and are due again the same day. The review queue always shows exactly what is due."),
]

ANSWER10_FAQ = [
    ("Does spaced repetition actually work?",
     "Yes. Spacing reviews and testing yourself are among the best-supported study methods. It fails mainly when reviews are skipped and debt piles up."),
    ("What is the Leitner system?",
     "A 5-box flashcard schedule: correct answers move cards to boxes reviewed less often, wrong answers send them back to box 1."),
    ("How many flashcards should I review per day?",
     "Review everything due; the number you choose is new cards per day. In CramKit's boxes, adding 15 new cards a day peaks at about 88 reviews a day (85% recall model) — use the daily-load calculator for your own numbers."),
]
ANSWER10_BODY = """
<section aria-label="Answer in 10 seconds">
<h2>Answer in 10 seconds</h2>
<h3>Does spaced repetition actually work?</h3>
<p>Yes. Spacing reviews and testing yourself are among the best-supported study methods. It fails mainly when reviews are skipped and debt piles up.</p>
<h3>What is the Leitner system?</h3>
<p>A 5-box flashcard schedule: correct answers move cards to boxes reviewed less often, wrong answers send them back to box 1.</p>
<h3>How many flashcards should I review per day?</h3>
<p>Review everything due; the number you choose is <em>new</em> cards per day. In CramKit's boxes, adding 15 new cards a day peaks at about 88 reviews a day (85% recall model) — <a href="/how-many-flashcards-per-day/">run your own numbers</a>.</p>
<p><strong>Free · No sign-up · Your notes stay on your device</strong></p>
<p><a href="/does-spaced-repetition-work/">Does spaced repetition work?</a> · <a href="/how-many-flashcards-per-day/">How many flashcards per day?</a> · <a href="/spaced-repetition-flashcards/">Spaced repetition</a> · <a href="/flashcard-maker/">Flashcard maker</a></p>
</section>
"""

INDEX_BODY = f"""
<section class="hero"><div class="wrap">
<h1 id="main" tabindex="-1">Free flashcard maker from your notes</h1>
<p>Paste your notes. Get flashcards, a quiz and a spaced-repetition plan — in one click.</p>
<p class="free-line">Free · Unlimited · No sign-up · Your notes never leave your device</p>
</div></section>

<div class="wrap">
{ad_slot("page-top")}
{TOOL_BODY}
<section>
<h2>Why students switch to CramKit</h2>
<div class="cards3">
<div class="feature"><h3>No credits. Ever.</h3><p>Study apps meter every sheet, quiz and summary in credits. CramKit builds decks from your own text, on your own device — so there is nothing to meter. Make 10 cards or 10,000.</p></div>
<div class="feature"><h3>Works on any computer</h3><p>No app to install and no account to create. Open CramKit on a school Chromebook, a library PC or your phone browser and study in the first 30 seconds.</p></div>
<div class="feature"><h3>Private by design</h3><p>Your notes are processed in your browser and your decks are stored only on your device. There is no server copy of your course material — because there is no server.</p></div>
<div class="feature"><h3>Real spaced repetition</h3><p>A 5-box Leitner schedule brings cards back just before you forget them: daily for new cards, weekly for mastered ones. The review queue tells you exactly what is due.</p></div>
<div class="feature"><h3>Quizzes write themselves</h3><p>Every deck becomes a quiz automatically — multiple choice with wrong answers drawn from your other cards, true/false, and type-the-answer. Plus a timed match game.</p></div>
<div class="feature"><h3>Print, import &amp; export</h3><p>Print a Q/A sheet or cut-out fold-over cards. Import CSV, TSV or a pasted Quizlet export; export CSV or Anki/Quizlet-ready TSV. Your deck is never locked in.</p></div>
</div>
<p class="small" style="margin-top:18px">{HONEST}</p>
</section>
{tool_grid()}
{faq_html(HOME_FAQ)}
{ANSWER10_BODY}
{ad_slot("page-bottom")}
</div>
"""

def tool_page(h1, intro, content, faq, path):
    return f"""
<section class="hero"><div class="wrap">
<h1 id="main" tabindex="-1">{h1}</h1>
<p>{intro}</p>
<p class="free-line">Free · Unlimited · No sign-up · Your notes never leave your device</p>
</div></section>
<div class="wrap">
{ad_slot("page-top")}
{TOOL_BODY}
{content}
{faq_html(faq)}
{tool_grid(exclude=path)}
<p class="small">{HONEST}</p>
{ad_slot("page-bottom")}
</div>
"""


PAGES = [
    dict(
        slug="flashcard-maker",
        title="Free Flashcard Maker Online — Make Flashcards From Notes, No Sign-Up | CramKit",
        desc="Make flashcards online free from your own notes: paste definitions, Q/A or front | back lines and get an editable deck in seconds. No sign-up, no card limit.",
        h1="Free flashcard maker — make flashcards online from your notes.",
        intro="Paste definitions, questions or a vocabulary list and CramKit builds an editable flashcard deck instantly. No account, no credits, no limit on cards.",
        content="""
<section><h2>How to make flashcards online with CramKit</h2>
<p><strong>1. Paste your notes</strong> — one card per line. <code>Term: definition</code>, <code>Q: … A: …</code>,
<code>front | back</code>, tab-separated lines from a spreadsheet, or hide an answer in <code>[square brackets]</code>
for a fill-in-the-blank card. The counter under the box shows how many cards were detected before you save anything.</p>
<p><strong>2. Make the deck.</strong> Every card is editable inline — fix wording, star weak cards with ★, add cards by hand.</p>
<p><strong>3. Study your way:</strong> flip through cards (Space flips, arrow keys move), reverse them answer-first,
read them aloud, take an auto-quiz, play the match game, or let the Leitner review queue schedule them.</p>
<h2>What makes a good flashcard?</h2>
<p>One fact per card, a question you can actually answer in one breath, and your own words — cards copied from a
textbook paragraph test reading, not recall. Short backs also make the auto-quiz fairer, because wrong answers are
drawn from your other cards. The <a href="/guide/">formats guide</a> shows every pattern CramKit reads.</p>
</section>""",
        faq=[
            ("How many flashcards can I make for free?",
             "There is no card limit and no deck limit. Decks are stored in your browser, so the only ceiling is your device's local storage. Export important decks as JSON or CSV backups."),
            ("Can I make flashcards from a vocabulary list?",
             "Yes — paste one pair per line as front | back or separated by a tab, for example hola | hello. That is also the shape of a Quizlet export, so sets move across by copy and paste."),
            ("Do I need to sign up to save my deck?",
             "No. Decks save automatically in this browser on this device. To move a deck to another device, export it (JSON, CSV or TSV) and import the file there."),
        ],
    ),
    dict(
        slug="quiz-maker-from-notes",
        title="Quiz Maker From Notes — Free Auto-Quiz Generator, No Sign-Up | CramKit",
        desc="Turn your notes into a quiz free: multiple choice, true/false and type-the-answer questions generated from your own flashcards. No sign-up, unlimited questions.",
        h1="Quiz maker from your notes — free, unlimited, no sign-up.",
        intro="Paste your notes, make a deck, and CramKit writes the quiz: multiple choice, true/false and type-the-answer, with wrong answers drawn from your own cards.",
        content="""
<section><h2>How the auto-quiz works</h2>
<p>Every card in your deck becomes a question. <strong>Multiple choice</strong> offers the right answer plus up to three
wrong answers taken from your other cards — so the quiz tests the distinctions in your own material, not random trivia.
<strong>True or false</strong> pairs a front with either its real back or another card's back.
<strong>Type the answer</strong> checks your typed recall, ignoring case, extra spaces and trailing punctuation.</p>
<p>Tick any combination of question types, press <strong>Start auto-quiz</strong>, and your score is saved on the deck so
you can watch it climb. For a faster final check, the <a href="/flashcard-match-game/">match game</a> times you
pairing fronts to backs.</p>
<h2>Honest limits</h2>
<p>CramKit is not AI and does not invent questions: if a fact is not in your notes, it is not in your quiz. That is the
point — the quiz proves you know <em>your</em> material. Messy notes make messy questions, which is why every card
stays editable before you quiz.</p>
</section>""",
        faq=[
            ("How many quiz questions do I get?",
             "One per card, per question type you select. A 30-card deck with all three types ticked gives up to 90 questions. There is no monthly allowance."),
            ("Where do the wrong answers come from?",
             "From the backs of your other cards in the same deck, so distractors are plausible answers from the same topic. A deck needs at least 2 cards with different answers for multiple choice."),
            ("Can I quiz myself the night before an exam?",
             "Yes — that is the main use. Add your exam date in the study planner and CramKit paces new cards across the days left, while the quiz checks what has actually stuck."),
        ],
    ),
    dict(
        slug="spaced-repetition-flashcards",
        title="Spaced Repetition Flashcards Online Free — Leitner System | CramKit",
        desc="Free spaced repetition flashcards with the 5-box Leitner system: cards return same day, then 1, 2, 4 and 7 days. No sign-up, decks stay on your device.",
        h1="Spaced repetition flashcards — the Leitner system, free online.",
        intro="Cards you know come back later; cards you miss come back today. CramKit's 5-box Leitner schedule runs entirely in your browser — no account, no install.",
        content="""
<section><h2>How the Leitner boxes work</h2>
<table><tr><th>Box</th><th>Meaning</th><th>Card returns</th></tr>
<tr><td>1</td><td>New or missed</td><td>Same day</td></tr>
<tr><td>2</td><td>Learning</td><td>After 1 day</td></tr>
<tr><td>3</td><td>Learning</td><td>After 2 days</td></tr>
<tr><td>4</td><td>Strong</td><td>After 4 days</td></tr>
<tr><td>5</td><td>Mastered</td><td>After 7 days</td></tr></table>
<p>Open the <strong>review queue</strong>, recall each answer before revealing it, then grade honestly:
<em>I knew it</em> moves the card up a box, <em>Didn't know</em> drops it to Box 1, due again later the same day.
The deck summary shows how many cards are due now, due tomorrow, and your mastery percentage (the share of cards in
Boxes 4–5).</p>
<h2>Why spaced repetition beats cramming</h2>
<p>Reviewing just before you would forget forces a harder, more durable recall than re-reading while everything still
feels familiar. Little and often — clearing today's due queue daily — beats one long session the night before.
Pair it with the <a href="/exam-study-planner/">exam study planner</a> so new cards are introduced early enough
to climb the boxes before the exam. Not sure how many new cards you can carry? The
<a href="/how-many-flashcards-per-day/">daily-load calculator</a> turns new cards per day into peak reviews and minutes,
and <a href="/does-spaced-repetition-work/">does spaced repetition actually work?</a> covers the evidence honestly.</p>
</section>""",
        faq=[
            ("Is Leitner as good as Anki's algorithm?",
             "Anki's FSRS scheduler is more finely tuned for very large, long-term decks. Leitner is simpler and predictable: five boxes, fixed intervals, no settings to get wrong. For a course or an exam season it captures most of the benefit with zero learning curve — and you can export TSV to Anki later if you outgrow it."),
            ("What happens if I miss a day?",
             "Nothing breaks. Due cards simply wait in the review queue; clear them when you return and the schedule continues from your grades."),
            ("Are my review dates saved?",
             "Yes — box positions and due dates are stored with the deck in your browser. Export a JSON backup to keep the schedule if you clear browser data."),
        ],
    ),
    dict(
        slug="printable-flashcards",
        title="Printable Flashcards Maker — Free Print Sheets & Cut-Out Cards | CramKit",
        desc="Make printable flashcards free: print a clean question/answer sheet or cut-out fold-over cards from your own notes. No sign-up, nothing uploaded.",
        h1="Printable flashcards — print sheets and cut-out cards, free.",
        intro="Build a deck from your notes, then print it: a tidy Q/A sheet for last-hour revision, or cut-out cards that fold along the dashed line.",
        content="""
<section><h2>Two ways to print your deck</h2>
<p><strong>Print Q/A sheet</strong> lays every card out as a numbered table — front in one column, back in the next.
Cover the answer column with a sheet of paper and work down the list. It is the calm, screen-free final pass before
an exam, and it doubles as a handout.</p>
<p><strong>Print cut-out cards</strong> gives each card its own box: question on top, answer below a dashed fold line.
Cut along the border, fold on the dashed line, and you have physical flashcards with the answer hidden on the back.</p>
<p>Both use your browser's print dialog, so <em>Save as PDF</em> works too. Only the sheet prints — the rest of the
page, including ads, stays off the paper.</p>
<h2>Printing tips</h2>
<p>Keep backs short so cards stay readable at arm's length. For a class set, export the deck as CSV and share the file;
classmates can import it and print their own copy. Paper and screen pair well: drill on screen with
<a href="/spaced-repetition-flashcards/">spaced repetition</a> during the week, print for the final morning.</p>
</section>""",
        faq=[
            ("Can I save printable flashcards as a PDF?",
             "Yes. Press Print Q/A sheet or Print cut-out cards, then choose Save as PDF in your browser's print dialog instead of a printer."),
            ("Do the printed cards include ads or the website?",
             "No. The print layout contains only your deck name and your cards."),
            ("Can I print flashcards I imported from Quizlet or CSV?",
             "Yes — import the set first (paste the Quizlet export or load the CSV), then print. Imported decks behave exactly like decks made from notes."),
        ],
    ),
    dict(
        slug="import-flashcards-csv",
        title="Import Flashcards From CSV, TSV or Quizlet Export — Free | CramKit",
        desc="Import flashcards free from CSV, TSV, a pasted Quizlet export or spreadsheet columns — and export CSV or Anki/Quizlet-ready TSV. No sign-up, nothing uploaded.",
        h1="Import flashcards from CSV, TSV or a Quizlet export.",
        intro="Your cards are not locked in anywhere. Bring decks in from a spreadsheet, Quizlet or Anki-style files — and export them back out the same way.",
        content="""
<section><h2>Ways to bring cards in</h2>
<p><strong>Paste a Quizlet export:</strong> on Quizlet, open your set, choose Export, copy the text (term and definition
separated by a tab) and paste it into the notes box above. CramKit reads tab-separated lines directly.</p>
<p><strong>Import a file:</strong> press <em>Import deck / CSV / TSV</em> and choose a .csv, .tsv or .txt file.
CSV with a <code>front,back</code> header (or <code>term,definition</code>) is understood, quoted fields with commas
inside them work, and skipped rows are counted honestly. You can also drop the file onto the notes box.</p>
<p><strong>Paste spreadsheet columns:</strong> copy two columns from Excel or Google Sheets and paste — the tab between
columns is exactly the separator CramKit expects.</p>
<h2>Ways to take cards out</h2>
<p><strong>Export CSV</strong> (<code>front,back</code>) opens in any spreadsheet.
<strong>Export for Anki / Quizlet (TSV)</strong> is tab-separated with no header — the shape both apps import directly.
<strong>Export deck (JSON)</strong> is the full CramKit backup, including boxes, due dates and quiz history.
Exporting is always free and never capped.</p>
</section>""",
        faq=[
            ("How do I move a Quizlet set into CramKit?",
             "Open the set on Quizlet, use the menu's Export option, copy the tab-separated text, and paste it into the CramKit notes box. Press Make my deck — each line becomes a card."),
            ("Can I export CramKit cards to Anki?",
             "Yes. Export for Anki / Quizlet (TSV), then in Anki choose File → Import and select the file; the first field is the front, the second is the back. CramKit does not create .apkg files."),
            ("What CSV format does the importer expect?",
             "Two columns: front and back (a front,back or term,definition header row is skipped automatically). Extra columns are joined into the back. Quoted fields containing commas are handled."),
        ],
    ),
    dict(
        slug="flashcard-match-game",
        title="Flashcard Match Game Free Online — Match Terms to Definitions | CramKit",
        desc="Play a free flashcard match game from your own deck: six pairs shuffled, tap a front then its matching back against the clock. No sign-up.",
        h1="Flashcard match game — your deck, against the clock.",
        intro="Six pairs from your own cards, shuffled face-up. Tap a term, then its definition, and clear the board as fast as you can.",
        content="""
<section><h2>How Match works here</h2>
<p>Make or import a deck above (at least 3 cards), scroll to <strong>Match game</strong> and press Play Match.
Six pairs are drawn from the deck and shuffled. Tap a front, then the back that belongs to it: a correct pair locks
green, a wrong guess flashes and counts as a try. The timer and try count run live, and replaying reshuffles a new
set of pairs.</p>
<h2>When Match helps most</h2>
<p>Match is a recognition check, not a recall check — it is fastest as a warm-up before a
<a href="/quiz-maker-from-notes/">typed-answer quiz</a>, or as a final sweep to spot pairs you still confuse with
each other. Cards you keep mismatching are worth starring (★) and drilling in the review queue, where recall is
tested properly.</p>
</section>""",
        faq=[
            ("How many pairs are in each Match game?",
             "Six pairs (twelve tiles), or fewer if your deck has fewer than six cards. Replaying draws and shuffles a new set."),
            ("Is Match scored?",
             "The board shows pairs matched, elapsed seconds and tries, and your finishing time. Scores are for your own comparison — there are no accounts or leaderboards."),
            ("Can I play Match with an imported Quizlet set?",
             "Yes. Import or paste the set first; Match draws from whatever deck is selected."),
        ],
    ),
    dict(
        slug="exam-study-planner",
        title="Exam Study Planner — How Many Flashcards a Day Before Your Exam | CramKit",
        desc="Free exam study planner: enter your cards and exam date to see how many new flashcards to learn each day, then pace a real deck with spaced repetition.",
        h1="Exam study planner — how many new cards a day?",
        intro="Work backwards from your exam date: how many new flashcards to learn daily so the deck is finished — and reviewed — before the day.",
        content="""
<section><h2>Quick calculator</h2>
<div class="tool"><div class="calc-grid">
<label>Cards to learn<input type="number" id="calc-cards" min="1" value="120"></label>
<label>Days until the exam<input type="number" id="calc-days" min="1" value="14"></label>
<label>Spare days for final review<input type="number" id="calc-spare" min="0" value="2"></label>
</div>
<p class="msg" id="calc-out" role="status"></p></div>
<script>
(function(){function c(){var cards=+document.getElementById('calc-cards').value||0,
days=+document.getElementById('calc-days').value||0,spare=+document.getElementById('calc-spare').value||0,
learn=Math.max(1,days-spare),per=Math.ceil(cards/learn);
document.getElementById('calc-out').textContent=cards&&days?
('Learn about '+per+' new cards a day for '+learn+' days, keeping '+spare+' day'+(spare===1?'':'s')+
' at the end for review only. Reviews of earlier cards come on top — budget roughly the same time again.'):
'Enter your card count and days left.';}
['calc-cards','calc-days','calc-spare'].forEach(function(id){document.getElementById(id).addEventListener('input',c);});c();})();
</script>
<h2>Pace a real deck</h2>
<p>The calculator gives the headline number; the deck planner above does it live. Make your deck, set
<strong>My exam is on</strong>, and CramKit shows days left, new cards remaining, the daily new-card target, and how
many reviews are due now and tomorrow — all from your actual Leitner boxes, updated as you study.</p>
<p>Leave spare days: a card first seen the night before has only reached Box 2. Cards introduced a week out can climb
to Box 4–5, which is where recall survives exam nerves. See
<a href="/spaced-repetition-flashcards/">how the boxes work</a>.</p>
</section>""",
        faq=[
            ("How many flashcards should I learn per day?",
             "Divide your card count by the days you can spend learning new cards, keeping the last day or two for review only. For most students 15–30 genuinely new cards a day is sustainable alongside reviews; the calculator above does the arithmetic for your numbers."),
            ("What if my exam is tomorrow?",
             "Skip new-card pacing: quiz yourself, star the cards you miss, study starred cards, and print the Q/A sheet for a final paper pass. Spaced repetition needs days to work — tonight is about finding gaps."),
            ("Does the planner account for reviews?",
             "The in-deck planner shows reviews due now and tomorrow alongside the new-card target, so the daily load is visible honestly rather than hidden."),
        ],
    ),
    dict(
        slug="quizlet-alternative",
        title="Free Quizlet Alternative With No Login — Flashcards, Quiz & SRS | CramKit",
        desc="A free Quizlet alternative with no account and no credits: flashcards from your notes, auto-quizzes, match game and spaced repetition, all in your browser.",
        h1="A free Quizlet alternative — no login, no credits, no caps.",
        intro="If you only need to turn your own notes into flashcards, quizzes and a review schedule, you do not need an account or a subscription. That is all CramKit does — free.",
        content="""
<section><h2>An honest side-by-side</h2>
<table><tr><th></th><th>CramKit</th><th>Quizlet</th></tr>
<tr><td>Account needed</td><td>No</td><td>Yes for creating and most study modes</td></tr>
<tr><td>Price</td><td>Free, no paid tier</td><td>Free tier with limits; Plus is a paid subscription</td></tr>
<tr><td>Cards from your notes</td><td>Paste notes, CSV/TSV, or a Quizlet export</td><td>Type or paste into a set</td></tr>
<tr><td>Study modes</td><td>Flip, reverse, starred, quiz (3 types), match, Leitner review</td><td>Flashcards, Learn, Test, Match and more</td></tr>
<tr><td>Spaced repetition</td><td>5-box Leitner schedule</td><td>Adaptive modes; long-term SRS is not its core</td></tr>
<tr><td>Where decks live</td><td>Only in your browser</td><td>On Quizlet's servers, under your account</td></tr>
<tr><td>Shared deck library &amp; classes</td><td>None — bring your own notes</td><td>Huge library, classes, collaboration</td></tr>
<tr><td>Sync across devices</td><td>Manual export/import file</td><td>Automatic with account</td></tr></table>
<p class="small">Quizlet is a trademark of its owner; CramKit is an independent tool and is not affiliated with Quizlet.
Feature summaries are general and plans change — check Quizlet's own site for its current tiers.</p>
<h2>Who should switch, who should not</h2>
<p>Switch if you study from your own notes on one main device and are tired of accounts, credits and caps — paste a
Quizlet export above and your set is here in seconds. Stay if you rely on Quizlet's shared library, class features or
automatic sync; CramKit deliberately has none of those, which is exactly why it can be free and private.</p>
</section>""",
        faq=[
            ("Can I bring my Quizlet sets to CramKit?",
             "Yes. Export a set from Quizlet, copy the tab-separated text, and paste it into the notes box above. No file conversion needed."),
            ("Is CramKit affiliated with Quizlet?",
             "No. CramKit is an independent free tool. Quizlet is a trademark of its owner, mentioned here only to help students compare."),
            ("What do I lose by switching?",
             "The shared deck library, classes/collaboration and automatic cross-device sync. You gain no-account privacy, unlimited free study modes and a real spaced-repetition queue."),
        ],
    ),
]

DAILY_FAQ = [
    ("How many flashcards should I review per day?",
     "Review every card that is due — the scheduler sets that number, not you. The number you choose is how many new cards to add. For most students 10–20 new cards a day for one subject is sustainable; reviews then peak at several times the new-card rate."),
    ("How many new flashcards should I add per day?",
     "Start from the minutes you honestly have on a busy day. At about 8 seconds a review, 20 minutes pays for roughly 150 reviews, which in CramKit's Leitner boxes supports around 15–20 new cards a day while a deck is building. The calculator above models your deck size, recall and pace."),
    ("Why did my reviews suddenly explode?",
     "Every new card comes back: in CramKit after 1, 2, 4 and then 7 days as it climbs the boxes, and missed cards return the same day. A few weeks of adding cards stacks those return waves on top of each other. Pause new cards for a few days and clear the queue — review debt, not deck size, is what kills the habit."),
    ("Are flashcards better than re-reading or highlighting?",
     "For remembering facts, yes: practice testing and spaced practice are the two techniques rated high-utility in Dunlosky et al. (2013), while re-reading and highlighting were rated low. Highlighting still helps you find material, and a first read is how you understand it — then test yourself instead of re-reading."),
]

DAILY_BODY = f"""
<section class="hero"><div class="wrap">
<h1 id="main" tabindex="-1">How many flashcards per day? Daily-load calculator</h1>
<p>The number you choose is <strong>new</strong> cards per day — reviews follow from it, with a delay. This calculator simulates CramKit's actual Leitner boxes (returns after 1, 2, 4 and 7 days; misses come back the same day) so you see the peak before it hits you.</p>
<p class="free-line">Free · No sign-up · Runs on your device</p>
</div></section>
<div class="wrap">
{ad_slot("page-top")}
<section>
<div class="tool">
<div class="calc-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px">
<label>Cards to learn in total<input type="number" id="dl-total" min="1" max="100000" value="300" style="width:100%;min-height:44px;font-size:16px;padding:9px 11px;border:1.5px solid var(--line);border-radius:8px"></label>
<label>New cards per day<input type="number" id="dl-new" min="1" max="1000" value="15" style="width:100%;min-height:44px;font-size:16px;padding:9px 11px;border:1.5px solid var(--line);border-radius:8px"></label>
<label>Your recall rate %<input type="number" id="dl-recall" min="30" max="99" value="85" style="width:100%;min-height:44px;font-size:16px;padding:9px 11px;border:1.5px solid var(--line);border-radius:8px"></label>
<label>Seconds per review<input type="number" id="dl-sec" min="2" max="120" value="8" style="width:100%;min-height:44px;font-size:16px;padding:9px 11px;border:1.5px solid var(--line);border-radius:8px"></label>
<label>Minutes you have per day<input type="number" id="dl-min" min="1" max="600" value="20" style="width:100%;min-height:44px;font-size:16px;padding:9px 11px;border:1.5px solid var(--line);border-radius:8px"></label>
</div>
<p class="msg" id="dl-out" role="status" style="font-size:18px"></p>
<p id="dl-detail"></p>
<div class="row"><button class="btn ghost small" id="dl-copy" type="button">Copy my plan</button>
<button class="btn ghost small" id="dl-print" type="button">Print my plan</button></div>
<p class="small">Model, stated plainly: expected-value simulation of CramKit's boxes. A card you miss returns the same day, so attempts run higher than cards due. Real days vary — treat the peak as a planning ceiling, not a promise.</p>
</div>
<script>
(function(){{
function sim(total,perDay,recall,sec){{
 var p=Math.min(.99,Math.max(.3,recall/100)), due={{}}, introduced=0, rows=[];
 var gap={{2:1,3:2,4:4,5:7}};
 for(var day=0;day<400;day++){{
  var add=Math.min(perDay,total-introduced); introduced+=add;
  due[day]=due[day]||[0,0,0,0,0,0]; due[day][1]+=add;
  var d=due[day], cards=d[1]+d[2]+d[3]+d[4]+d[5], attempts=cards/p;
  rows.push({{day:day,add:add,attempts:attempts,minutes:attempts*sec/60}});
  for(var box=1;box<=5;box++){{ if(d[box]){{ var nb=Math.min(5,box+1), nd=day+gap[nb];
    due[nd]=due[nd]||[0,0,0,0,0,0]; due[nd][nb]+=d[box]; }} }}
  if(introduced>=total && day>Math.ceil(total/perDay)+21) break;
 }}
 return rows;
}}
function peak(rows){{ return rows.reduce(function(a,b){{return b.attempts>a.attempts?b:a;}},rows[0]); }}
var planText='';
function calc(){{
 var total=Math.max(1,+document.getElementById('dl-total').value||0),
 perDay=Math.max(1,+document.getElementById('dl-new').value||0),
 recall=+document.getElementById('dl-recall').value||85,
 sec=Math.max(1,+document.getElementById('dl-sec').value||8),
 budget=Math.max(1,+document.getElementById('dl-min').value||20);
 var rows=sim(total,perDay,recall,sec), pk=peak(rows);
 var introDays=Math.ceil(total/perDay);
 var mature=Math.round(total/7/(Math.min(.99,Math.max(.3,recall/100))));
 // largest new/day whose peak fits the minute budget
 var fit=0; for(var n=1;n<=200;n++){{ if(peak(sim(total,n,recall,sec)).minutes<=budget) fit=n; else if(n>perDay+40) break; }}
 var verdict = pk.minutes<=budget
   ? 'That fits your '+budget+' minutes a day.'
   : 'That is over your '+budget+' minutes a day — about '+Math.max(1,fit)+' new cards a day would fit.';
 planText='My flashcard plan (CramKit calculator): learn '+total+' cards at '+perDay+' new/day ('+introDays+' days to introduce them all). Peak load about '+Math.round(pk.attempts)+' reviews/day around day '+(pk.day+1)+', roughly '+Math.round(pk.minutes)+' minutes at '+sec+'s a review and '+recall+'% recall. Once learned, expect about '+mature+' reviews/day to keep them. '+verdict;
 document.getElementById('dl-out').textContent='Peak: about '+Math.round(pk.attempts)+' reviews a day (around day '+(pk.day+1)+') — roughly '+Math.round(pk.minutes)+' minutes. '+verdict;
 document.getElementById('dl-detail').textContent='You finish introducing all '+total+' cards on day '+introDays+'. After that the load settles near '+mature+' reviews a day (mastered cards return every 7 days in CramKit). Reviews due are not optional extras: clear the queue first, then add new cards.';
}}
['dl-total','dl-new','dl-recall','dl-sec','dl-min'].forEach(function(id){{document.getElementById(id).addEventListener('input',calc);}});
document.getElementById('dl-copy').addEventListener('click',function(){{
 if(navigator.clipboard) navigator.clipboard.writeText(planText);
 this.textContent='Copied ✓'; var b=this; setTimeout(function(){{b.textContent='Copy my plan';}},2000);
}});
document.getElementById('dl-print').addEventListener('click',function(){{
 var w=window.open('','_blank'); if(!w) return;
 w.document.write('<title>My flashcard plan</title><p style="font:16px sans-serif;max-width:640px">'+planText+'</p>');
 w.document.close(); w.print();
}});
calc();
}})();
</script>
<h2>The short answer</h2>
<p>Review everything that is due; choose how many <em>new</em> cards to add. For one subject, <strong>10–20 new cards a day</strong> is the sustainable range most guides land on, settling into reviews several times that number. CramKit's boxes are tighter than Anki's long intervals — mastered cards return every 7 days — so a finished 300-card deck still asks for roughly 45–50 reviews a day to stay warm. That is the honest trade for an exam-season tool: simple boxes, predictable load, no settings.</p>
<table><tr><th>New cards/day</th><th>Peak reviews/day*</th><th>Peak minutes at 8s*</th><th>Suits</th></tr>
<tr><td>5</td><td>~65</td><td>~9</td><td>One light subject, busy term</td></tr>
<tr><td>10</td><td>~82</td><td>~11</td><td>Steady course revision</td></tr>
<tr><td>15</td><td>~88</td><td>~12</td><td>Serious exam build-up</td></tr>
<tr><td>20</td><td>~118</td><td>~16</td><td>Heavy course, habit already formed</td></tr>
<tr><td>40</td><td>~165</td><td>~22</td><td>Short crunch only — expect debt after</td></tr></table>
<p class="small">*Expected-value model above, 300-card deck, 85% recall. Your recall rate moves these numbers more than anything else: at 70% recall the same plan costs about a fifth more attempts.</p>
<h2>How to pick your number</h2>
<p><strong>Start from minutes, not cards.</strong> Decide what you will genuinely do on a tired, busy day — that is your budget, not your best day. <strong>Do reviews first</strong>, then add new cards only if time remains. <strong>Watch week three:</strong> return waves stack and the load roughly doubles from week one; that is the system working, not breaking. If the queue grows faster than you clear it for three days running, pause new cards until it shrinks.</p>
<p>Working backwards from an exam date instead? The <a href="/exam-study-planner/">exam study planner</a> paces a real deck to your date. New to the method? <a href="/does-spaced-repetition-work/">Does spaced repetition actually work?</a> and <a href="/spaced-repetition-flashcards/">how the Leitner boxes work</a> cover the why. Ready to start: <a href="/flashcard-maker/">make flashcards from your notes</a> — free, no sign-up, nothing uploaded.</p>
<h2>Flashcards vs re-reading and highlighting</h2>
<p>Dunlosky et al. (2013) rated practice testing (flashcards, quizzes) and distributed practice as the two high-utility study techniques; re-reading and highlighting were rated low. Highlighting is still useful for <em>finding</em> what matters, and a first read is how you understand material — the mistake is stopping there. Convert highlights into cards, then let recall do the work. Honest limit: flashcards train memory of facts and definitions, not deep understanding; pair them with worked examples and past-paper questions.</p>
</section>
{faq_html(DAILY_FAQ)}
{tool_grid(exclude="/how-many-flashcards-per-day/")}
<p class="small">{HONEST}</p>
{ad_slot("page-bottom")}
</div>
"""

EVIDENCE_FAQ = ANSWER10_FAQ + [
    ("Are flashcards better than re-reading?",
     "For remembering facts, yes — recalling beats re-reading. Flashcards are weaker for deep understanding, so pair them with worked examples and practice questions."),
]
EVIDENCE_BODY = f"""
<div class="wrap"><section>
<p><a href="/">Home</a> &rsaquo; Does spaced repetition actually work?</p>
<h1 id="main" tabindex="-1" style="font-size:36px;letter-spacing:-.5px">Does spaced repetition actually work?</h1>
<p>Yes — spacing reviews over time and testing yourself (retrieval practice) are two of the most consistently supported findings in learning research. The catch is workload: spacing only helps if you actually do the reviews when they fall due.</p>
<h2>Why it works</h2>
<p>Re-reading feels fluent but fades fast. Recalling an answer from memory strengthens it far more, and reviewing just as you are about to forget — rather than all at once — makes each review count. That is the spacing effect plus the testing effect, and flashcards are simply the easiest way to run both.</p>
<h2>How the Leitner boxes schedule you</h2>
<p>CramKit uses a 5-box Leitner system: answer correctly and the card moves to a box reviewed less often (returns after 1, 2, 4, then 7 days); miss it and it returns to box 1 the same day. Easy cards stop wasting your time, hard cards get the repetitions. Start from your own notes with the <a href="/flashcard-maker/">flashcard maker</a>, then study in the <a href="/spaced-repetition-flashcards/">spaced repetition queue</a>.</p>
<h2>How many flashcards should you review per day?</h2>
<p>Review everything due — the number you control is new cards per day. In CramKit's boxes, adding 15 new cards a day peaks at about 88 reviews a day in an 85%-recall model. Run your own deck size, recall and minutes through the <a href="/how-many-flashcards-per-day/">daily-load calculator</a> before you commit. If reviews pile up, stop adding new cards for a few days; review debt, not deck size, is what kills the habit. Print a set with <a href="/printable-flashcards/">printable flashcards</a> for screen-free sessions.</p>
{faq_html(EVIDENCE_FAQ)}
<p><strong>Free · No sign-up · Your notes stay on your device</strong></p>
{tool_grid(exclude="/does-spaced-repetition-work/")}
{ad_slot("page-bottom")}
</section></div>
"""

GUIDE_FAQ = [
    ("What note formats does CramKit understand?",
     "Definitions (Term: the definition, also with a dash), questions and answers (Q: ... A: ...), fill-in-the-blank cloze (answer in [square brackets]), term blocks (a short line followed by its explanation), front | back lines, and tab-separated lines pasted from Quizlet or a spreadsheet. CSV and TSV files can be imported directly."),
    ("How does the Leitner study plan work?",
     "Every card sits in one of five boxes. Return intervals: same day for Box 1, then 1, 2, 4 and 7 days for Boxes 2 to 5. Get a card right in the review queue and it moves up a box and comes back later. Miss it and it drops back to Box 1 and is due again straight away — later the same day. Cards in Box 5 are mastered."),
    ("How do I import flashcards from Quizlet, Anki or a spreadsheet?",
     "Paste a Quizlet export (tab-separated) into the notes box, copy two spreadsheet columns and paste, or use Import deck / CSV / TSV for .csv, .tsv and .txt files. Export back out as CSV or Anki/Quizlet-ready TSV at any time."),
]

GUIDE_BODY = f"""
<div class="wrap">
<section>
<h1 id="main" tabindex="-1" style="font-size:36px;letter-spacing:-.5px">How to write notes CramKit understands</h1>
<p class="sub">CramKit reads patterns in your text. Six formats cover almost everything —
one card per line is all you need. The counter under the notes box shows how many cards
were detected before you save.</p>
<h2>1. Definitions</h2>
<p><code>Term: the definition</code> — also works with a dash: <code>Term — the definition</code>.
Hyphenated terms like <code>X-ray: …</code> work too.</p>
<p><em>Example:</em> <code>Osmosis: the movement of water across a semi-permeable membrane</code></p>
<h2>2. Questions and answers</h2>
<p><code>Q: your question? A: the answer</code> on one line, or the A: on the line after the Q:.</p>
<h2>3. Fill-in-the-blank (cloze)</h2>
<p>Put the answer in square brackets: <code>The French Revolution began in [1789].</code>
CramKit hides it behind a blank on the front of the card. Several brackets on one line make one card each.</p>
<h2>4. Front | back and tab-separated lines</h2>
<p><code>hola | hello</code> — or paste tab-separated lines copied from Quizlet's export, Anki or a
spreadsheet's two columns. This is the fastest way to move an existing set in.
See <a href="/import-flashcards-csv/">importing CSV / Quizlet / Anki</a>.</p>
<h2>5. Term blocks</h2>
<p>A short line on its own, followed by its explanation on the next line, becomes a card too.</p>
<h2>6. Files</h2>
<p>Drop a .txt, .csv or .tsv file onto the notes box, or use <em>Import deck / CSV / TSV</em>.
CSV with a <code>front,back</code> header is understood, including quoted fields with commas inside.</p>
{ad_slot("in-content")}
<h2>How the study plan works</h2>
<p>CramKit uses the Leitner system. Every card sits in one of five boxes. Get a card right in the
review queue and it moves up a box and comes back later — the return intervals are the same day
for Box 1, then 1, 2, 4 and 7 days for Boxes 2 to 5. Miss it and it drops back to Box 1 and is
due again straight away — later the same day. Cards in Box 5 are mastered. It is the simplest
<a href="/spaced-repetition-flashcards/">spaced-repetition method</a> that actually works —
and it runs entirely in your browser.</p>
<h2>Study tips that pair well with CramKit</h2>
<p><strong>Make cards the same day as the class.</strong> Writing the notes is half the learning;
the deck is the other half. <strong>Keep answers short.</strong> One fact per card beats a
paragraph. <strong>Star weak cards</strong> (★) and study starred-only before a test.
<strong>Reverse the deck</strong> for vocabulary — answer first, recall the term.
<strong>Review little and often.</strong> Ten due cards a day beats 200 the night
before the exam. <strong>Print before the exam.</strong> A
<a href="/printable-flashcards/">paper sheet</a> in the last hour is a calm, screen-free final pass.</p>
<p class="small">{HONEST}</p>
</section>
{faq_html(GUIDE_FAQ)}
{tool_grid()}
{ad_slot("page-bottom")}
</div>
"""

ABOUT_BODY = f"""
<div class="wrap">
<section>
<h1 id="main" tabindex="-1" style="font-size:36px;letter-spacing:-.5px">About CramKit</h1>
<p class="sub">CramKit is a free study tool built by an independent maker. It turns a student's
own notes into flashcards, auto-quizzes and a spaced-repetition plan — in the browser, with no
account and no upload.</p>
<h2>Why it exists</h2>
<p>AI study apps proved students will pay to turn course material into revision cards — then
metered every output in credits and locked the good stuff behind subscriptions. But a large part
of that job never needed a server or an AI model: well-written notes already contain the
questions and answers. CramKit extracts them with patterns, adds the study system around them,
and charges nothing — because its running cost is close to nothing.</p>
<h2>What CramKit is not</h2>
<p>It does not summarise books you haven't read, and it won't invent facts: every card comes
from text you wrote or pasted. If your notes are thin, your deck will be thin — the honest fix
is better notes, and the <a href="/guide/">guide</a> shows the formats that work best.</p>
<p class="small">{HONEST}</p>
</section>
{tool_grid()}
</div>
"""

PRIVACY_BODY = f"""
<div class="wrap">
<section>
<h1 id="main" tabindex="-1" style="font-size:36px;letter-spacing:-.5px">Privacy</h1>
<p><strong>Your notes never leave your device.</strong> CramKit runs entirely in your browser:
parsing, quizzes and scheduling all happen locally, and decks are stored in your browser's
local storage on your device only. There are no accounts, no uploads and no server copies of
your study material.</p>
<p>Clearing your browser's site data deletes your decks — export important decks as files
(the Export buttons) if you want a backup. Read-aloud uses your browser's built-in speech
synthesis on your device. Like most free sites, CramKit may show advertising;
ad providers may use cookies as described in their own policies. Analytics, if enabled, is
aggregate-only and never includes the content of your notes or decks.</p>
<p class="small">Last updated: {CHECKED}.</p>
</section>
</div>
"""

NOTFOUND_BODY = """
<div class="wrap"><section>
<h1 id="main" tabindex="-1" style="font-size:36px">Page not found</h1>
<p class="sub">That page doesn't exist. <a href="/">Back to the deck maker</a> or try the
<a href="/flashcard-maker/">free flashcard maker</a>.</p>
</section></div>
"""


def page(fname, title, desc, path, body, noindex=False, ld_extra=""):
    html = head(title, desc, path, ld_extra=ld_extra, noindex=noindex) + header() + body + footer()
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)


def main():
    page("index.html",
         "Free Flashcard Maker — Flashcards, Quizzes & Spaced Repetition From Notes | CramKit",
         "Paste your notes and get flashcards, an auto-quiz, a match game and a spaced-repetition plan. Free, unlimited, no sign-up — notes never leave your device.",
         "/", INDEX_BODY, ld_extra=app_ld("/", "CramKit", "Paste your notes and get flashcards, an auto-quiz and a spaced-repetition plan. Free, unlimited, no sign-up.") + faq_ld(HOME_FAQ + ANSWER10_FAQ))
    urls = ["/"]
    for pg in PAGES:
        path = "/" + pg["slug"] + "/"
        os.makedirs(os.path.join(ROOT, pg["slug"]), exist_ok=True)
        body = tool_page(pg["h1"], pg["intro"], pg["content"], pg["faq"], path)
        page(os.path.join(pg["slug"], "index.html"), pg["title"], pg["desc"], path, body,
             ld_extra=app_ld(path, pg["title"].split("|")[0].strip(), pg["desc"]) + faq_ld(pg["faq"]))
        urls.append(path)
    for slug, title, desc, body, ld in [
        ("guide", "How CramKit Reads Your Notes — Formats & Study Guide",
         "The note formats CramKit turns into flashcards — definitions, Q/A, cloze, front | back, Quizlet paste, CSV — plus how the Leitner plan works.",
         GUIDE_BODY, faq_ld(GUIDE_FAQ)),
        ("about", "About CramKit — The Free, Private Study-Deck Maker",
         "Why CramKit exists: flashcards from your own notes, with no credits, no subscription and no uploads.",
         ABOUT_BODY, ""),
        ("how-many-flashcards-per-day", "How Many Flashcards Per Day? Daily-Load Calculator | CramKit",
         "How many flashcards should you review per day? Simulate CramKit's Leitner boxes: new cards per day in, peak reviews and minutes out. Free, no sign-up.",
         DAILY_BODY, app_ld("/how-many-flashcards-per-day/", "Flashcard daily-load calculator", "Simulates Leitner-box review load from new cards per day, recall rate and pace.") + faq_ld(DAILY_FAQ)),
        ("does-spaced-repetition-work", "Does Spaced Repetition Actually Work? Evidence + How to Use It | CramKit",
         "Spaced repetition and retrieval practice are among the best-supported study methods. How the Leitner boxes work and how many reviews a day you need.",
         EVIDENCE_BODY, faq_ld(EVIDENCE_FAQ)),
        ("privacy", "Privacy — CramKit",
         "CramKit runs entirely in your browser. Your notes and decks never leave your device.",
         PRIVACY_BODY, ""),
    ]:
        os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
        page(os.path.join(slug, "index.html"), title, desc, "/" + slug + "/", body, ld_extra=ld)
        urls.append("/" + slug + "/")
    page("404.html", "Page not found — CramKit", "That page doesn't exist.", "/404.html", NOTFOUND_BODY, noindex=True)

    lastmod = datetime.date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"<url><loc>{BASE}{u}</loc><lastmod>{lastmod}</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    with open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY + "\n")
    print("Built CramKit:", len(urls), "pages + 404")


if __name__ == "__main__":
    main()
