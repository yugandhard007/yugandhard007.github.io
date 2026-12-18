#!/usr/bin/env python3
"""Build the static portfolio from data/*.json.

    python3 build.py            # writes index.html and projects/<slug>.html

No dependencies. Edit data/site.json and data/projects.json, then rebuild.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).parent
SITE = json.loads((ROOT / "data/site.json").read_text())
PROJECTS = json.loads((ROOT / "data/projects.json").read_text())
BY_SLUG = {p["slug"]: p for p in PROJECTS}
FEATURED = [BY_SLUG[s] for s in SITE["featured_order"] if s in BY_SLUG]
REST = [p for p in PROJECTS if p not in FEATURED]
CATS = {"agents": "Agents", "rag": "RAG & retrieval", "evals": "Evals", "cv": "Computer vision", "ds": "Data science"}

e = lambda s: html.escape(str(s or ""), quote=True)

ICON = {
    "gh": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.68 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.41-2.69 5.38-5.26 5.67.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5Z"/></svg>',
    "in": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0Z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
    "arrow": '<svg class="arrow" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "ext": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
    "search": '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "play": '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>',
    "cal": '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></svg>',
    "deck": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M12 16v4M8 20h8"/></svg>',
}

FAVICON = ("data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%235eead4'/%3E%3Cstop offset='1' stop-color='%23a78bfa'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='64' height='64' rx='16' fill='url(%23g)'/%3E%3Ctext x='32' y='41' font-family='monospace' font-size='26' font-weight='800' text-anchor='middle' fill='%230a0a0f'%3EYD%3C/text%3E%3C/svg%3E")


def head(title, desc, root, url, image=""):
    img = image or "assets/og.png"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#07080c">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(SITE['site_url'] + img)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/site.css?v=plate2">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="bg-grid" aria-hidden="true"></div><div class="bg-glow" aria-hidden="true"></div>
"""


def nav(root):
    home = root or "./"
    return f"""<header class="nav"><div class="wrap">
  <a class="logo" href="{home}" aria-label="Home"><span class="logo-mark">{e(SITE['initials'])}</span><span>{e(SITE['name'])}</span></a>
  <nav class="nav-links" aria-label="Main">
    <a href="{root}#work">Work</a><a href="{root}#product">Product</a><a href="{root}#experience">Experience</a><a href="{root}#projects">Projects</a><a href="{root}#contact">Contact</a>
  </nav>
  <div style="display:flex;gap:8px;align-items:center">
    <a class="mail-short" href="mailto:{e(SITE['email'])}" aria-label="Email Yugandhar">{ICON["mail"]}</a>
    <button class="kbd-btn" data-cmdk aria-label="Search projects">{ICON['search']}<span>Search</span><kbd>⌘K</kbd></button>
    <button class="kbd-btn menu-btn" aria-label="Menu" aria-expanded="false">{ICON['menu']}</button>
  </div>
</div></header>
"""


def search_index(root):
    items = [{"t": p["title"], "d": p["subtitle"], "k": CATS[p["category"]], "u": f"{root}projects/{p['slug']}.html"} for p in PROJECTS]
    items += [
        {"t": "Sales Report Auditor for CSV and SQL", "d": "Reconciliation, refunds, Agensi, reporting, product demo", "k": "Product", "u": f"{root}#product"},
        {"t": "Interactive plate demo", "d": "YOLO detection, privacy and thresholds", "k": "Demo", "u": f"{root}#vision-demo"},
        {"t": "Experience", "d": "Roles and education", "k": "Section", "u": f"{root}#experience"},
        {"t": "How I build", "d": "Evals, guardrails, deterministic maths", "k": "Section", "u": f"{root}#approach"},
        {"t": "Contact", "d": SITE["email"], "k": "Section", "u": f"{root}#contact"},
        *([{"t": "Book a call", "d": "Intro call (Calendly)", "k": "Link", "u": SITE["calendar"], "x": 1}] if SITE.get("calendar") else []),
        {"t": "GitHub", "d": SITE["github"], "k": "Link", "u": SITE["github"], "x": 1},
        {"t": "LinkedIn", "d": SITE["linkedin"], "k": "Link", "u": SITE["linkedin"], "x": 1},
    ]
    for it, p in zip(items, PROJECTS):  # make stack terms searchable
        it["d"] = p["subtitle"] + " · " + ", ".join(p["stack"])
    items = [{k: e(v) if isinstance(v, str) and k != "u" else v for k, v in it.items()} for it in items]
    blob = json.dumps(items).replace("</", "<\\/")
    return f"""<div class="cmdk-back"></div>
<div class="cmdk" role="dialog" aria-modal="true" aria-label="Search">
  <input type="text" placeholder="Search projects, skills, sections…" aria-label="Search">
  <ul role="listbox"></ul>
  <div class="hint"><span><kbd>↑</kbd> <kbd>↓</kbd> move</span><span><kbd>↵</kbd> open</span><span><kbd>esc</kbd> close</span></div>
</div>
<script id="search-index" type="application/json">{blob}</script>
"""


def footer(root):
    return f"""<footer><div class="wrap">
  <span>© 2026 {e(SITE['name'])}. AI/ML Engineer</span>
  <span><a href="{e(SITE['github'])}">GitHub</a> · <a href="{e(SITE['linkedin'])}">LinkedIn</a> · <a href="mailto:{e(SITE['email'])}">Email</a></span>
</div></footer>
{search_index(root)}
<script src="{root}assets/js/site.js?v=plate2" defer></script>
</body></html>
"""


def metric_html(m, cls="metric"):
    frm = f'<div class="f">was <b>{e(m["from"])}</b></div>' if m.get("from") else ""
    return f'<div class="{cls}"><div class="v">{e(m["value"])}</div><div class="l">{e(m["label"])}</div>{frm}</div>'


def deck_url(p, root):
    d = p.get("deck") or ""
    return d if d.startswith("http") else (root + d if d else "")


def deck_btn(p, root):
    return f'<a class="link-btn" href="{e(deck_url(p, root))}" target="_blank" rel="noopener">{ICON["deck"]} Deck</a>' if p.get("deck") else ""


def project_card(p, root):
    kpis = "".join(f'<div class="kpi"><div class="v">{e(m["value"])}</div><div class="l">{e(m["label"])}</div></div>' for m in p["metrics"][:2])
    thumb = ""
    return f"""<a class="tile pcard reveal" data-cat="{p['category']}" href="{root}projects/{p['slug']}.html">
  {thumb}<span class="go">{ICON['ext']}</span>
  <span class="cat">{e(CATS[p['category']])}</span>
  <h3>{e(p['title'])}</h3>
  <p>{e(p['subtitle'])}</p>
  <div class="kpis">{kpis}</div>
</a>"""


def showcase(p):
    key = p['slug']
    if key == 'llm-evals-toolkit':
        art = '<div class="matrix" aria-hidden="true">' + '<i></i>'*24 + '</div><strong>13 / 24</strong><span>Cases passing every check</span>'
    elif key == 'ai-tutor-rag':
        art = '<div class="compare"><span>One pass</span><i style="--score:63.16%"></i><b>36/57</b><span>Agent</span><i style="--score:82.46%"></i><b>47/57</b></div><span>Full credit · LLM judge</span>'
    else:
        art = f'<img loading="lazy" src="{p["poster"]}" alt="Recorded comparison of a vehicle before and after plate blurring">'
    return f"""<article class="tile spotlight"><a href="projects/{key}.html" class="visual {key}" tabindex="-1" aria-hidden="true">{art}</a>
<div class="story"><small>{e(CATS[p['category']])}</small>
<h3><a href="projects/{key}.html">{e(p['title'])}</a></h3>
<p>{e(p['short'])}</p>
<div class="card-foot"><a class="link-btn pri" href="projects/{key}.html" aria-label="Case study for {e(p['title'])}">Case study {ICON['arrow']}</a>
<a class="link-btn" href="{e(p['repo'])}" aria-label="Code for {e(p['title'])}">{ICON['gh']} Code</a></div></div></article>"""


def build_index():
    s = SITE
    vision = json.loads((ROOT / "data/thresholds.json").read_text())
    counts = {c: sum(p["category"] == c for p in REST) for c in CATS}
    cats = {"all":"All", **CATS}
    filt = "".join(f'<button type="button" class="filter" data-cat="{c}" aria-pressed="{str(c=="all").lower()}">{e(label)} <span class="count">{len(REST) if c=="all" else counts[c]}</span></button>' for c,label in cats.items() if c=="all" or counts[c])
    cards = "\n".join(project_card(p, "") for p in REST)
    feats = "\n".join(showcase(p) for p in FEATURED)
    prs = "".join(f'<div class="tile pr"><h3>{e(x["title"])}</h3><p>{e(x["text"])}</p></div>' for x in s["principles"])
    exps = "".join(f'<div class="tile exp{" current" if i == 0 else ""}"><div class="when">{e(x["when"])}</div><div><h3>{e(x["role"])}</h3><div class="org">{e(x["org"])}</div><p>{e(x["text"])}</p></div></div>' for i,x in enumerate(s["experience"]))
    out = head(s['name']+' · AI/ML Engineer',s['intro'],'',s['site_url']) + nav("") + f"""
<main id="main">
<section id="top" class="hero"><div class="wrap hero-grid">
<div><span class="badge"><span class="pulse"></span>Open to AI/ML and applied scientist roles</span>
<h1>{e(s['headline'])}</h1>
<p class="lede">{e(s['intro'])}</p>
<div class="cta-row"><a class="btn btn-primary" href="#work">Selected work {ICON['arrow']}</a>
<a class="btn" href="#contact">Get in touch {ICON["mail"]}</a></div></div>
<article id="vision-demo" class="detector" aria-label="Interactive licence plate detection demo">
  <div class="lens-title"><strong>Licence plate privacy</strong><span>YOLOv8n · Replay</span></div>
  <div class="scene" role="img" aria-label="Two vehicles with plate detection boxes">
    <img src="assets/img/plate-scenes.jpg" width="1600" height="1600" fetchpriority="high" alt="Vehicle samples for licence plate detection">
    <div id="regions"></div>
    <span id="scene-label">Traffic · 2 boxes</span>
  </div>
  <div class="scene-controls" role="group" aria-label="Example scene">
    <button data-scene="3" aria-pressed="true">Traffic</button>
    <button data-scene="2" aria-pressed="false">Shadow</button>
    <button data-scene="1" aria-pressed="false">Angle</button>
    <button data-scene="0" aria-pressed="false">Close-up</button>
  </div>
  <div class="dial"><label for="cutoff">Confidence threshold</label><output id="threshold" for="cutoff">0.42</output></div>
  <input type="range" id="cutoff" min="5" max="100" step="1" value="42" aria-describedby="advice">
  <div class="presets"><button data-level="10">0.10 · More coverage</button><button data-level="42">0.42 · Balanced</button><button data-level="70">0.70 · Strict</button></div>
  <div class="sample-caption">Separate benchmark · 330 OpenALPR images</div>
  <div class="scores" aria-live="polite" aria-atomic="true">
    <div><b id="hits">325</b>Found</div><div><b id="misses">5</b>Missed</div><div><b id="extras">26</b>Extra boxes</div>
  </div>
  <p id="advice">Try 0.70 to see the distant plate slip through.</p>
  <div class="replay-info"><details><summary>How it works</summary>
    <p>Move the slider to filter saved detections on four example photos. Mint boxes show where the blur would apply. Amber outlines mark predictions below the threshold. The blur is illustrative.</p>
    <p>The counters use a separate run on 330 EU and US photos. One plate per image is labelled. A hit needs at least 50% intersection over union with that label. Extra boxes can cover unlabelled plates, so they cannot measure false positives.</p>
    <p>The model ran offline on an ARM64 Mac CPU. Nothing is uploaded. <a href="data/thresholds.json">Download recorded results</a></p>
  </details><a href="projects/license-plate-blurring.html">Case study ↗</a></div>
  <noscript><p>The recorded benchmark at 0.42 is shown. Enable JavaScript to change the threshold.</p></noscript>
  <script type="application/json" id="threshold-data">{json.dumps(vision, separators=(',', ':'))}</script>
</article>

</div></section>
<section class="section" id="work"><div class="wrap">
<div class="sec-head"><h2>Selected work</h2><a class="jump" href="#projects">Browse {len(REST)} more projects ↓</a></div>
<div class="stories">{feats}</div></div></section>
<section class="section" id="product"><div class="wrap"><div class="tile product">
<div><small>Live on Agensi · Developer tool</small><h2>Sales Report Auditor<br>for CSV and SQL</h2>
<p>Why did two sales reports differ by £329,348.51? A customer ID filter excluded 18,861 invoice lines. Toggle the filter to compare November 2011 totals from UCI Online Retail.</p>
<p>Ask your agent to check the totals, show its SQL and export a report. File analysis runs locally with Python 3.11+ and SQLite 3.37+.</p>
<div class="cta-row"><a class="btn btn-primary" href="{s['product_url']}">View on Agensi {ICON['ext']}</a>
<a class="btn" href="assets/sales-audit-report.pdf">Sample PDF {ICON['ext']}</a></div>
<div class="experiment">
<div class="lab"><span>Sales Report Auditor</span><span>Nov 2011</span></div>

<div class="switch" role="group" aria-label="Sales included"><button type="button" data-scope="all" aria-pressed="true">All sales</button><button type="button" data-scope="id" aria-pressed="false">With ID only</button></div>
<div aria-live="polite" aria-atomic="true"><strong id="amount">£1,461,756.25</strong>
<div class="total-bar" aria-hidden="true"><i></i><i></i></div>
<p id="meaning">84,445 eligible lines. The amber segment covers sales without a customer ID.</p></div>
</div>
</div><div><video controls preload="none" playsinline poster="assets/img/sales-report-auditor.png" src="assets/video/sales-report-auditor.mp4" aria-label="Sales audit walkthrough with on-screen text"></video>
<div class="caption">43-second walkthrough · <a href="projects/sql-query-env.html">Original OpenEnv project ↗</a></div>
<div class="caption">Adapted from <a href="https://doi.org/10.24432/C5BW33">D. Chen, Online Retail (2015)</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></div></div></div></div></section>
<section class="section" id="experience"><div class="wrap"><div class="sec-head"><h2>Experience &amp; education</h2></div><div class="timeline">{exps}</div></div></section>
<section class="section" id="projects"><div class="wrap">
<details class="library"><summary><span>More projects <b>{len(REST)}</b></span></summary>
<div class="filters" role="group" aria-label="Filter projects">{filt}</div>
<div class="grid">{cards}</div></details></div></section>
<section class="section" id="approach"><div class="wrap"><div class="sec-head"><h2>How I work</h2></div><div class="pr-grid">{prs}</div></div></section>
<section class="section" id="contact"><div class="wrap">
  <div class="tile contact reveal">
    <p class="eyebrow">// contact</p>
    <h2>What does your team need to <span class="grad-text">ship</span>?</h2>
    <p>I’m open to AI/ML engineering and applied scientist roles, remote or with relocation. Tell me about a model you need to deploy or an agent you need to trust.</p>
    <div class="cta-row">
      <a class="btn btn-primary" href="mailto:{e(s['email'])}">{ICON['mail']} {e(s['email'])}</a>
      {('<a class="btn" href="' + e(s['calendar']) + '" target="_blank" rel="noopener">' + ICON['cal'] + ' Book a call</a>') if s.get('calendar') else ''}
      <a class="btn" href="{e(s['linkedin'])}" target="_blank" rel="noopener">{ICON['in']} LinkedIn</a>
      <a class="btn" href="{e(s['github'])}" target="_blank" rel="noopener">{ICON['gh']} GitHub</a>
    </div>
  </div>
</div></section>
</main>
""" + footer("")
    (ROOT / "index.html").write_text(out)


def build_project(p, i):
    root = "../"
    allp = FEATURED + REST
    prev_p, next_p = allp[i - 1], allp[(i + 1) % len(allp)]
    metrics = "".join(f'<div class="tile reveal">{metric_html(m, "")}</div>' for m in p["metrics"][:3])
    flow = ""
    if p.get("pipeline"):
        nodes = '<span class="edge">→</span>'.join(f'<span class="node">{e(x)}</span>' for x in p["pipeline"])
        flow = f'<div class="tile reveal"><h2>Architecture</h2><div class="flow">{nodes}</div></div>'
    problem = f'<div class="tile reveal"><h2>The problem</h2><p>{e(p["problem"])}</p></div>' if p.get("problem") else ""
    approach = ""
    if p.get("approach"):
        approach = '<div class="tile reveal"><h2>What I built</h2><ol>' + "".join(f"<li>{e(a)}</li>" for a in p["approach"]) + "</ol></div>"
    evidence = ""
    if p.get("limit"):
        evidence = f'<div class="tile"><h2>Limits and next test</h2><p>{e(p["limit"])}</p><p><b>Next experiment</b> · {e(p["next_test"])}</p></div>'
    extra = ""
    if p.get("extra_repo"):
        extra = f'<a class="btn" href="{e(p["extra_repo"])}">{ICON["gh"]} Blood cell detection</a>'
    if p["slug"] == "license-plate-blurring":
        extra = '<a class="btn" href="../#vision-demo">Try the threshold demo</a>'
    if p.get("proof"):
        label, link = p["proof"]
        evidence += f'<div class="tile"><h2>Verify the result</h2><a class="jump" href="{e(link)}">{e(label)} ↗</a></div>'
    if p["slug"] == "sql-query-env":
        extra = '<a class="btn" href="../#product">Sales Report Auditor ↗</a>'
    if p.get("video"):
        pst = p.get("poster") or p.get("cover")
        poster = f' poster="{root}{e(pst)}"' if pst else ""
        demo = f'<div class="tile media-tile" id="demo"><video src="{root}{e(p["video"])}" controls muted playsinline preload="none"{poster}></video><div class="cap">{e(p.get("video_label") or "Demo recording of the running system")}</div></div>'
    else:
        demo = '<div class="demo-slot reveal"><div><b>Demo video coming soon.</b><br>A 60-second walkthrough of the running system will sit here.</div></div>'
        if p.get("cover"):
            demo = f'<div class="tile media-tile reveal"><img src="{root}{e(p["cover"])}" alt="{e(p["title"])}: output" loading="lazy"><div class="cap">Output of the running system</div></div>' + demo
    img = "".join(f'<figure class="tile media-tile figure reveal"><div class="paper"><img src="{root}{e(p[k])}" alt="{e(p["title"])}: evaluation chart" loading="lazy"></div><figcaption class="cap">From the repository\'s evaluation</figcaption></figure>' for k in ("image", "image2") if p.get(k))
    if p.get("deck", "").endswith(".pdf"):
        u = deck_url(p, root)
        demo += f'<div class="tile media-tile reveal"><object class="deck-embed" data="{e(u)}#view=FitH" type="application/pdf" aria-label="Project slides"><a href="{e(u)}">Open the pitch deck (PDF)</a></object><div class="cap">Project slides · <a href="{e(u)}" target="_blank" rel="noopener">open full screen</a></div></div>'
    stack = "".join(f'<span class="chip sm">{e(t)}</span>' for t in p["stack"])
    deck = f'<a class="btn" href="{e(deck_url(p, root))}" target="_blank" rel="noopener">{ICON["deck"]} Project slides</a>' if p.get("deck") else ""
    desc = p["tagline"] or p["subtitle"]
    out = head(f"{p['title']} · {SITE['name']}", desc, root, f"{SITE['site_url']}projects/{p['slug']}.html", p.get("share") or p.get("cover") or p.get("image", "")) + nav(root) + f"""
<main id="main"><div class="wrap">
<section class="cs-hero">
  <a class="crumb" href="{root}#work">← Selected work</a>
  <p class="eyebrow" style="margin-top:22px">// {e(CATS[p['category']]).lower()}</p>
  <h1>{e(p['title'])}</h1>
  <p class="sub">{e(p['subtitle'])}</p>
  <p class="tagline">{e(p['tagline'])}</p>
  <div class="cta-row" style="margin-top:22px">
    {'' if p.get('hide_repo') else f'<a class="btn btn-primary" href="{e(p["repo"])}" target="_blank" rel="noopener">{ICON["gh"]} {("Ultrasound code" if p.get("extra_repo") else "View the code")}</a>'}{extra}<a class="btn" href="#demo">{ICON['play']} Watch demo</a>{deck}
  </div>
  <div class="cs-metrics">{metrics}</div>
</section>
<div class="cs-grid">
  <div class="cs-main">{problem}{approach}{evidence}{flow}{img}{demo}</div>
  <aside class="cs-side">
    <div class="tile"><h3>Stack</h3><div class="tags">{stack}</div></div>
    <div class="tile"><h3>Links</h3><div class="links-col">
      {'' if p.get('hide_repo') else f'<a href="{e(p["repo"])}" target="_blank" rel="noopener"><span style="display:flex;gap:10px;align-items:center">{ICON["gh"]} Repository</span>{ICON["ext"]}</a>'}
      {('<a href="' + e(deck_url(p, root)) + '" target="_blank" rel="noopener"><span style="display:flex;gap:10px;align-items:center">' + ICON['deck'] + ' Project slides</span>' + ICON['ext'] + '</a>') if p.get('deck') else ''}
      <a href="mailto:{e(SITE['email'])}?subject={e('About ' + p['title'])}"><span style="display:flex;gap:10px;align-items:center">{ICON['mail']} Ask me about it</span></a>
    </div></div>
  </aside>
</div>
<nav class="next-proj" aria-label="More projects">
  <a class="tile" href="{prev_p['slug']}.html"><div class="k">← Previous</div><div class="t">{e(prev_p['title'])}</div></a>
  <a class="tile" href="{next_p['slug']}.html" style="text-align:right"><div class="k">Next →</div><div class="t">{e(next_p['title'])}</div></a>
</nav>
</div></main>
""" + footer(root)
    (ROOT / "projects" / f"{p['slug']}.html").write_text(out)


if __name__ == "__main__":
    (ROOT / "projects").mkdir(exist_ok=True)
    build_index()
    for i, p in enumerate(FEATURED + REST):
        build_project(p, i)
    urls = [SITE["site_url"]] + [f"{SITE['site_url']}projects/{p['slug']}.html" for p in FEATURED + REST]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE['site_url']}sitemap.xml\n")
    nf = head(f"Page not found · {SITE['name']}", "Page not found", "/", SITE["site_url"]) + nav("/") + f"""<main id="main"><div class="wrap" style="padding:120px 24px;text-align:center"><p class="eyebrow">// 404</p><h1 style="font-size:48px;letter-spacing:-.03em;margin:0 0 12px">This page doesn't exist.</h1><p style="color:var(--muted)">It may have moved. The work is all on the home page.</p><a class="btn btn-primary" href="/">Back to the portfolio {ICON['arrow']}</a></div></main>""" + footer("/")
    (ROOT / "404.html").write_text(nf)
    print(f"Built index.html and {len(PROJECTS)} case-study pages.")
