#!/usr/bin/env python3
"""CramKit — paste your notes, get flashcards, auto-quizzes and a spaced-repetition plan.
Static build, fleet pattern. Colour #AD1457 (hard raspberry) on white.
Everything runs in the visitor's browser — notes never leave the device."""
import datetime
import json
import os

BASE = "https://cramkit.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "8 December 2026"
INDEXNOW_KEY = "bc14565c4bbdc78905aa59b4a6c2a00d"

NAV = [("Make a deck", "/#maker"), ("Study guide", "/guide/"), ("About", "/about/"), ("Privacy", "/privacy/")]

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


def head(title, desc, path, ld_extra="", noindex=False):
    url = BASE + path
    # The 404 is noindex and carries no JSON-LD at all.
    ld = '' if noindex else ('<script type="application/ld+json">'
                             '{"@context":"https://schema.org","@type":"WebSite","name":"CramKit","url":"' + BASE + '/"}</script>')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    # GA property is created in the launch chain; the gtag block is added then (fleet pattern).
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta property="og:type" content="website">
<meta property="og:site_name" content="CramKit">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="CramKit — free flashcards, quizzes and spaced repetition from your own notes">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/style.css">
{ld}
{ld_extra}
</head>
<body>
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
    return f"""<footer class="site"><div class="wrap">
<p><strong>CramKit</strong> — free flashcards, quizzes and spaced repetition from your own notes.
No sign-up. No credits. Nothing uploaded.</p>
<p class="fleet">More free tools: {sib}</p>
<p>© 2026 CramKit · <a href="/privacy/">Privacy</a> · <a href="/about/">About</a></p>
</div></footer>
<script src="/assets/js/ads.js"></script>
</body>
</html>
"""


def ad_slot(name):
    return f'<div class="ad-slot" data-ad-slot="{name}"></div>'


LD_APP = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org",
    "@type": "WebApplication",
    "name": "CramKit",
    "url": BASE + "/",
    "applicationCategory": "EducationalApplication",
    "operatingSystem": "Any",
    "browserRequirements": "Requires a web browser",
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    "description": "Paste your notes and get flashcards, an auto-quiz and a spaced-repetition plan. Free, unlimited, no sign-up.",
}) + '</script>')

# FAQ built ONLY from questions the guide page itself answers (formats + Leitner).
LD_GUIDE_FAQ = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question",
         "name": "What note formats does CramKit understand?",
         "acceptedAnswer": {"@type": "Answer", "text": "Four formats cover almost everything: definitions (Term: the definition, also with a dash — Term — the definition), questions and answers (Q: ... A: ... on one line or with the A: on the line after), fill-in-the-blank cloze (put the answer in [square brackets] and CramKit hides it behind a blank), and term blocks (a short line on its own, followed by its explanation on the next line)."}},
        {"@type": "Question",
         "name": "How does the Leitner study plan work?",
         "acceptedAnswer": {"@type": "Answer", "text": "Every card sits in one of five boxes. The return intervals are: the same day for Box 1, then 1, 2, 4 and 7 days for Boxes 2 to 5. Get a card right in the review queue and it moves up a box and comes back later. Miss it and it drops back to Box 1 and is due again straight away — later the same day. Cards in Box 5 are mastered."}},
    ],
}) + '</script>')


INDEX_BODY = f"""
<section class="hero"><div class="wrap">
<h1>Paste your notes. Get flashcards, a quiz and a study plan — free.</h1>
<p>CramKit turns your own course notes into study cards in one click, then drills you with
auto-quizzes and spaced repetition until they stick.</p>
<p class="free-line">Free · Unlimited · No sign-up · Your notes never leave your device</p>
</div></section>

<div class="wrap">
{ad_slot("page-top")}
<section id="maker" style="padding-top:26px">
<div class="tool">
<label for="notes">Your notes — one card per line works best (see the <a href="/guide/">formats guide</a>)</label>
<textarea id="notes" placeholder="Photosynthesis: the process plants use to turn sunlight, water and carbon dioxide into oxygen and glucose&#10;Q: What is the powerhouse of the cell? A: The mitochondria&#10;The French Revolution began in [1789]."></textarea>
<div class="row">
<input type="text" id="deck-name" placeholder="Deck name (optional)" size="24">
<button class="btn" id="build-btn">Make my deck</button>
<button class="btn ghost" id="sample-btn">Try sample notes</button>
</div>
<p class="msg" id="build-msg" role="status"></p>
</div>

<div class="row" style="margin-top:22px">
<label for="deck-select" style="font-weight:700">Your decks (saved in this browser):</label>
<select id="deck-select"></select>
<label class="btn ghost small" for="import-file" style="cursor:pointer">Import deck</label>
<input type="file" id="import-file" accept="application/json" style="display:none">
</div>
<p id="empty-area" class="sub">No decks yet — paste notes above and make your first one.</p>

<div id="deck-area" style="display:none">
<h2 style="margin-top:26px">Your cards</h2>
<div id="card-list"></div>
<div class="row">
<button class="btn ghost small" id="add-card">+ Add a card</button>
<button class="btn ghost small" id="export-btn">Export deck (JSON)</button>
<button class="btn ghost small" id="print-btn">Print sheet</button>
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
<button class="btn ghost" id="review-btn">Start review queue</button>
</div>
<div id="study-area" style="display:none;margin-top:18px">
<div class="flashcard" id="study-card" title="Tap to flip"><div class="fc-inner"><div class="fc-face fc-front" id="study-front"></div><div class="fc-face fc-back" id="study-back"></div></div></div>
<p class="small" id="study-pos"></p>
<div class="row"><button class="btn ghost small" id="study-prev">← Prev</button><button class="btn ghost small" id="study-next">Next →</button></div>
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
</div>
{ad_slot("in-content")}
</section>

<section>
<h2>Why students switch to CramKit</h2>
<div class="cards3">
<div class="feature"><h3>No credits. Ever.</h3><p>Study apps meter every sheet, quiz and summary in credits. CramKit builds decks from your own text, on your own device — so there is nothing to meter. Make 10 cards or 10,000.</p></div>
<div class="feature"><h3>Works on any computer</h3><p>No app to install and no account to create. Open CramKit on a school Chromebook, a library PC or your phone browser and study in the first 30 seconds.</p></div>
<div class="feature"><h3>Private by design</h3><p>Your notes are processed in your browser and your decks are stored only on your device. There is no server copy of your course material — because there is no server.</p></div>
<div class="feature"><h3>Real spaced repetition</h3><p>A 5-box Leitner schedule brings cards back just before you forget them: daily for new cards, weekly for mastered ones. The review queue tells you exactly what is due.</p></div>
<div class="feature"><h3>Quizzes write themselves</h3><p>Every deck becomes a multiple-choice quiz automatically — wrong answers are drawn from your other cards, so the quiz tests what you actually wrote.</p></div>
<div class="feature"><h3>Print &amp; share</h3><p>Print a clean question/answer sheet for paper revision, or export your deck as a file and send it to a classmate — they import it in one click.</p></div>
</div>
<p class="small" style="margin-top:18px">{HONEST}</p>
{ad_slot("page-bottom")}
</section>
</div>
<div id="print-sheet"></div>
<script src="/assets/js/engine.js"></script>
<script src="/assets/js/app.js"></script>
"""

GUIDE_BODY = f"""
<div class="wrap">
<section>
<h1 style="font-size:36px;letter-spacing:-.5px">How to write notes CramKit understands</h1>
<p class="sub">CramKit reads patterns in your text. Four formats cover almost everything —
one card per line is all you need.</p>
<h2>1. Definitions</h2>
<p><code>Term: the definition</code> — also works with a dash: <code>Term — the definition</code>.</p>
<p><em>Example:</em> <code>Osmosis: the movement of water across a semi-permeable membrane</code></p>
<h2>2. Questions and answers</h2>
<p><code>Q: your question? A: the answer</code> on one line, or the A: on the line after the Q:.</p>
<h2>3. Fill-in-the-blank (cloze)</h2>
<p>Put the answer in square brackets: <code>The French Revolution began in [1789].</code>
CramKit hides it behind a blank on the front of the card.</p>
<h2>4. Term blocks</h2>
<p>A short line on its own, followed by its explanation on the next line, becomes a card too.</p>
{ad_slot("in-content")}
<h2>How the study plan works</h2>
<p>CramKit uses the Leitner system. Every card sits in one of five boxes. Get a card right in the
review queue and it moves up a box and comes back later — the return intervals are the same day
for Box 1, then 1, 2, 4 and 7 days for Boxes 2 to 5. Miss it and it drops back to Box 1 and is
due again straight away — later the same day. Cards in Box 5 are mastered. It is the simplest
spaced-repetition method that actually works — and it runs entirely in your browser.</p>
<h2>Study tips that pair well with CramKit</h2>
<p><strong>Make cards the same day as the class.</strong> Writing the notes is half the learning;
the deck is the other half. <strong>Keep answers short.</strong> One fact per card beats a
paragraph. <strong>Review little and often.</strong> Ten due cards a day beats 200 the night
before the exam. <strong>Print before the exam.</strong> A paper sheet in the last hour is a
calm, screen-free final pass.</p>
<p class="small">{HONEST}</p>
</section>
</div>
"""

ABOUT_BODY = f"""
<div class="wrap">
<section>
<h1 style="font-size:36px;letter-spacing:-.5px">About CramKit</h1>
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
</div>
"""

PRIVACY_BODY = f"""
<div class="wrap">
<section>
<h1 style="font-size:36px;letter-spacing:-.5px">Privacy</h1>
<p><strong>Your notes never leave your device.</strong> CramKit runs entirely in your browser:
parsing, quizzes and scheduling all happen locally, and decks are stored in your browser's
local storage on your device only. There are no accounts, no uploads and no server copies of
your study material.</p>
<p>Clearing your browser's site data deletes your decks — export important decks as files
(the Export button) if you want a backup. Like most free sites, CramKit may show advertising;
ad providers may use cookies as described in their own policies. Analytics, if enabled, is
aggregate-only and never includes the content of your notes or decks.</p>
<p class="small">Last updated: {CHECKED}.</p>
</section>
</div>
"""

NOTFOUND_BODY = """
<div class="wrap"><section>
<h1 style="font-size:36px">Page not found</h1>
<p class="sub">That page doesn't exist. <a href="/">Back to the deck maker</a>.</p>
</section></div>
"""


def page(fname, title, desc, path, body, scripts="", noindex=False, ld_extra=""):
    html = head(title, desc, path, ld_extra=ld_extra, noindex=noindex) + header() + body + footer()
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)


def main():
    page("index.html", "CramKit — Free Flashcards, Quizzes & Spaced Repetition From Your Notes",
         "Paste your notes and get flashcards, an auto-quiz and a spaced-repetition plan. Free, unlimited, no sign-up — your notes never leave your device.", "/", INDEX_BODY, ld_extra=LD_APP)
    os.makedirs(os.path.join(ROOT, "guide"), exist_ok=True)
    page(os.path.join("guide", "index.html"), "How CramKit Reads Your Notes — Formats & Study Guide",
         "The four note formats CramKit turns into flashcards, plus how the Leitner spaced-repetition plan works.", "/guide/", GUIDE_BODY, ld_extra=LD_GUIDE_FAQ)
    os.makedirs(os.path.join(ROOT, "about"), exist_ok=True)
    page(os.path.join("about", "index.html"), "About CramKit — The Free, Private Study-Deck Maker",
         "Why CramKit exists: flashcards from your own notes, with no credits, no subscription and no uploads.", "/about/", ABOUT_BODY)
    os.makedirs(os.path.join(ROOT, "privacy"), exist_ok=True)
    page(os.path.join("privacy", "index.html"), "Privacy — CramKit",
         "CramKit runs entirely in your browser. Your notes and decks never leave your device.", "/privacy/", PRIVACY_BODY)
    page("404.html", "Page not found — CramKit", "That page doesn't exist.", "/404.html", NOTFOUND_BODY, noindex=True)

    urls = ["/", "/guide/", "/about/", "/privacy/"]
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
