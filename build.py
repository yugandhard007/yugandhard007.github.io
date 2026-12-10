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
<link rel="stylesheet" href="{root}assets/css/site.css">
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
    <a href="{root}#work">Work</a><a href="{root}#projects">All projects</a><a href="{root}#approach">How I work</a><a href="{root}#experience">Experience</a><a href="{root}#contact">Contact</a>
  </nav>
  <div style="display:flex;gap:8px;align-items:center">
    <button class="kbd-btn" data-cmdk aria-label="Search projects">{ICON['search']}<span>Search</span><kbd>⌘K</kbd></button>
    <button class="kbd-btn menu-btn" aria-label="Menu" aria-expanded="false">{ICON['menu']}</button>
  </div>
</div></header>
"""


def search_index(root):
    items = [{"t": p["title"], "d": p["subtitle"], "k": CATS[p["category"]], "u": f"{root}projects/{p['slug']}.html"} for p in PROJECTS]
    items += [
        {"t": "Experience", "d": "Roles and education", "k": "Section", "u": f"{root}#experience"},
        {"t": "How I build", "d": "Evals, guardrails, deterministic maths", "k": "Section", "u": f"{root}#approach"},
        {"t": "Contact", "d": SITE["email"], "k": "Section", "u": f"{root}#contact"},
        *([{"t": "Book a call", "d": "Intro call (Calendly)", "k": "Link", "u": SITE["calendar"], "x": 1}] if SITE.get("calendar") else []),
        {"t": "GitHub", "d": SITE["github"], "k": "Link", "u": SITE["github"], "x": 1},
        {"t": "LinkedIn", "d": SITE["linkedin"], "k": "Link", "u": SITE["linkedin"], "x": 1},
    ]
    for it, p in zip(items, PROJECTS):  # make stack terms searchable
        it["d"] = p["subtitle"] + " · " + ", ".join(p["stack"][:5])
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
  <span>© 2026 {e(SITE['name'])}. Built by hand: HTML, CSS and a little JavaScript.</span>
  <span><a href="{e(SITE['github'])}">GitHub</a> · <a href="{e(SITE['linkedin'])}">LinkedIn</a> · <a href="mailto:{e(SITE['email'])}">Email</a></span>
</div></footer>
{search_index(root)}
<script src="{root}assets/js/site.js" defer></script>
</body></html>
"""


def cover(p):
    steps = p.get("pipeline") or []
    if not steps:
        return f'<div class="cover"><div class="cover-flow"><span class="node">{e(p["title"])}</span></div></div>'
    parts = []
    for i, s in enumerate(steps[:6]):
        if i:
            parts.append('<span class="edge">→</span>')
        parts.append(f'<span class="node">{e(s)}</span>')
    return f'<div class="cover" aria-hidden="true"><div class="cover-flow">{"".join(parts)}</div></div>'


def media(p, root, cls=""):
    if p.get("video"):
        pst = p.get("poster") or p.get("cover")
        poster = f' poster="{root}{e(pst)}"' if pst else ""
        return f'<video src="{root}{e(p["video"])}"{poster} muted loop playsinline preload="none" data-hover aria-label="{e(p["title"])} demo"></video>'
    if p.get("cover"):
        return f'<img src="{root}{e(p["cover"])}" alt="{e(p["title"])}" loading="lazy" decoding="async">'
    return cover(p)


def metric_html(m, cls="metric"):
    frm = f'<div class="f">was <b>{e(m["from"])}</b></div>' if m.get("from") else ""
    return f'<div class="{cls}"><div class="v">{e(m["value"])}</div><div class="l">{e(m["label"])}</div>{frm}</div>'


def first_sentence(t):
    t = (t or "").strip()
    i = t.find(". ")
    return t if i < 0 else t[: i + 1]


def deck_url(p, root):
    d = p.get("deck") or ""
    return d if d.startswith("http") else (root + d if d else "")


def deck_btn(p, root):
    return f'<a class="link-btn" href="{e(deck_url(p, root))}" target="_blank" rel="noopener">{ICON["deck"]} Deck</a>' if p.get("deck") else ""


def featured_card(p, i, root):
    wide = " wide" if i == 0 else ""
    tags = "".join(f'<span class="chip sm">{e(t)}</span>' for t in p["stack"][:6])
    metrics = "".join(metric_html(m) for m in p["metrics"][:3])
    play = f'<span class="chip sm play">{ICON["play"]}&nbsp;hover to play</span>' if p.get("video") else ""
    return f"""<article class="tile feat{wide} reveal">
  <a class="feat-media" href="{root}projects/{p['slug']}.html" tabindex="-1" aria-hidden="true">{media(p, root)}<span class="num">0{i+1} · {e(CATS[p['category']])}</span>{play}</a>
  <div class="feat-body">
    <h3><a href="{root}projects/{p['slug']}.html">{e(p['title'])}</a></h3>
    <p class="sub">{e(p['subtitle'])}</p>
    {('<p class="prob"><b>Problem.</b> ' + e(first_sentence(p['problem'])) + '</p>') if p.get('problem') else ''}
    <div class="metrics">{metrics}</div>
    <div class="tags">{tags}</div>
    <div class="card-foot">
      <a class="link-btn pri" href="{root}projects/{p['slug']}.html">Case study {ICON['arrow']}</a>
      <a class="link-btn" href="{e(p['repo'])}" target="_blank" rel="noopener">{ICON['gh']} Code</a>
      {deck_btn(p, root)}
    </div>
  </div>
</article>"""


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


def hero_demo():
    p = BY_SLUG.get(SITE.get("hero_demo", "")) or next((p for p in FEATURED if p.get("video")), None)
    if not p or not p.get("video"):
        return ""
    pst = p.get("poster") or p.get("cover")
    poster = f' poster="{e(pst)}"' if pst else ""
    return f"""<a class="term hero-demo reveal" href="projects/{p['slug']}.html"><div class="term-bar"><i></i><i></i><i></i><span>live demo · {e(p['title'])}</span><span class="demo-go">case study →</span></div>
    <video src="{e(p['video'])}"{poster} autoplay muted loop playsinline></video></a>"""


def hire_strip():
    h = SITE.get("hire")
    if not h:
        return ""
    items = "".join(f"<li>{e(x)}</li>" for x in h["items"])
    cal = f'<a class="btn" href="{e(SITE["calendar"])}" target="_blank" rel="noopener">{ICON["cal"]} Book a call</a>' if SITE.get("calendar") else ""
    return f"""<div class="tile hire reveal"><div><p class="label">Hire me</p><div class="hire-t">{e(h['title'])}</div></div>
    <ul>{items}</ul><div class="hire-cta"><a class="btn btn-primary" href="mailto:{e(SITE['email'])}">{ICON['mail']} Email me</a>{cal}</div></div>"""


def terminal():
    rows = SITE.get("terminal", [])
    lines = "".join(f'<div class="tl" style="--d:{i}"><span class="tn">{e(r[0])}</span><span class="tv">{e(r[1])}</span><span class="ok">PASS</span></div>' for i, r in enumerate(rows))
    return f"""<div class="term reveal" aria-label="Evaluation results summary">
    <div class="term-bar"><i></i><i></i><i></i><span>~/portfolio · make eval</span></div>
    <div class="term-body"><div class="tl cmd" style="--d:0"><span class="p">$</span> make eval --all --gate</div>{lines}
    <div class="tl gate" style="--d:{len(rows)+1}">release gate: <b>SHIP</b> <span class="cur"></span></div></div>
  </div>"""


def build_index():
    s = SITE
    stats = "".join(f'<div><div class="stat-num" data-count="{x["value"]}" data-suffix="{e(x["suffix"])}">{x["value"]}{e(x["suffix"])}</div><div class="stat-lab">{e(x["label"])}</div></div>' for x in s["stats"])
    half = len(s["stack"]) // 2
    row = lambda items: "".join(f'<span class="chip">{e(t)}</span>' for t in items)
    m1, m2 = row(s["stack"][:half]), row(s["stack"][half:])
    feats = "\n".join(featured_card(p, i, "") for i, p in enumerate(FEATURED))
    counts = {c: sum(1 for p in PROJECTS if p["category"] == c) for c in CATS}
    filt = f'<button class="filter" data-cat="all" aria-pressed="true">All<span class="count">{len(PROJECTS)}</span></button>' + "".join(
        f'<button class="filter" data-cat="{c}" aria-pressed="false">{e(l)}<span class="count">{counts[c]}</span></button>' for c, l in CATS.items() if counts[c])
    cards = "\n".join(project_card(p, "") for p in FEATURED + REST)
    prs = "".join(f'<div class="tile pr reveal"><div class="ico">0{i+1}</div><h3>{e(x["title"])}</h3><p>{e(x["text"])}</p></div>' for i, x in enumerate(s["principles"]))
    exps = "".join(f'<div class="tile exp reveal{" current" if i == 0 else ""}"><div class="when">{e(x["when"])}</div><div><h3>{e(x["role"])}</h3><div class="org">{e(x["org"])}</div><p>{e(x["text"])}</p></div></div>' for i, x in enumerate(s["experience"]))
    resume = f'<a class="btn" href="{e(s["resume"])}" target="_blank" rel="noopener">Résumé {ICON["ext"]}</a>' if s.get("resume") else ""
    words = json.dumps(["agentic AI systems", "RAG you can cite", "LLM evaluation", "computer vision in production"])
    desc = f"{s['name']}: {s['role']}. {s['intro']}"
    out = head(f"{s['name']} · {s['role']}", desc, "", s["site_url"]) + nav("") + f"""
<main id="main">
<section class="hero" id="top"><canvas id="net" aria-hidden="true"></canvas><div class="wrap">
  <div class="hero-grid"><div>
  <span class="badge"><span class="pulse"></span>{e(s['available'])}</span>
  <h1>{e(s['headline'])}</h1>
  <p class="who">&gt; {e(s['name'])} · {e(s['role'])}<br>&gt; building <span class="typed" data-words='{e(words)}'></span></p>
  <p class="lede">{e(s['intro'])}</p>
  <div class="cta-row">
    <a class="btn btn-primary" href="#work">See the work {ICON['arrow']}</a>
    <a class="btn" href="mailto:{e(s['email'])}">{ICON['mail']} Get in touch</a>
    {('<a class="btn" href="' + e(s['calendar']) + '" target="_blank" rel="noopener">' + ICON['cal'] + ' Book a call</a>') if s.get('calendar') else ''}
    {resume}
  </div>
  </div>
  {hero_demo() or terminal()}
  </div>
  <div class="bento">
    <div class="tile t-now reveal"><p class="label">Now</p><div class="now-role">{e(s['now']['title'])}</div><div class="now-org">{e(s['now']['org'])}</div><p class="now-text">{e(s['now']['text'])}</p></div>
    <div class="tile t-stat reveal">{stats}</div>
    <div class="tile t-stack reveal"><p class="label">Tools I ship with</p>
      <div class="marquee"><div class="marquee-track">{m1}</div><div class="marquee-track" aria-hidden="true">{m1}</div></div>
      <div class="marquee rev"><div class="marquee-track">{m2}</div><div class="marquee-track" aria-hidden="true">{m2}</div></div>
    </div>
    <div class="tile t-loc reveal"><p class="label">Find me</p><div class="links-col">
      <a href="{e(s['github'])}" target="_blank" rel="noopener"><span style="display:flex;gap:10px;align-items:center">{ICON['gh']} GitHub</span>{ICON['ext']}</a>
      <a href="{e(s['linkedin'])}" target="_blank" rel="noopener"><span style="display:flex;gap:10px;align-items:center">{ICON['in']} LinkedIn</span>{ICON['ext']}</a>
      {('<a href="' + e(s['calendar']) + '" target="_blank" rel="noopener"><span style="display:flex;gap:10px;align-items:center">' + ICON['cal'] + ' Book a call</span>' + ICON['ext'] + '</a>') if s.get('calendar') else ''}
      <a href="mailto:{e(s['email'])}"><span style="display:flex;gap:10px;align-items:center">{ICON['mail']} <span class="lab">{e(s['email'])}</span></span></a>
    </div></div>
  </div>
  {hire_strip()}
</div></section>

<section class="section" id="work"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">// featured work</p><h2>Five systems, five numbers<br>that moved.</h2></div>
  <p>Each one ships with a labelled test set, a baseline and a reproducible result. Open a case study for the problem, the architecture and what I would do next.</p></div>
  <div class="feat-grid">
{feats}
  </div>
</div></section>

<section class="section" id="projects"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">// everything else</p><h2>All projects</h2></div><div class="filters" role="group" aria-label="Filter projects">{filt}</div></div>
  <div class="grid">
{cards}
  </div>
</div></section>

<section class="section" id="approach"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">// working style</p><h2>How I work</h2></div></div>
  <div class="pr-grid">{prs}</div>
</div></section>

<section class="section" id="experience"><div class="wrap">
  <div class="sec-head"><div><p class="eyebrow">// experience</p><h2>Where I've worked</h2></div></div>
  <div class="timeline">{exps}</div>
</div></section>

<section class="section" id="contact"><div class="wrap">
  <div class="tile contact reveal">
    <p class="eyebrow">// contact</p>
    <h2>Building something with <span class="grad-text">AI</span>?</h2>
    <p>I'm open to AI/ML engineer and applied scientist roles, and to scoped freelance work on agents, RAG, evaluation and computer vision.</p>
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
    if p.get("video"):
        pst = p.get("poster") or p.get("cover")
        poster = f' poster="{root}{e(pst)}"' if pst else ""
        demo = f'<div class="tile media-tile reveal"><video src="{root}{e(p["video"])}" controls muted loop playsinline preload="metadata"{poster}></video><div class="cap">{e(p.get("video_label") or "Demo recording of the running system")}</div></div>'
    else:
        demo = '<div class="demo-slot reveal"><div><b>Demo video coming soon.</b><br>A 60-second walkthrough of the running system will sit here.</div></div>'
        if p.get("cover"):
            demo = f'<div class="tile media-tile reveal"><img src="{root}{e(p["cover"])}" alt="{e(p["title"])}: output" loading="lazy"><div class="cap">Output of the running system</div></div>' + demo
    img = "".join(f'<figure class="tile media-tile figure reveal"><div class="paper"><img src="{root}{e(p[k])}" alt="{e(p["title"])}: evaluation chart" loading="lazy"></div><figcaption class="cap">From the repository\'s evaluation</figcaption></figure>' for k in ("image", "image2") if p.get(k))
    if p.get("deck", "").endswith(".pdf"):
        u = deck_url(p, root)
        demo += f'<div class="tile media-tile reveal"><object class="deck-embed" data="{e(u)}#view=FitH" type="application/pdf" aria-label="Pitch deck"><a href="{e(u)}">Open the pitch deck (PDF)</a></object><div class="cap">Pitch deck · <a href="{e(u)}" target="_blank" rel="noopener">open full screen</a></div></div>'
    stack = "".join(f'<span class="chip sm">{e(t)}</span>' for t in p["stack"])
    deck = f'<a class="btn" href="{e(deck_url(p, root))}" target="_blank" rel="noopener">{ICON["deck"]} Pitch deck</a>' if p.get("deck") else ""
    desc = f"{p['title']}: {p['subtitle']}. {p['tagline']}"
    out = head(f"{p['title']} · {SITE['name']}", desc, root, f"{SITE['site_url']}projects/{p['slug']}.html", p.get("cover") or p.get("image", "")) + nav(root) + f"""
<main id="main"><div class="wrap">
<section class="cs-hero">
  <a class="crumb" href="{root}#work">← All work</a>
  <p class="eyebrow" style="margin-top:22px">// {e(CATS[p['category']]).lower()}</p>
  <h1>{e(p['title'])}</h1>
  <p class="sub">{e(p['subtitle'])}</p>
  <p class="tagline">{e(p['tagline'])}</p>
  <div class="cta-row" style="margin-top:22px">
    {'' if p.get('hide_repo') else f'<a class="btn btn-primary" href="{e(p["repo"])}" target="_blank" rel="noopener">{ICON["gh"]} View the code</a>'}{deck}
  </div>
  <div class="cs-metrics">{metrics}</div>
</section>
<div class="cs-grid">
  <div class="cs-main">{problem}{demo}{flow}{approach}{img}</div>
  <aside class="cs-side">
    <div class="tile"><h3>Stack</h3><div class="tags">{stack}</div></div>
    <div class="tile"><h3>Links</h3><div class="links-col">
      {'' if p.get('hide_repo') else f'<a href="{e(p["repo"])}" target="_blank" rel="noopener"><span style="display:flex;gap:10px;align-items:center">{ICON["gh"]} Repository</span>{ICON["ext"]}</a>'}
      {('<a href="' + e(deck_url(p, root)) + '" target="_blank" rel="noopener"><span style="display:flex;gap:10px;align-items:center">' + ICON['deck'] + ' Pitch deck</span>' + ICON['ext'] + '</a>') if p.get('deck') else ''}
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
