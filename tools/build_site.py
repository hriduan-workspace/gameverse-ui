#!/usr/bin/env python3
"""GameVerse UI rebuild generator. Emits the whole static site from shared templates.
Run: python3 tools/build_site.py   (from the gameverse-ui folder)
No dependencies. Relative URLs only, so the site works at a domain root
and under the GitHub Pages project subpath alike.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_base_url():
    """One central base URL from site.config.json at the repo root.
    Canonical tags, Open Graph URLs, sitemap, robots plus structured data
    all derive from this single value. Change it, regenerate, redeploy."""
    config_path = os.path.join(ROOT, "site.config.json")
    with open(config_path, encoding="utf-8") as handle:
        config = json.load(handle)
    return config["baseUrl"].rstrip("/")


BASE_URL = load_base_url()
PAGES_BASE = BASE_URL
LIVE = "https://game-verse.live"
CONSORTIUM = "https://hriduan-workspace.github.io/omor-consortium/"
TECHNOGALAXY = "https://technogalaxy.tech/"
AKAMAI_URL = LIVE + "/news/akamai-delivered-nearly-2-exabytes-of-gta-6-and-blocked-a-471-gbps-attack/"
LUCIA_URL = LIVE + "/news/gta-6-lucia-steps-into-live-action-in-travis-scott-music-video/"

STORIES = [
    {
        "label": "Reported", "cat": "GTA 6", "date": "27 December 2026",
        "title": "Akamai Delivered Nearly 2 Exabytes of GTA 6 Traffic and Blocked a 471 Gbps Attack",
        "url": AKAMAI_URL, "art": "city",
        "excerpt": "Network reporting from Akamai puts GTA 6 delivery traffic near two exabytes. "
                   "The same reporting describes a 471 Gbps attack that was blocked.",
    },
    {
        "label": "Reported", "cat": "Culture", "date": "24 December 2026",
        "title": "GTA 6 Lucia Steps Into Live Action in a Travis Scott Music Video",
        "url": LUCIA_URL, "art": "neon",
        "excerpt": "Lucia appears in live action inside a Travis Scott music video. "
                   "GameVerse separates the verified appearance from fan speculation around it.",
    },
    {
        "label": "Unconfirmed", "cat": "Industry", "date": "30 December 2026",
        "title": "Boobie Ike Likeness Lawsuit Claims Remain Allegations",
        "url": LIVE + "/", "art": "court",
        "excerpt": "A likeness lawsuit connected to GTA 6 carries claims that stay unproven. "
                   "GameVerse labels every allegation clearly until a court record settles it.",
    },
    {
        "label": "Estimate", "cat": "GTA 6", "date": "31 December 2026",
        "title": "GTA 6 Sales Figures Circulate as Estimates, Not Official Totals",
        "url": LIVE + "/", "art": "chart",
        "excerpt": "Sales numbers around GTA 6 come from estimates. "
                   "No official total is stated here, so the estimate label stays on every figure.",
    },
]

GUIDES = [
    ("Beginner", "How GameVerse evidence labels work", "Start here before trusting any GTA 6 claim.", "In preparation"),
    ("Beginner", "Confirmed, reported, unconfirmed: a plain guide", "Three labels explained with real examples.", "In preparation"),
    ("Trophy", "Trophy and achievement desk", "Verified lists only. Nothing is published from leaks.", "In preparation"),
    ("Settings", "Settings and performance desk", "Tested settings wait for verified hardware reporting.", "In preparation"),
    ("Performance", "Performance mode versus quality mode", "Frame data will come from measured tests, never guesses.", "In preparation"),
]

PLAY_TILES = [
    ("Arcade", "Arcade shelf", "Quick sessions built for the browser."),
    ("Racing", "Racing shelf", "Short races with no download step."),
    ("Sports", "Sports shelf", "Fast matches between articles."),
    ("Puzzle", "Puzzle shelf", "Calm challenges for a quiet minute."),
]


# Exact approved-design imagery. Generated to match the concept subject,
# composition, palette, placement. No living creatures. No palm trees.
IMAGES = {
    "hero": ("assets/img/hero-vice-skyline-vi-controller.jpg", 2400, 1350,
             "Vice City style neon skyline at dusk with a gradient sun, glowing VI letters, "
             "lime light trails plus a black game controller. Abstract concept art, not gameplay."),
    "hub": ("assets/img/gta6-hub-neon-vi-controller.jpg", 2016, 1344,
            "Giant neon VI letters over a dark city skyline with a black game controller. "
            "Abstract concept art, not gameplay."),
    "card": ("assets/img/card-handheld-neon-circuit.jpg", 1600, 1072,
             "Handheld gaming console lit in lime plus magenta against glowing circuit traces. "
             "Illustrative artwork."),
    "play": ("assets/img/play-arcade-cabinet-neon.jpg", 1600, 1072,
             "Neon arcade cabinet with geometric game shapes plus a floating controller outline. "
             "Illustrative artwork."),
}

# Story art keys map onto the exact images with distinct crops.
ART_IMAGE = {
    "city": ("hero", "72% center"),
    "neon": ("hub", "50% center"),
    "court": ("card", "28% center"),
    "chart": ("card", "74% center"),
    "guide": ("hub", "18% center"),
    "arcade": ("play", "50% center"),
    "racing": ("hero", "84% center"),
    "sports": ("card", "58% center"),
    "puzzle": ("play", "16% center"),
}


def img_tag(prefix, key, cls, position="50% center", eager=False):
    path, width, height, alt = IMAGES[key]
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="{prefix}{path}" width="{width}" height="{height}" '
            f'alt="{esc(alt)}" {loading} decoding="async" '
            f'style="object-position:{position}">')


def art_img(prefix, kind, cls):
    key, position = ART_IMAGE.get(kind, ART_IMAGE["city"])
    return img_tag(prefix, key, cls, position)


def esc(text):
    return html.escape(text, quote=True)


def pill(label):
    return f'<span class="pill pill-{label.lower()}">{esc(label)}</span>'


def logo_svg():
    return '''<svg class="logo-mark" viewBox="0 0 48 48" role="img" aria-label="GameVerse logo">
  <path d="M8 6 h30 l-6 10 H20 v16 h12 l-3 6 H20 l-4 6 H6 l6-12 V14 Z" fill="var(--accent)"/>
  <path d="M26 20 h16 l-8 22 h-9 l6-14 h-9 Z" fill="var(--magenta-solid)"/>
</svg>'''


NAV = [
    ("GTA 6", "gta-6/"), ("News", "news/"), ("Updates", "news/#updates"),
    ("Industry", "news/#industry"), ("Guides", "gta-6/#guides"),
    ("Reviews", "news/#reviews"), ("Play", "play/"),
]


def head(title, desc, route, prefix, jsonld_type="WebPage"):
    canonical = PAGES_BASE + "/" + route
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GameVerse">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{PAGES_BASE}/assets/img/hero-vice-skyline-vi-controller.jpg">
<meta property="og:image:alt" content="Vice City style neon skyline with glowing VI letters plus a game controller. Abstract concept art, not gameplay.">
<meta name="twitter:card" content="summary">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Crect width='48' height='48' rx='10' fill='%23081226'/%3E%3Ctext x='24' y='33' font-size='24' font-family='Georgia' font-weight='700' fill='%23aef20a' text-anchor='middle'%3EGV%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="{prefix}assets/tokens.css">
<link rel="stylesheet" href="{prefix}assets/site.css">
<script>
(function(){{try{{var t=localStorage.getItem('gv-theme');
if(t!=='dark'&&t!=='light'){{t=window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';}}
document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();
</script>
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"{jsonld_type}","name":{json.dumps(title)},
"url":"{canonical}","publisher":{{"@type":"Organization","name":"GameVerse","url":"{LIVE}/"}}}}
</script>
</head>'''


def header(prefix, current):
    nav = "".join(
        f'<a href="{prefix}{href}"{" aria-current=\"page\"" if label == current else ""}>{label}</a>'
        for label, href in NAV)
    return f'''<body>
<a class="skip-link" href="#main">Skip to main content</a>
<div class="utility-bar">
  <p class="utility-date"><span class="live-dot" aria-hidden="true"></span>
  Thursday, 1 January 2027 <span class="utility-sep" aria-hidden="true">|</span>
  The Arcade Press. Gaming news first.</p>
  <p class="utility-latest">Latest: <a href="{AKAMAI_URL}">Akamai GTA 6 traffic report</a>
  <span class="utility-sep" aria-hidden="true">|</span>
  <a href="https://www.facebook.com/profile.php?id=61595439840188" aria-label="GameVerse on Facebook">Facebook</a>
  <a href="https://www.instagram.com/gameversearcade/" aria-label="GameVerse on Instagram">Instagram</a></p>
</div>
<header class="site-header">
  <a class="brand" href="{prefix if prefix else './'}" aria-label="GameVerse home">
    {logo_svg()}
    <span class="brand-text"><span class="brand-name">GAME<span class="brand-accent">VERSE</span></span>
    <span class="brand-sub">ARCADE PRESS</span></span>
  </a>
  <nav class="main-nav" aria-label="Main navigation">{nav}</nav>
  <form class="search-pill" role="search" data-search-form data-news-href="{prefix}news/">
    <label class="visually-hidden" for="site-search">Search stories on this page</label>
    <input id="site-search" type="search" name="q" placeholder="Search GameVerse" autocomplete="off">
    <button type="submit" aria-label="Search">Go</button>
  </form>
  <a class="subscribe-btn" href="#briefing">Subscribe <span aria-hidden="true">&rarr;</span></a>
  <button class="theme-toggle" type="button" data-theme-toggle aria-pressed="false"
          aria-label="Switch colour theme">Theme</button>
</header>
<p class="tagline">Your newsroom. Your rules.</p>'''


def footer(prefix):
    return f'''<footer class="site-footer">
  <div class="footer-grid">
    <div>
      <p class="footer-brand">GAME<span class="brand-accent">VERSE</span></p>
      <p>Articles first. Games second. Every claim carries an evidence label.</p>
      <p><a href="{LIVE}/">Read the live publication</a></p>
    </div>
    <nav aria-label="Footer navigation">
      <h2>Sections</h2>
      <a href="{prefix}gta-6/">GTA 6 Hub</a>
      <a href="{prefix}news/">News</a>
      <a href="{prefix}play/">Play</a>
      <a href="{prefix}about/">About</a>
      <a href="{prefix}contact/">Contact</a>
    </nav>
    <div>
      <h2>Network</h2>
      <p><a href="https://hriduan-workspace.github.io/omor-consortium/">Omor Consortium</a> is the hub for the wider group.</p>
      <p><a href="https://technogalaxy.tech/">TechnoGalaxy</a> for evidence-led technology coverage.</p>
      <p>Only interconnected destinations are linked from GameVerse.</p>
    </div>
    <div>
      <h2>Standards</h2>
      <p>Confirmed, reported, unconfirmed, speculation plus estimate stay separate labels.</p>
      <p>Unknown details read as Not stated. Nothing is invented to fill a gap.</p>
    </div>
  </div>
  <p class="footer-legal">&copy; 2027 GameVerse. Articles first. Games second.</p>
</footer>
<script src="{prefix}assets/site.js" defer></script>
</body>
</html>
'''


def story_card(story, prefix):
    return f'''<article class="story-card" data-search-item data-module="story-card">
  <a class="story-art" href="{story['url']}">{art_img(prefix, story['art'], 'thumb-art')}</a>
  <p class="card-meta">{pill(story['label'])} <span class="card-cat">{esc(story['cat'])}</span></p>
  <h3><a href="{story['url']}">{esc(story['title'])}</a></h3>
  <p>{esc(story['excerpt'])}</p>
  <p class="card-date">{esc(story['date'])}</p>
</article>'''


def latest_rows(prefix=""):
    rows = ""
    for s in STORIES:
        rows += f'''<li data-search-item><a href="{s['url']}">{art_img(prefix, s['art'], 'thumb-art')}
        <span><strong>{esc(s['title'])}</strong>
        <small>{pill(s['label'])} {esc(s['date'])} <span aria-hidden="true">&middot;</span> {esc(s['cat'])}</small></span></a></li>'''
    return rows


def guides_rows():
    rows = ""
    for cat, title, note, status in GUIDES:
        rows += f'''<li data-guide-item data-cat="{cat.lower()}" data-search-item>
        <span class="guide-icon" aria-hidden="true">&#9656;</span>
        <span class="guide-text"><strong>{esc(title)}</strong><small>{esc(cat)}. {esc(note)}</small></span>
        <span class="guide-status">{esc(status)}</span></li>'''
    return rows


def play_strip(prefix):
    tiles = ""
    for cat, title, note in PLAY_TILES:
        tiles += f'''<a class="play-tile" data-play-item data-cat="{cat.lower()}" href="{LIVE}/">
        {art_img(prefix, cat.lower(), 'thumb-art')}
        <span><strong>{esc(title)}</strong><small>{esc(note)}</small>
        <span class="play-now">Play on the live site</span></span></a>'''
    chips = "".join(
        f'<button type="button" class="chip{" chip-active" if c == "All" else ""}" data-play-chip="{c.lower()}">{c}</button>'
        for c in ["All", "Arcade", "Racing", "Sports", "Puzzle"])
    return f'''<section class="play-strip" data-module="play-strip" aria-labelledby="play-strip-title">
  <div class="play-strip-head">
    <h2 id="play-strip-title"><span class="play-badge" aria-hidden="true">&#9654;</span> Play While You Read</h2>
    <p>Browser games stay secondary here. News keeps the front page.</p>
    <div class="chip-row" role="group" aria-label="Filter game shelves">{chips}</div>
  </div>
  <div class="play-tiles">{tiles}</div>
  <p class="play-note">Free browser games live on <a href="{LIVE}/">game-verse.live</a>.
  No downloads. No sign-ups. Your arcade, your rules.</p>
</section>'''


def briefing_panel():
    return '''<section class="briefing-panel" id="briefing" data-module="briefing" aria-labelledby="briefing-title">
  <p class="briefing-eyebrow">THE ARCADE PRESS BRIEFING</p>
  <h2 id="briefing-title">Gaming news.<br>No noise.</h2>
  <p>The biggest stories plus guides plus drops, gathered with evidence labels intact.</p>
  <form class="briefing-form" data-briefing-form>
    <label class="visually-hidden" for="briefing-email">Email address</label>
    <input id="briefing-email" type="email" name="email" placeholder="Your email address" required>
    <button type="submit">Sign up</button>
  </form>
  <p class="briefing-note" data-briefing-note>Local demo form. No mailing list sits behind it yet,
  so no address is stored or sent anywhere.</p>
</section>'''



def home_page():
    prefix = ""
    lead = STORIES[0]
    top_cards = "".join(story_card(s, prefix) for s in STORIES[1:]) + f'''<article class="story-card" data-search-item data-module="story-card">
  <a class="story-art" href="about/">{art_img(prefix, 'guide', 'thumb-art')}</a>
  <p class="card-meta">{pill('Guide')} <span class="card-cat">Standards</span></p>
  <h3><a href="about/">How GameVerse Labels Evidence Before Publishing</a></h3>
  <p>Confirmed, reported, unconfirmed, speculation plus estimate each mean one thing here.
  The label travels with the claim everywhere it appears.</p>
  <p class="card-date">Editorial standard</p>
</article>'''
    patch_rows = "".join(
        f'''<tr data-search-item><td><a href="{s['url']}">{esc(s['title'])}</a></td>
        <td>{pill(s['label'])}</td><td>{esc(s['cat'])}</td><td>{esc(s['date'])}</td></tr>'''
        for s in STORIES)
    guide_chips = "".join(
        f'<button type="button" class="chip{" chip-active" if c == "All" else ""}" data-guide-chip="{c.lower()}">{c}</button>'
        for c in ["All", "Beginner", "Trophy", "Settings", "Performance"])
    return head(
        "GameVerse Arcade Press. GTA 6 news first, browser games second",
        "GameVerse puts GTA 6 reporting first with clear evidence labels. "
        "Browser games stay a secondary shelf near the bottom of the page.",
        "", prefix, "WebSite") + header(prefix, "GTA 6") + f'''
<main id="main" class="page-shell">
  <div class="hero-grid">
    <section class="hero-panel" data-module="hero" aria-labelledby="lead-title">
      {img_tag(prefix, 'hero', 'hero-art', '72% center', eager=True)}
      <div class="hero-shade" aria-hidden="true"></div>
      <div class="hero-copy">
        <p class="hero-pills">{pill('Reported')} <span class="pill pill-outline">Editor pick</span></p>
        <p class="hero-eyebrow">GTA 6 <span aria-hidden="true">&mdash;</span> LEAD STORY</p>
        <h1 id="lead-title">GTA 6 Traffic Hit Nearly <em class="accent-magenta">2 Exabytes</em>
        While a <em class="accent-lime">471 Gbps</em> Attack Was Blocked</h1>
        <p class="hero-standfirst">Akamai reporting puts GTA 6 delivery traffic near two exabytes.
        The same reporting describes a heavy attack that never reached players.
        GameVerse keeps the figures labelled as reported, never dressed as official totals.</p>
        <p class="byline"><span class="byline-mark" aria-hidden="true">GV</span>
        <span><strong>GameVerse Newsroom</strong><small>27 December 2026</small></span>
        <a class="read-link" href="{lead['url']}">Read the full story <span aria-hidden="true">&rarr;</span></a></p>
        <div class="takeaways">
          <h2>KEY TAKEAWAYS</h2>
          <ul>
            <li>Akamai delivered nearly 2 exabytes of GTA 6 traffic, per its reporting.</li>
            <li>A 471 Gbps attack was blocked, per the same reporting.</li>
            <li>Official Rockstar totals stay Not stated until Rockstar publishes them.</li>
          </ul>
        </div>
        <p class="source-chips"><span>Source: Akamai reporting</span>
        <a href="{lead['url']}">Full article on game-verse.live</a>
        <a href="gta-6/">GTA 6 Hub</a></p>
        <p class="art-note">Vice City style abstract concept art. Not gameplay.</p>
      </div>
    </section>
    <aside class="rail" aria-label="Evidence rail">
      <section class="panel" data-module="rumour-meter" aria-labelledby="rumour-title">
        <h2 id="rumour-title">Rumour Meter</h2>
        <p class="panel-sub">GTA 6 release timing claims</p>
        <p class="meter-state">Unverified</p>
        <div class="meter" role="img" aria-label="Meter marker sits at unverified, between unlikely and very likely">
          <span class="meter-marker"></span>
        </div>
        <p class="meter-scale"><span>Unlikely</span><span>Very likely</span></p>
        <p class="panel-note">No percentage is published here. No verified signal count exists,
        so a number would pretend to know more than the evidence allows.</p>
      </section>
      <section class="panel" data-module="verified-facts" aria-labelledby="facts-title">
        <h2 id="facts-title">Verified Facts</h2>
        <ul class="fact-list">
          <li>Every GameVerse claim carries an evidence label.</li>
          <li>Browser games on the live site need no downloads.</li>
          <li>Official GTA 6 price: Not stated here.</li>
          <li>Official GTA 6 release date: Not stated here.</li>
        </ul>
        <p><a href="gta-6/#facts">View all facts <span aria-hidden="true">&rarr;</span></a></p>
      </section>
      <section class="panel" data-module="latest" aria-labelledby="latest-title">
        <div class="panel-head"><h2 id="latest-title">Latest</h2>
        <a href="news/">View all <span aria-hidden="true">&rarr;</span></a></div>
        <ul class="latest-list">{latest_rows(prefix)}</ul>
      </section>
    </aside>
  </div>

  <div class="row-grid row-three">
    <section class="panel" data-module="top-stories" aria-labelledby="top-title">
      <div class="panel-head"><h2 id="top-title">TOP STORIES</h2>
      <a href="news/">More news <span aria-hidden="true">&rarr;</span></a></div>
      <div class="story-grid">{top_cards}</div>
    </section>
    <section class="panel hub-panel" data-module="gta6-hub" aria-labelledby="hub-title">
      <div class="panel-head"><h2 id="hub-title"><span class="hub-vi" aria-hidden="true">VI</span> GTA 6 HUB</h2>
      <a href="gta-6/">Explore everything <span aria-hidden="true">&rarr;</span></a></div>
      <div class="hub-art">{img_tag(prefix, 'hub', 'hub-art-img', '50% center')}
        <p class="hub-art-caption"><strong>VICE CITY AWAITS</strong>
        <small>Abstract concept art. Not gameplay.</small></p></div>
      <div class="hub-tiles">
        <a href="gta-6/#trailers">Trailers</a><a href="gta-6/#map">Map</a>
        <a href="gta-6/#characters">Characters</a><a href="gta-6/#release">Release</a>
      </div>
      <ul class="status-rows">
        <li><span class="dot dot-lime" aria-hidden="true"></span> Release window <strong>Not stated</strong></li>
        <li><span class="dot dot-cyan" aria-hidden="true"></span> Trailer coverage <strong>Labelled by evidence</strong></li>
        <li><span class="dot dot-magenta" aria-hidden="true"></span> Map leaks <strong>Unconfirmed by default</strong></li>
      </ul>
    </section>
    <section class="panel" data-module="guides-finder" aria-labelledby="guides-title">
      <div class="panel-head"><h2 id="guides-title">GUIDES FINDER</h2>
      <a href="gta-6/#guides" aria-label="Open the guides desk"><span aria-hidden="true">&rarr;</span></a></div>
      <div class="chip-row" role="group" aria-label="Filter guides">{guide_chips}</div>
      <ul class="guide-list">{guides_rows()}</ul>
      <p class="panel-note">Guide desks open only with verified material.
      An empty desk beats an invented guide every time.</p>
    </section>
  </div>

  <div class="row-grid row-three">
    <section class="panel" data-module="updates-desk" aria-labelledby="patch-title">
      <div class="panel-head"><h2 id="patch-title">Updates Desk</h2>
      <a href="news/#updates">See all updates <span aria-hidden="true">&rarr;</span></a></div>
      <div class="table-wrap"><table>
        <thead><tr><th scope="col">Story</th><th scope="col">Label</th>
        <th scope="col">Desk</th><th scope="col">Published</th></tr></thead>
        <tbody>{patch_rows}</tbody>
      </table></div>
      <p class="panel-note">Patch figures appear here only after verified reporting.
      Until then the desk tracks story labels plus dates.</p>
    </section>
    <section class="panel" data-module="label-legend" aria-labelledby="legend-title">
      <h2 id="legend-title">How to Read Our Labels</h2>
      <ul class="legend-list">
        <li>{pill('Confirmed')} <span>Settled by a primary source.</span></li>
        <li>{pill('Reported')} <span>Credible reporting, still attributed.</span></li>
        <li>{pill('Unconfirmed')} <span>Claims awaiting proof. Allegations live here.</span></li>
        <li>{pill('Speculation')} <span>Reasoned guessing, named as guessing.</span></li>
        <li>{pill('Estimate')} <span>Modelled figures, never official totals.</span></li>
      </ul>
      <p><a href="about/">Read the editorial standard <span aria-hidden="true">&rarr;</span></a></p>
    </section>
    {briefing_panel()}
  </div>


  <div class="row-grid row-two">
    <section class="panel rich-copy" data-module="label-guide" aria-labelledby="label-guide-title">
      <h2 id="label-guide-title">Reading a GameVerse Story in Thirty Seconds</h2>
      <p>Start with the label beside the headline. That single word tells you how far the evidence goes before you read a line of the story itself.</p>
      <h3>Confirmed means settled</h3>
      <p>A confirmed claim rests on a primary source. Think of an official statement, a court record, a measured test with the method shown. Nothing weaker earns the word.</p>
      <h3>Reported means attributed</h3>
      <p>A reported claim comes from credible reporting that GameVerse names openly. The Akamai traffic figures carry this label because Akamai published the numbers itself. Attribution stays visible so readers can weigh the source directly.</p>
      <h3>Unconfirmed means awaiting proof</h3>
      <p>Allegations, leaks, screenshots without provenance all sit here. The Boobie Ike likeness claims stay unconfirmed because a filing states claims. A filing never proves them by itself.</p>
      <h3>Speculation plus estimate stay named</h3>
      <p>Reasoned guessing is labelled speculation in plain sight. Modelled sales figures carry the estimate label because no official total backs them. Hope never gets dressed as arithmetic here.</p>
    </section>
    <section class="panel rich-copy" data-module="rumour-explained" aria-labelledby="rumour-explained-title">
      <h2 id="rumour-explained-title">The Rumour Meter, Explained Honestly</h2>
      <p>The meter on this page reads Unverified. That word is deliberate. A percentage would claim a signal count that nobody here has measured.</p>
      <h3>What would move the marker</h3>
      <ul class="fact-list">
        <li>A primary statement from the publisher moves a claim toward confirmed.</li>
        <li>Named reporting from established outlets moves a claim toward reported.</li>
        <li>Anonymous posts, cropped screenshots, recycled leaks move nothing at all.</li>
        <li>Silence from primary sources keeps the marker exactly where it sits.</li>
      </ul>
      <h3>Why no number appears</h3>
      <p>Numbers feel precise even when they are invented. GameVerse would rather show an honest word than a confident figure with nothing underneath it. When verified signals exist, the meter will say so with the evidence attached.</p>
    </section>
  </div>
  <div class="row-grid row-three">
    <section class="panel rich-copy" data-module="coverage-scope" aria-labelledby="coverage-title">
      <h2 id="coverage-title">What GameVerse Covers</h2>
      <ul class="fact-list">
        <li>GTA 6 reporting first, with evidence labels on every claim.</li>
        <li>Gaming industry stories checked against primary records.</li>
        <li>Culture stories where games meet film, music, sport.</li>
        <li>Guides built only from verified material.</li>
        <li>Browser play as a quiet secondary shelf.</li>
      </ul>
    </section>
    <section class="panel rich-copy" data-module="never-covers" aria-labelledby="never-title">
      <h2 id="never-title">What GameVerse Never Covers</h2>
      <ul class="fact-list">
        <li>Free-to-claim game roundups stay off this site entirely.</li>
        <li>Giveaway posts stay off this site entirely.</li>
        <li>Discount roundups stay off this site entirely.</li>
        <li>Leaked images without verified provenance never run here.</li>
        <li>Invented release dates, prices, sales totals never run here.</li>
      </ul>
    </section>
    <section class="panel rich-copy" data-module="daily-rhythm" aria-labelledby="rhythm-title">
      <h2 id="rhythm-title">The Daily Rhythm</h2>
      <p>Reporting comes first each day. Stories are checked, labelled, published on the live publication, then shared with the article link attached.</p>
      <p>A quiet day produces fewer stories. That trade is accepted openly. One verified story beats four padded ones, every single time.</p>
      <p>GTA 6 stays the priority desk while reader interest runs high. Priority never lowers the evidence bar. If anything, the bar rises where hype runs loudest.</p>
    </section>
  </div>
  <section class="panel rich-copy" data-module="priority-explained" aria-labelledby="priority-title">
    <h2 id="priority-title">Why GTA 6 Leads, Why Play Waits</h2>
    <div class="desk-grid">
      <div>
        <h3>GTA 6 priority</h3>
        <p>Reader demand around GTA 6 dwarfs every other desk. Claims multiply faster than evidence, so a careful hub earns its place. Trailers, map claims, character coverage, release talk each keep a labelled home on the hub page.</p>
        <p><a href="gta-6/">Open the GTA 6 Hub <span aria-hidden="true">&rarr;</span></a></p>
      </div>
      <div>
        <h3>Play stays secondary</h3>
        <p>Browser games live near the bottom of the page by design. The arcade is a break between articles, never the headline act. Shelves stay generic until the catalogue is verified title by title.</p>
        <p><a href="play/">Visit the play shelf <span aria-hidden="true">&rarr;</span></a></p>
      </div>
    </div>
  </section>

  {play_strip(prefix)}
  <p class="search-empty" data-search-empty hidden>No story on this page matches that search yet.
  Try the <a href="news/">news index</a> for the full list.</p>
</main>
''' + footer(prefix)


def page_shell(prefix, current, title, desc, route, body, jsonld_type="WebPage"):
    return (head(title, desc, route, prefix, jsonld_type) + header(prefix, current)
            + f'\n<main id="main" class="page-shell">{body}</main>\n' + footer(prefix))


def breadcrumb(prefix, label):
    return (f'<nav class="breadcrumbs" aria-label="Breadcrumb">'
            f'<a href="{prefix if prefix else "./"}">Home</a> '
            f'<span aria-hidden="true">/</span> <span aria-current="page">{esc(label)}</span></nav>')


def news_page():
    prefix = "../"
    cards = "".join(story_card(s, prefix) for s in STORIES)
    body = f'''
{breadcrumb(prefix, 'News')}
<section class="page-hero" data-module="page-hero">
  <p class="hero-eyebrow">NEWSROOM</p>
  <h1>Latest <em class="accent-lime">GameVerse</em> Reporting</h1>
  <p>Every story below carries its evidence label in plain sight.
  Allegations stay allegations. Estimates stay estimates. Unknowns stay Not stated.</p>
</section>
<figure class="page-banner" data-module="news-banner">
  {img_tag(prefix, 'card', 'page-banner-img', '50% center', eager=True)}
  <figcaption>Newsroom card artwork. Illustrative art, never evidence.</figcaption>
</figure>
<section class="panel" id="updates" data-module="news-list" aria-labelledby="news-list-title">
  <div class="panel-head"><h2 id="news-list-title">All Stories</h2>
  <a href="{LIVE}/">Full archive on game-verse.live</a></div>
  <div class="story-grid story-grid-wide">{cards}</div>
  <p class="search-empty" data-search-empty hidden>No story matches that search.
  Clear the search box to see the full list again.</p>
</section>
<section class="panel" id="industry" data-module="industry" aria-labelledby="industry-title">
  <h2 id="industry-title">Industry Desk</h2>
  <p>Industry claims get the same treatment as GTA 6 claims.
  Court filings, company statements plus measured data outrank social posts every time.</p>
  <p>Current industry file: the Boobie Ike likeness lawsuit, labelled Unconfirmed
  because the claims remain allegations.</p>
</section>
<section class="panel" id="reviews" data-module="reviews" aria-labelledby="reviews-title">
  <h2 id="reviews-title">Reviews Desk</h2>
  <p>Review scores appear only after hands-on time with a released game.
  Nothing here is scored from trailers, leaks, rumours.</p>
  <p>Current review list: Not stated. The desk opens with verified play.</p>
</section>

<section class="panel rich-copy" data-module="coverage-desks" aria-labelledby="desks-title">
  <h2 id="desks-title">Coverage Desks, Explained</h2>
  <div class="desk-grid">
    <div><h3>GTA 6 desk</h3><p>The priority desk. Trailer evidence, map claims, character coverage, release talk. Every item keeps its label from first draft to final share.</p></div>
    <div><h3>Industry desk</h3><p>Company statements, court filings, measured data. Social posts start a check here. Social posts never finish one.</p></div>
    <div><h3>Culture desk</h3><p>Games meeting music, film, sport, fashion. The Lucia live-action appearance lives on this desk, with verified appearance separated from fan theory.</p></div>
    <div><h3>Reviews desk</h3><p>Scores wait for hands-on time with released games. Trailers earn breakdowns. Trailers never earn review scores.</p></div>
  </div>
</section>
<div class="row-grid row-two">
  <section class="panel rich-copy" data-module="evidence-workflow" aria-labelledby="workflow-title">
    <h2 id="workflow-title">How a Story Earns Its Label</h2>
    <ol class="steps">
      <li><strong>Find the primary source.</strong> Official statements, filings, direct measurements outrank everything else.</li>
      <li><strong>Check attribution.</strong> Named reporting keeps its name attached. Anonymous claims stay unconfirmed.</li>
      <li><strong>Separate claim from proof.</strong> A lawsuit filing proves a filing happened. The claims inside still need a record.</li>
      <li><strong>Label before writing.</strong> The evidence label is chosen before the headline, never fitted afterwards.</li>
      <li><strong>Publish with unknowns visible.</strong> Missing details read as Not stated in the open.</li>
      <li><strong>Update in public.</strong> Stronger evidence upgrades a label with the change visible to readers.</li>
    </ol>
  </section>
  <section class="panel rich-copy" data-module="corrections-policy" aria-labelledby="news-corrections-title">
    <h2 id="news-corrections-title">Corrections Policy</h2>
    <p>Errors get fixed in the open. A wrong label is corrected where readers saw it, with the stronger source named.</p>
    <p>Allegations that collapse get downgraded visibly. Estimates replaced by official totals get retired visibly. Quiet edits that hide a mistake have no place here.</p>
    <h3>Archive reading guide</h3>
    <p>Older stories keep the label they earned on publication day. Read the date beside each card before quoting a figure. A reported number from December stays a reported number until a primary source settles it.</p>
    <h3>Topic guide</h3>
    <p>GTA 6 stories gather on the hub. Industry plus culture stories gather here. Guides gather on the guides desk once verified material opens each one.</p>
  </section>
</div>

{briefing_panel()}
{play_strip(prefix)}'''
    return page_shell(prefix, "News",
                      "GameVerse News. Labelled GTA 6 plus industry reporting",
                      "The GameVerse news index with evidence labels on every story. "
                      "Allegations, estimates plus confirmed facts stay clearly separate.",
                      "news/", body)


def gta6_page():
    prefix = "../"
    cards = "".join(story_card(s, prefix) for s in STORIES if s["cat"] == "GTA 6")
    body = f'''
{breadcrumb(prefix, 'GTA 6')}
<section class="page-hero hero-panel page-hero-art" data-module="page-hero">
  {img_tag(prefix, 'hub', 'hero-art', '50% center', eager=True)}
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-copy">
    <p class="hero-pills">{pill('Reported')} <span class="pill pill-outline">Hub</span></p>
    <p class="hero-eyebrow">VI <span aria-hidden="true">&mdash;</span> GTA 6 HUB</p>
    <h1>Everything Verified About <em class="accent-magenta">GTA 6</em>, Nothing Dressed Up</h1>
    <p class="hero-standfirst">One hub for trailers, map claims, characters plus release talk.
    Each claim keeps its evidence label, so hope never reads as fact.</p>
    <p class="art-note">Vice City style abstract concept art. Not gameplay.</p>
  </div>
</section>
<div class="row-grid row-two">
  <section class="panel" id="facts" data-module="verified-facts" aria-labelledby="gta6-facts-title">
    <h2 id="gta6-facts-title">Verified Facts</h2>
    <ul class="fact-list">
      <li>Akamai reported nearly 2 exabytes of GTA 6 delivery traffic.</li>
      <li>Akamai reported blocking a 471 Gbps attack.</li>
      <li>Official price: Not stated here.</li>
      <li>Official release date: Not stated here.</li>
    </ul>
  </section>
  <section class="panel" data-module="rumour-meter" aria-labelledby="gta6-rumour-title">
    <h2 id="gta6-rumour-title">Rumour Meter</h2>
    <p class="panel-sub">Release timing claims</p>
    <p class="meter-state">Unverified</p>
    <div class="meter" role="img" aria-label="Meter marker sits at unverified, between unlikely and very likely">
      <span class="meter-marker"></span></div>
    <p class="meter-scale"><span>Unlikely</span><span>Very likely</span></p>
    <p class="panel-note">Qualitative only. A percentage would invent precision.</p>
  </section>
</div>
<section class="panel" data-module="gta6-stories" aria-labelledby="gta6-stories-title">
  <div class="panel-head"><h2 id="gta6-stories-title">GTA 6 Stories</h2>
  <a href="{prefix}news/">All news <span aria-hidden="true">&rarr;</span></a></div>
  <div class="story-grid story-grid-wide">{cards}</div>
  <p class="search-empty" data-search-empty hidden>No GTA 6 story matches that search.</p>
</section>
<div class="row-grid row-two">
  <section class="panel" id="trailers" data-module="trailers" aria-labelledby="trailers-title">
    <h2 id="trailers-title">Trailers</h2>
    <p>Trailer breakdowns separate frame evidence from fan theory.
    Anything outside the footage is labelled speculation.</p>
  </section>
  <section class="panel" id="map" data-module="map" aria-labelledby="map-title">
    <h2 id="map-title">Map</h2>
    <p>Map leaks stay Unconfirmed until primary evidence lands.
    Fan maps are labelled as fan work, never as official geography.</p>
  </section>
  <section class="panel" id="characters" data-module="characters" aria-labelledby="characters-title">
    <h2 id="characters-title">Characters</h2>
    <p>Lucia coverage tracks verified appearances, including the live-action music video report.
    Likeness claims around other figures stay allegations until proven.</p>
  </section>
  <section class="panel" id="release" data-module="release" aria-labelledby="release-title">
    <h2 id="release-title">Release</h2>
    <p>Release window: Not stated here. Sales figures: Estimate label only.
    Price: Not stated here. The hub updates when primary sources speak.</p>
  </section>
</div>
<section class="panel" id="guides" data-module="guides-finder" aria-labelledby="gta6-guides-title">
  <h2 id="gta6-guides-title">Guides Finder</h2>
  <ul class="guide-list">{guides_rows()}</ul>
</section>
<div class="row-grid row-two">
  <section class="panel rich-copy" data-module="label-examples" aria-labelledby="examples-title">
    <h2 id="examples-title">Labels With Real Examples</h2>
    <h3>Reported: the Akamai figures</h3>
    <p>Akamai reported nearly 2 exabytes of GTA 6 delivery traffic plus a blocked 471 Gbps attack. Named source, published figures, clear attribution. That combination earns Reported.</p>
    <h3>Reported: Lucia in live action</h3>
    <p>The live-action music video appearance is reported coverage. Fan theories built on top of the appearance stay speculation, labelled separately.</p>
    <h3>Unconfirmed: likeness lawsuit claims</h3>
    <p>Court claims state allegations. Until a record settles them, every claim in that file stays unconfirmed, however often it gets repeated elsewhere.</p>
    <h3>Estimate: sales figures</h3>
    <p>Circulating sales numbers come from models. No official total is stated here, so the estimate label rides on every figure.</p>
  </section>
  <section class="panel rich-copy" data-module="watch-next" aria-labelledby="watch-title">
    <h2 id="watch-title">What to Watch Next</h2>
    <p>No dates are promised here. Watch for signal types instead of calendar guesses.</p>
    <ul class="fact-list">
      <li>Publisher statements settle release plus price questions.</li>
      <li>Official trailer releases settle footage questions frame by frame.</li>
      <li>Court records settle likeness claims one way or the other.</li>
      <li>Official sales reporting retires every estimate in circulation.</li>
      <li>Named network reporting updates the traffic picture with attribution.</li>
    </ul>
    <h3>Leak handling policy</h3>
    <p>Leaked material needs verified provenance plus rights checks before any use. Unverified leaks are never presented as official, confirmed, a screenshot. Fan work is labelled fan work, proudly and plainly.</p>
    <h3>Trailer plus map claim handling</h3>
    <p>Trailer breakdowns separate frame evidence from theory. Map claims stay unconfirmed until primary evidence lands. A convincing fan map remains a fan map.</p>
  </section>
</div>

{briefing_panel()}
{play_strip(prefix)}'''
    return page_shell(prefix, "GTA 6",
                      "GTA 6 Hub. Verified facts, labelled rumours, no invented details",
                      "The GameVerse GTA 6 hub with verified facts, a qualitative rumour meter "
                      "plus clearly labelled stories. Unknown details read as Not stated.",
                      "gta-6/", body)


def play_page():
    prefix = "../"
    tiles = ""
    for cat, title, note in PLAY_TILES:
        tiles += f'''<a class="play-tile play-tile-large" data-play-item data-cat="{cat.lower()}" href="{LIVE}/">
        {art_img(prefix, cat.lower(), 'thumb-art')}
        <span><strong>{esc(title)}</strong><small>{esc(note)}</small>
        <span class="play-now">Play on game-verse.live</span></span></a>'''
    chips = "".join(
        f'<button type="button" class="chip{" chip-active" if c == "All" else ""}" data-play-chip="{c.lower()}">{c}</button>'
        for c in ["All", "Arcade", "Racing", "Sports", "Puzzle"])
    body = f'''
{breadcrumb(prefix, 'Play')}
<section class="page-hero" data-module="page-hero">
  <p class="hero-eyebrow">SECONDARY SHELF</p>
  <h1>Play <em class="accent-lime">While You Read</em></h1>
  <p>Games sit below the newsroom here, exactly where they belong.
  Start with the reporting, then take a short break in the browser.</p>
  <p><a class="read-link" href="{prefix}news/">Read the latest news first <span aria-hidden="true">&rarr;</span></a></p>
</section>
<figure class="page-banner" data-module="play-banner">
  {img_tag(prefix, 'play', 'page-banner-img', '50% center', eager=True)}
  <figcaption>Arcade shelf artwork. Illustrative art, never a screenshot.</figcaption>
</figure>
<section class="play-strip" data-module="play-strip" aria-labelledby="play-page-title">
  <div class="play-strip-head">
    <h2 id="play-page-title">Game Shelves</h2>
    <p>Free browser games. No downloads. No sign-ups.</p>
    <div class="chip-row" role="group" aria-label="Filter game shelves">{chips}</div>
  </div>
  <div class="play-tiles play-tiles-large">{tiles}</div>
  <p class="play-note">The full catalogue lives on <a href="{LIVE}/">game-verse.live</a>.
  Shelf names here stay generic until the catalogue is verified title by title.</p>
</section>
<section class="panel" data-module="latest" aria-labelledby="play-latest-title">
  <div class="panel-head"><h2 id="play-latest-title">Back to the News</h2>
  <a href="{prefix}news/">View all <span aria-hidden="true">&rarr;</span></a></div>
  <ul class="latest-list">{latest_rows(prefix)}</ul>
  <p class="search-empty" data-search-empty hidden>No story matches that search.</p>
</section>

<div class="row-grid row-two">
  <section class="panel rich-copy" data-module="shelf-guides" aria-labelledby="shelf-title">
    <h2 id="shelf-title">Shelf Guides</h2>
    <h3>Arcade shelf</h3><p>Quick sessions built for the browser. Short rounds suit a break between articles.</p>
    <h3>Racing shelf</h3><p>Short races with no download step. Keyboard control keeps setup near zero.</p>
    <h3>Sports shelf</h3><p>Fast matches between articles. Pick a shelf, play a round, return to the reporting.</p>
    <h3>Puzzle shelf</h3><p>Calm challenges for a quiet minute. Slower pace, same zero-download rule.</p>
  </section>
  <section class="panel rich-copy" data-module="play-honesty" aria-labelledby="play-honesty-title">
    <h2 id="play-honesty-title">Honest Play Notes</h2>
    <h3>Why play stays secondary</h3>
    <p>GameVerse is a newsroom with an arcade attached. The shelf order on every page says so without a speech. News leads, play follows.</p>
    <h3>Session tips</h3>
    <ul class="fact-list">
      <li>Short sessions suit browser play best.</li>
      <li>A wired connection keeps timing steadier than weak Wi-Fi.</li>
      <li>Closing heavy tabs frees memory for smoother rounds.</li>
      <li>Breaks protect eyes plus wrists during longer sessions.</li>
    </ul>
    <h3>Accessibility notes</h3>
    <p>Shelf names stay plain. Tiles carry large tap targets. Colour never carries meaning alone on this page. Game-level accessibility details stay Not stated until verified title by title.</p>
  </section>
</div>
{briefing_panel()}'''
    return page_shell(prefix, "Play",
                      "Play on GameVerse. Free browser games, news first",
                      "Free browser game shelves on GameVerse, kept secondary to the newsroom. "
                      "Arcade, racing, sports plus puzzle categories with no downloads.",
                      "play/", body)


def about_page():
    prefix = "../"
    body = f'''
{breadcrumb(prefix, 'About')}
<section class="page-hero" data-module="page-hero">
  <p class="hero-eyebrow">ABOUT GAMEVERSE</p>
  <h1>Articles First. <em class="accent-magenta">Games Second.</em></h1>
  <p>GameVerse is a gaming newsroom with a browser arcade attached, never the reverse.
  GTA 6 coverage leads, evidence labels guard every claim, browser play waits its turn.</p>
</section>
<figure class="page-banner" data-module="about-banner">
  {img_tag(prefix, 'hero', 'page-banner-img', '72% center', eager=True)}
  <figcaption>Vice City style abstract concept art. Not gameplay.</figcaption>
</figure>
<div class="row-grid row-two">
  <section class="panel" data-module="standard" aria-labelledby="standard-title">
    <h2 id="standard-title">Editorial Standard</h2>
    <ul class="fact-list">
      <li>Primary sources outrank social posts.</li>
      <li>Confirmed, reported, unconfirmed, speculation plus estimate stay separate.</li>
      <li>GTA 6 details are never invented to fill a quiet week.</li>
      <li>Unknown details read as Not stated.</li>
      <li>Allegations stay allegations until a record settles them.</li>
    </ul>
  </section>
  <section class="panel" data-module="label-legend" aria-labelledby="about-legend-title">
    <h2 id="about-legend-title">Evidence Labels</h2>
    <ul class="legend-list">
      <li>{pill('Confirmed')} <span>Settled by a primary source.</span></li>
      <li>{pill('Reported')} <span>Credible reporting, still attributed.</span></li>
      <li>{pill('Unconfirmed')} <span>Claims awaiting proof.</span></li>
      <li>{pill('Speculation')} <span>Reasoned guessing, named as guessing.</span></li>
      <li>{pill('Estimate')} <span>Modelled figures, never official totals.</span></li>
    </ul>
  </section>
</div>
<section class="panel" data-module="network" aria-labelledby="network-title">
  <h2 id="network-title">The Wider Network</h2>
  <p><a href="https://hriduan-workspace.github.io/omor-consortium/">Omor Consortium</a> is the hub for the wider planned group. Every interconnected website can be reached from that hub.</p>
  <p><a href="https://technogalaxy.tech/">TechnoGalaxy</a> covers technology with the same evidence habit. It is the interconnected sister publication.</p>
  <p>GameVerse links only to interconnected destinations plus the Omor Consortium hub. Nothing else is linked from here.</p>
  <p>Farzana Foundation sits in the wider planned group. Readers reach it through the Omor Consortium hub, keeping this page inside the interconnected circle.</p>
  <p>The live GameVerse publication sits at <a href="{LIVE}/">game-verse.live</a>.
  This rebuild preview carries no custom domain yet, by design.</p>
</section>
<div class="row-grid row-two">
  <section class="panel rich-copy" data-module="mission" aria-labelledby="mission-title">
    <h2 id="mission-title">Mission</h2>
    <p>GameVerse exists to make gaming claims readable at a glance. A reader should know within seconds whether a story rests on proof, reporting, allegations, guessing, modelling.</p>
    <p>GTA 6 leads coverage because demand plus noise both run highest there. The same standard guards every desk, from industry filings to culture crossovers.</p>
    <h3>Ownership, stated honestly</h3>
    <p>GameVerse sits inside the planned Omor Consortium group. Planned is the honest word. The group design exists, incorporation plus capital claims stay unstated here until they are real.</p>
  </section>
  <section class="panel rich-copy" data-module="standards-deep" aria-labelledby="standards-deep-title">
    <h2 id="standards-deep-title">Standards in Practice</h2>
    <ul class="fact-list">
      <li>Primary sources outrank social posts, always.</li>
      <li>Allegations stay allegations until a record settles them.</li>
      <li>Estimates never wear the clothes of official totals.</li>
      <li>Unknown details read as Not stated in the open.</li>
      <li>Artwork is labelled artwork, never evidence.</li>
      <li>Corrections happen in public with sources named.</li>
    </ul>
    <h3>Contact routes</h3>
    <p>Tips plus corrections travel through the <a href="{prefix}contact/">contact page</a>. The live publication sits at <a href="{LIVE}/">game-verse.live</a>.</p>
  </section>
</div>

{briefing_panel()}
{play_strip(prefix)}'''
    return page_shell(prefix, "About",
                      "About GameVerse. Newsroom standard plus evidence labels",
                      "How GameVerse works: articles first, games second, evidence labels on every claim "
                      "plus Not stated wherever a detail stays unknown.",
                      "about/", body)


def contact_page():
    prefix = "../"
    body = f'''
{breadcrumb(prefix, 'Contact')}
<section class="page-hero" data-module="page-hero">
  <p class="hero-eyebrow">CONTACT</p>
  <h1>Reach the <em class="accent-lime">Newsroom</em></h1>
  <p>Tips, corrections plus evidence links are welcome.
  A correction with a primary source jumps the queue every time.</p>
</section>
<figure class="page-banner" data-module="contact-banner">
  {img_tag(prefix, 'card', 'page-banner-img', '58% center', eager=True)}
  <figcaption>Newsroom card artwork. Illustrative art, never evidence.</figcaption>
</figure>
<div class="row-grid row-two">
  <section class="panel" data-module="contact-channels" aria-labelledby="channels-title">
    <h2 id="channels-title">Channels</h2>
    <ul class="fact-list">
      <li>Facebook: <a href="https://www.facebook.com/profile.php?id=61595439840188">GameVerse Page</a></li>
      <li>Instagram: <a href="https://www.instagram.com/gameversearcade/">@gameversearcade</a></li>
      <li>Live publication: <a href="{LIVE}/">game-verse.live</a></li>
      <li>Newsroom email: Not stated.</li>
    </ul>
  </section>
  <section class="panel" data-module="corrections" aria-labelledby="corrections-title">
    <h2 id="corrections-title">Corrections</h2>
    <p>Spot a wrong label or a stale claim? Send the story link plus the strongest source you have.
    Verified corrections update the label in public, with the change visible.</p>
    <p>Leaked material needs provenance plus rights checks before any use.
    Unverified leaks are never presented as official.</p>
  </section>
</div>
<div class="row-grid row-two">
  <section class="panel rich-copy" data-module="what-to-send" aria-labelledby="send-title">
    <h2 id="send-title">What to Send</h2>
    <h3>Tips</h3>
    <p>Send the claim plus the strongest source behind it. A primary document beats a screenshot of a post about a document.</p>
    <h3>Corrections</h3>
    <p>Send the story link, the line in question, the source that settles it. Verified corrections update labels in public.</p>
    <h3>Press</h3>
    <p>Press notes travel through the same channels. Response timing stays Not stated rather than promised loosely.</p>
    <h3>Response honesty</h3>
    <p>Every message cannot receive a personal reply. Silence never means agreement. Silence means the queue won that day.</p>
  </section>
  <section class="panel rich-copy" data-module="contact-faq" aria-labelledby="faq-title">
    <h2 id="faq-title">Questions, Answered Plainly</h2>
    <div class="faq">
      <details><summary>Why is there no newsroom email here?</summary>
      <p>Newsroom email stays Not stated until one is published properly. Facebook plus Instagram channels above are live today.</p></details>
      <details><summary>Can leaked material be sent in?</summary>
      <p>Provenance plus rights checks come before any use. Unverified leaks are never presented as official.</p></details>
      <details><summary>How fast do corrections land?</summary>
      <p>Timing stays Not stated. Verified corrections jump the queue, with the change visible where readers saw the error.</p></details>
      <details><summary>Where do full articles live?</summary>
      <p>Full articles live on the live publication. This preview links there for every story card.</p></details>
    </div>
  </section>
</div>
{briefing_panel()}
{play_strip(prefix)}'''
    return page_shell(prefix, "Contact",
                      "Contact GameVerse. Tips, corrections plus channels",
                      "Contact channels for the GameVerse newsroom, including Facebook plus Instagram. "
                      "Newsroom email stays Not stated until published.",
                      "contact/", body)


def not_found_page():
    return '''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found. GameVerse Arcade Press</title>
<meta name="description" content="That GameVerse page does not exist. Head back to the newsroom.">
<meta name="robots" content="noindex">
<style>
body{margin:0;font-family:Verdana,Geneva,sans-serif;background:#050b18;color:#f4f7ef;
display:grid;place-items:center;min-height:100vh;padding:24px;box-sizing:border-box}
.card{max-width:560px;border:1px solid #1d2f4d;border-radius:18px;padding:36px;background:#0a1528}
h1{font-family:Georgia,serif;font-size:2.6rem;margin:.2em 0}
em{color:#ff7ab8}.lime{color:#b8f135}
a{color:#b8f135} .btn{display:inline-block;background:#aef20a;color:#101a05;font-weight:700;
padding:14px 22px;border-radius:999px;text-decoration:none;margin-top:14px;min-height:44px}
</style>
</head>
<body>
<main class="card">
<p><strong>GAME<span class="lime">VERSE</span></strong> ARCADE PRESS</p>
<h1>Off the <em>map</em>, player.</h1>
<p>That page does not exist. The label for this one is simple: Not stated, because nothing lives here.</p>
<p><a class="btn" href="./">Back to the newsroom</a></p>
<p>Or read the live publication at <a href="https://game-verse.live/">game-verse.live</a>.</p>
</main>
</body>
</html>
'''



TOKENS_CSS = """/* GameVerse design tokens. Vice Editorial plus Arcade Press.
   Dark: deep navy, lime, magenta. Light: warm ivory, identical modules. */
:root{
  --accent:#aef20a; --accent-ink:#101a05; --magenta-solid:#ff2e93;
  --cyan:#39d5e8; --gold:#ffd319;
  --space-1:.5rem; --space-2:.85rem; --space-3:1.25rem; --space-4:2rem;
  --radius:18px; --radius-sm:12px; --tap:44px;
  --font-display:Georgia,'Iowan Old Style','Times New Roman',serif;
  --font-body:Verdana,Geneva,'Segoe UI',sans-serif;
  --shell:min(1600px,100% - 2rem);
}
:root[data-theme="dark"]{
  --bg:#050b18; --bg-soft:#081226; --surface:#0a1528; --surface-2:#0d1b33;
  --text:#f4f7ef; --muted:#b3c0d4; --border:#21365a;
  --accent-text:#b8f135; --magenta-text:#ff8fbe; --cyan-text:#6fe3f2;
  --focus:#ffd319; --header-bg:rgba(5,11,24,.94); --chip-bg:#0d1b33;
}
:root[data-theme="light"]{
  --bg:#f6f1e7; --bg-soft:#efe7d7; --surface:#fffdf7; --surface-2:#fbf6ea;
  --text:#131a24; --muted:#44536a; --border:#ddd2bd;
  --accent-text:#476b00; --magenta-text:#a8005c; --cyan-text:#006b7a;
  --focus:#8a5a00; --header-bg:rgba(246,241,231,.95); --chip-bg:#fbf6ea;
}
"""

SITE_CSS = """*{box-sizing:border-box}
html{scroll-behavior:smooth}
html,body{overflow-x:clip;max-width:100%}
img,svg,video{max-width:100%}
.hero-grid>*,.row-grid>*,.rail>*,.story-grid>*,.play-tiles>*,.footer-grid>*{min-width:0}
.panel,.story-card,.play-tile,.guide-text,.latest-list span{min-width:0}
h1,h2,h3,p,li,td,th,a,span,strong,small,figcaption{overflow-wrap:break-word}
.footer-grid p,.footer-legal{overflow-wrap:anywhere}
body{margin:0;background:var(--bg);color:var(--text);font-family:var(--font-body);
  font-size:16px;line-height:1.55}
a{color:var(--accent-text)}
a:hover{text-decoration-thickness:2px}
:focus-visible{outline:3px solid var(--focus);outline-offset:2px;border-radius:4px}
.visually-hidden{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.skip-link{position:absolute;left:1rem;top:-4rem;z-index:60;background:var(--accent);
  color:var(--accent-ink);font-weight:700;padding:.8rem 1.2rem;border-radius:0 0 12px 12px}
.skip-link:focus{top:0}
.utility-bar{display:flex;flex-wrap:wrap;gap:.4rem 2rem;justify-content:space-between;
  width:var(--shell);margin:0 auto;padding:.55rem .2rem;font-size:.82rem;color:var(--muted);
  border-bottom:1px solid var(--border)}
.utility-bar p{margin:0;display:flex;flex-wrap:wrap;gap:.5rem;align-items:center}
.live-dot{width:9px;height:9px;border-radius:50%;background:var(--accent);display:inline-block}
.utility-sep{opacity:.6}
.site-header{position:sticky;top:0;z-index:50;display:flex;flex-wrap:wrap;align-items:center;
  gap:.7rem 1.4rem;width:var(--shell);margin:0 auto;padding:.7rem .2rem;
  background:var(--header-bg);backdrop-filter:blur(10px);border-bottom:1px solid var(--border)}
.brand{display:flex;align-items:center;gap:.6rem;text-decoration:none;color:var(--text);min-height:var(--tap)}
.logo-mark{width:44px;height:44px;flex:none}
.brand-text{display:flex;flex-direction:column;line-height:1.05}
.brand-name{font-family:var(--font-display);font-weight:700;font-size:1.45rem;letter-spacing:.02em}
.brand-accent{color:var(--accent-text)}
.brand-sub{font-size:.62rem;letter-spacing:.42em;color:var(--muted)}
.main-nav{display:flex;flex-wrap:wrap;gap:.2rem .4rem;margin-inline:auto}
.main-nav a{color:var(--text);text-decoration:none;font-weight:700;font-size:.95rem;
  padding:.65rem .7rem;min-height:var(--tap);display:inline-flex;align-items:center;border-radius:10px}
.main-nav a:hover,.main-nav a[aria-current="page"]{color:var(--accent-text);
  box-shadow:inset 0 -3px 0 var(--accent)}
.search-pill{display:flex;align-items:center;border:1px solid var(--border);border-radius:999px;
  background:var(--surface);overflow:hidden}
.search-pill input{border:0;background:transparent;color:var(--text);padding:.7rem .4rem .7rem 1rem;
  font:inherit;font-size:.9rem;width:190px;min-width:0;min-height:var(--tap)}
.search-pill button{border:0;background:var(--surface-2);color:var(--accent-text);font-weight:700;
  padding:.7rem 1rem;min-height:var(--tap);cursor:pointer;font:inherit}
.subscribe-btn{background:var(--accent);color:var(--accent-ink);font-weight:700;text-decoration:none;
  padding:.75rem 1.3rem;border-radius:999px;min-height:var(--tap);display:inline-flex;align-items:center;gap:.4rem}
.theme-toggle{background:var(--surface);color:var(--text);border:1px solid var(--border);
  border-radius:999px;padding:.7rem 1.1rem;min-height:var(--tap);cursor:pointer;font:inherit;font-weight:700}
.tagline{width:var(--shell);margin:.5rem auto 0;font-size:.85rem;color:var(--muted);font-style:italic}
.page-shell{width:var(--shell);margin:0 auto;padding:1rem 0 2.5rem;display:grid;gap:1.1rem}
.breadcrumbs{font-size:.9rem;color:var(--muted)}
.breadcrumbs a{min-height:var(--tap);display:inline-flex;align-items:center}
.hero-grid{display:grid;grid-template-columns:minmax(0,1fr) 350px;gap:1.1rem;align-items:stretch}
.hero-panel{position:relative;border:1px solid var(--border);border-radius:var(--radius);
  overflow:hidden;background:#0a1030;color:#f4f7ef;min-height:560px;display:flex}
.hero-art{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero-shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(5,8,26,.55),rgba(5,8,26,.05) 65%)}
.page-banner{margin:0;border:1px solid var(--border);border-radius:var(--radius);overflow:hidden;background:var(--surface)}
.page-banner-img{width:100%;height:clamp(180px,32vw,340px);object-fit:cover;display:block}
.page-banner figcaption{padding:.65rem 1rem;font-size:.8rem;color:var(--muted);
  letter-spacing:.06em;text-transform:uppercase}
.thumb-art{object-fit:cover}
.hero-copy{position:relative;z-index:1;padding:clamp(1.2rem,3vw,2.6rem);max-width:720px;
  display:flex;flex-direction:column;gap:.9rem;justify-content:center;
  background:linear-gradient(90deg,rgba(5,8,26,.88) 0%,rgba(5,8,26,.72) 55%,rgba(5,8,26,.12) 100%)}
.hero-copy h1{font-family:var(--font-display);font-size:clamp(2.3rem,4.6vw,4.3rem);
  line-height:1.04;margin:0;font-weight:700}
.hero-copy h1 em{font-style:italic}
.accent-magenta{color:#ff6fae}.accent-lime{color:#b8f135}
.page-hero h1 .accent-magenta{color:var(--magenta-text)}
.page-hero h1 .accent-lime{color:var(--accent-text)}
.hero-pills{display:flex;gap:.5rem;flex-wrap:wrap;margin:0}
.pill{display:inline-flex;align-items:center;padding:.28rem .7rem;border-radius:999px;
  font-size:.72rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;
  background:var(--accent);color:var(--accent-ink)}
.pill-reported{background:var(--accent);color:var(--accent-ink)}
.pill-confirmed{background:var(--accent);color:var(--accent-ink)}
.pill-unconfirmed{background:#ff2e93;color:#fff}
.pill-speculation{background:#7c3aed;color:#fff}
.pill-estimate{background:#ffd319;color:#241a00}
.pill-guide{background:#39d5e8;color:#04222a}
.pill-outline{background:transparent;color:#f4f7ef;border:1px solid #8fa3c4}
.hero-eyebrow{margin:0;font-size:.8rem;font-weight:700;letter-spacing:.18em;color:#b8f135}
.page-hero .hero-eyebrow{color:var(--accent-text)}
.hero-standfirst{margin:0;font-size:1.05rem;max-width:34rem}
.byline{display:flex;align-items:center;gap:.8rem;flex-wrap:wrap;margin:0}
.byline-mark{background:var(--accent);color:var(--accent-ink);font-weight:700;border-radius:8px;
  width:40px;height:40px;display:grid;place-items:center;font-family:var(--font-display)}
.byline span{display:flex;flex-direction:column}
.byline small{color:#c4d2e8}
.read-link{margin-inline-start:auto;color:#b8f135;font-weight:700;min-height:var(--tap);
  display:inline-flex;align-items:center}
.page-hero .read-link{color:var(--accent-text);margin-inline-start:0}
.takeaways{border:1px solid rgba(143,163,196,.55);border-radius:var(--radius-sm);
  padding:1rem 1.2rem;background:rgba(6,10,28,.72);max-width:36rem}
.takeaways h2{font-size:.78rem;letter-spacing:.2em;margin:0 0 .6rem}
.takeaways ul{margin:0;padding:0;list-style:none;display:grid;gap:.45rem}
.takeaways li{padding-inline-start:1.6rem;position:relative}
.takeaways li::before{content:"\\2713";position:absolute;left:0;color:#b8f135;font-weight:700}
.source-chips{display:flex;flex-wrap:wrap;gap:.5rem;margin:0}
.source-chips span,.source-chips a{border:1px solid rgba(143,163,196,.6);border-radius:999px;
  padding:.55rem .9rem;font-size:.82rem;color:#e8eefb;text-decoration:none;min-height:var(--tap);
  display:inline-flex;align-items:center}
.art-note{margin:0;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:#c4d2e8}
.rail{display:grid;gap:1.1rem;align-content:start}
.panel{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius);
  padding:1.25rem 1.35rem}
.panel h2{font-family:var(--font-display);font-size:1.35rem;margin:0 0 .7rem}
.panel-head{display:flex;justify-content:space-between;align-items:baseline;gap:1rem;flex-wrap:wrap}
.panel-head a{font-weight:700;font-size:.9rem;min-height:var(--tap);display:inline-flex;align-items:center}
.panel-sub{margin:0;color:var(--muted);font-size:.9rem}
.panel-note{color:var(--muted);font-size:.9rem}
.meter-state{font-family:var(--font-display);font-size:2.2rem;font-weight:700;margin:.3rem 0;
  color:var(--accent-text)}
.meter{height:12px;border-radius:999px;position:relative;
  background:linear-gradient(90deg,#aef20a,#ffd319,#ff4fa3,#7c3aed)}
.meter-marker{position:absolute;left:38%;top:50%;width:22px;height:22px;border-radius:50%;
  background:var(--surface);border:4px solid var(--text);transform:translate(-50%,-50%)}
.meter-scale{display:flex;justify-content:space-between;font-size:.8rem;color:var(--muted);margin:.45rem 0}
.fact-list{list-style:none;margin:0;padding:0;display:grid;gap:.6rem}
.fact-list li{padding-inline-start:1.7rem;position:relative}
.fact-list li::before{content:"\\2713";position:absolute;left:0;color:var(--accent-text);font-weight:700}
.latest-list{list-style:none;margin:0;padding:0;display:grid;gap:.9rem}
.latest-list a{display:grid;grid-template-columns:84px minmax(0,1fr);gap:.8rem;text-decoration:none;color:var(--text);
  min-height:var(--tap);align-items:center}
.latest-list .thumb-art{width:84px;height:56px;border-radius:10px;display:block}
.latest-list strong{font-size:.92rem;line-height:1.35;display:block}
.latest-list small{color:var(--muted);display:flex;gap:.45rem;align-items:center;flex-wrap:wrap;margin-top:.3rem}
.row-grid{display:grid;gap:1.1rem}
.row-three{grid-template-columns:minmax(0,1.45fr) minmax(0,1fr) minmax(0,1fr)}
.row-two{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.story-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:1rem}
.story-grid-wide{grid-template-columns:repeat(2,minmax(0,1fr))}
.story-card{display:grid;gap:.45rem;align-content:start}
.story-art{display:block;border-radius:var(--radius-sm);overflow:hidden;border:1px solid var(--border)}
.story-art .thumb-art{width:100%;height:130px;display:block}
.card-meta{margin:0;display:flex;gap:.5rem;align-items:center}
.card-cat{font-size:.75rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.story-card h3{font-family:var(--font-display);font-size:1.12rem;line-height:1.3;margin:0}
.story-card h3 a{color:var(--text);text-decoration:none}
.story-card h3 a:hover{color:var(--accent-text)}
.story-card p{margin:0;font-size:.92rem}
.card-date{color:var(--muted);font-size:.82rem}
.hub-vi{color:var(--magenta-text)}
.hub-art{position:relative;border-radius:var(--radius-sm);overflow:hidden;border:1px solid var(--border)}
.hub-art-img{width:100%;height:210px;display:block;object-fit:cover}
.hub-art-caption{position:absolute;left:1rem;bottom:.7rem;margin:0;color:#f4f7ef;
  display:flex;flex-direction:column;text-shadow:0 2px 10px #000}
.hub-art-caption small{color:#b8f135}
.hub-tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.6rem;margin-top:.9rem}
.hub-tiles a{border:1px solid var(--border);border-radius:var(--radius-sm);padding:.8rem .4rem;
  text-align:center;text-decoration:none;color:var(--text);font-weight:700;font-size:.88rem;
  min-height:var(--tap);display:grid;place-items:center;background:var(--surface-2)}
.hub-tiles a:hover{border-color:var(--accent);color:var(--accent-text)}
.status-rows{list-style:none;margin:1rem 0 0;padding:0;display:grid;gap:.55rem;font-size:.92rem}
.status-rows li{display:flex;align-items:baseline;gap:.5rem}
.status-rows strong{margin-inline-start:auto;text-align:right}
.dot{width:10px;height:10px;border-radius:50%;display:inline-block;margin-inline-end:.5rem}
.dot-lime{background:#aef20a}.dot-cyan{background:#39d5e8}.dot-magenta{background:#ff2e93}
.chip-row{display:flex;flex-wrap:wrap;gap:.5rem;margin-bottom:1rem}
.chip{border:1px solid var(--border);background:var(--chip-bg);color:var(--text);
  border-radius:999px;padding:.6rem 1rem;min-height:var(--tap);cursor:pointer;font:inherit;
  font-weight:700;font-size:.88rem}
.chip-active{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.guide-list{list-style:none;margin:0;padding:0;display:grid}
.guide-list li{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:.8rem;align-items:center;
  padding:.85rem 0;border-top:1px solid var(--border);min-height:var(--tap)}
.guide-icon{color:var(--accent-text);font-weight:700}
.guide-text{display:flex;flex-direction:column}
.guide-text small{color:var(--muted)}
.guide-status{font-size:.78rem;font-weight:700;color:var(--magenta-text);text-align:right}
.table-wrap{overflow-x:auto;max-width:100%;-webkit-overflow-scrolling:touch}
table{width:100%;min-width:540px;border-collapse:collapse;font-size:.92rem}
th{text-align:left;font-size:.75rem;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);
  padding:.6rem .5rem;border-bottom:1px solid var(--border)}
td{padding:.8rem .5rem;border-bottom:1px solid var(--border);vertical-align:top}
td a{color:var(--text);text-decoration:none;font-weight:700}
td a:hover{color:var(--accent-text)}
.legend-list{list-style:none;margin:0;padding:0;display:grid;gap:.8rem}
.legend-list li{display:flex;gap:.8rem;align-items:center}
.briefing-panel{background:var(--accent);color:var(--accent-ink);border-radius:var(--radius);
  padding:1.6rem;position:relative;overflow:hidden;border:1px solid var(--accent)}
.briefing-panel::after{content:"";position:absolute;right:-30px;top:0;width:170px;height:100%;
  background:repeating-linear-gradient(90deg,transparent 0 14px,rgba(16,26,5,.55) 14px 17px),
             repeating-linear-gradient(0deg,transparent 0 22px,rgba(16,26,5,.35) 22px 25px);
  opacity:.5;pointer-events:none}
.briefing-eyebrow{font-size:.75rem;font-weight:700;letter-spacing:.22em;margin:0;position:relative;z-index:1}
.briefing-panel h2{font-family:var(--font-display);font-size:clamp(1.9rem,4vw,2.3rem);line-height:1.1;margin:.6rem 0;position:relative;z-index:1}
.briefing-panel p{max-width:24rem;position:relative;z-index:1}
.briefing-form{display:flex;gap:.6rem;flex-wrap:wrap;position:relative;z-index:1;margin-top:1rem}
.briefing-form input{flex:1 1 200px;min-width:0;border:2px solid var(--accent-ink);border-radius:999px;
  padding:.8rem 1.1rem;font:inherit;min-height:var(--tap);background:#fff;color:#131a24}
.briefing-form button{background:#101a05;color:#b8f135;border:0;border-radius:999px;
  padding:.8rem 1.4rem;font:inherit;font-weight:700;cursor:pointer;min-height:var(--tap)}
.briefing-note{font-size:.85rem}
.play-strip{background:#070d24;color:#f4f7ef;border:1px solid #21365a;border-radius:var(--radius);
  padding:1.4rem}
.play-strip-head{display:flex;flex-wrap:wrap;gap:.6rem 1.6rem;align-items:center;justify-content:space-between}
.play-strip h2{font-family:var(--font-display);font-size:1.5rem;margin:0}
.play-badge{background:var(--accent);color:var(--accent-ink);border-radius:8px;padding:.15rem .55rem}
.play-strip-head p{margin:0;color:#b3c0d4}
.play-strip .chip{background:#0d1b33;color:#f4f7ef;border-color:#21365a}
.play-strip .chip-active{background:var(--accent);color:var(--accent-ink)}
.play-tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1rem;margin-top:1rem}
.play-tile{display:grid;gap:.6rem;text-decoration:none;color:#f4f7ef;min-height:var(--tap)}
.play-tile .thumb-art{width:100%;height:120px;border-radius:var(--radius-sm);display:block;
  border:1px solid #21365a}
.play-tile span{display:flex;flex-direction:column;gap:.2rem}
.play-tile small{color:#b3c0d4}
.play-now{color:#b8f135;font-weight:700;font-size:.88rem}
.play-note{color:#b3c0d4}
.play-note a{color:#b8f135}
.page-hero{padding:1.6rem 0 .4rem;display:grid;gap:.8rem}
.page-hero h1{font-family:var(--font-display);font-size:clamp(2.2rem,4.4vw,3.8rem);margin:0;line-height:1.08}
.page-hero p{max-width:46rem;margin:0}
.page-hero-art{padding:0;min-height:430px}
.page-hero-art .hero-copy{justify-content:center}
.search-empty{border:1px dashed var(--border);border-radius:var(--radius-sm);padding:1rem}
.site-footer{border-top:1px solid var(--border);background:var(--bg-soft);margin-top:1rem;
  max-width:100%;overflow-x:clip}
.footer-grid{width:var(--shell);max-width:100%;margin:0 auto;padding:2.2rem 0 1.8rem;display:grid;
  grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) minmax(0,1.2fr) minmax(0,1.2fr);gap:1.6rem 2rem}
.footer-grid p{margin:.55rem 0;line-height:1.6}
.footer-grid p a{display:inline-flex;align-items:center;min-height:var(--tap);padding:.35rem 0;
  font-weight:700}
.footer-brand{font-family:var(--font-display);font-size:1.5rem;font-weight:700;margin:0}
.footer-grid h2{font-size:.85rem;letter-spacing:.16em;text-transform:uppercase;margin:0 0 .8rem}
.footer-grid nav{display:grid;align-content:start;justify-items:start}
.footer-grid nav a{color:var(--text);text-decoration:none;min-height:var(--tap);
  display:inline-flex;align-items:center;padding:.35rem .2rem;max-width:100%}
.footer-legal{width:var(--shell);max-width:100%;margin:0 auto;
  padding:1.1rem 0 calc(1.8rem + env(safe-area-inset-bottom,0px));color:var(--muted);
  border-top:1px solid var(--border);font-size:.88rem;line-height:1.6}
@media (max-width:1180px){
  .hero-grid{grid-template-columns:1fr}
  .rail{grid-template-columns:repeat(3,minmax(0,1fr))}
  .row-three{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .play-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}
  .footer-grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
}
@media (max-width:820px){
  .rail{grid-template-columns:1fr}
  .row-three,.row-two{grid-template-columns:minmax(0,1fr)}
  .hero-panel{min-height:520px}
  .search-pill{order:5;flex:1 1 100%}
  .search-pill input{flex:1;width:auto}
  .main-nav{order:4;flex:1 1 100%;flex-wrap:wrap;justify-content:flex-start;margin-inline:0}
  .main-nav a{white-space:normal;padding:.65rem .55rem}
}
@media (max-width:560px){
  .story-grid,.story-grid-wide{grid-template-columns:1fr}
  .play-tiles{grid-template-columns:1fr}
  .hub-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}
  .footer-grid{grid-template-columns:minmax(0,1fr);gap:1.3rem;padding:1.8rem 0 1.4rem}
  .footer-grid nav a{width:100%}
  .hero-copy{padding:1.2rem}
  .utility-bar{font-size:.78rem}
  .status-rows li{flex-wrap:wrap}
  .status-rows strong{margin-inline-start:1.5rem;text-align:left}
}
@media (min-width:2000px){
  html{font-size:20px}
  :root{--shell:min(1900px,100% - 4rem)}
}
@media (max-width:400px){
  .brand-name{font-size:1.18rem}
  .brand-sub{letter-spacing:.3em}
  .subscribe-btn{flex:1 1 auto;justify-content:center}
  .theme-toggle{flex:0 1 auto}
  .hero-panel{min-height:0}
  .hero-copy{gap:.75rem}
  .hero-copy h1{font-size:clamp(1.9rem,9vw,2.4rem)}
  .page-hero h1{font-size:clamp(1.85rem,8.5vw,2.4rem)}
  .guide-list li{grid-template-columns:auto 1fr}
  .guide-status{grid-column:2;text-align:left}
  .latest-list a{grid-template-columns:64px minmax(0,1fr)}
  .latest-list .thumb-art{width:64px;height:48px}
  .briefing-panel{padding:1.2rem}
  .briefing-panel::after{width:70px;opacity:.35}
  .panel{padding:1.05rem}
  .play-strip{padding:1.05rem}
}

.rich-copy p{margin:.55rem 0}
.rich-copy h3{font-family:var(--font-display);font-size:1.08rem;margin:1rem 0 .35rem}
.steps{list-style:none;counter-reset:step;margin:0;padding:0;display:grid;gap:.7rem}
.steps li{counter-increment:step;padding-inline-start:2.6rem;position:relative}
.steps li::before{content:counter(step);position:absolute;left:0;top:0;width:1.8rem;height:1.8rem;
  border-radius:50%;background:var(--accent);color:var(--accent-ink);font-weight:700;
  display:grid;place-items:center;font-size:.85rem}
.faq{display:grid;gap:.7rem}
.faq details{border:1px solid var(--border);border-radius:var(--radius-sm);padding:.4rem 1rem;background:var(--surface-2)}
.faq summary{cursor:pointer;font-weight:700;min-height:var(--tap);display:flex;align-items:center}
.faq details p{margin:.4rem 0 .8rem}
.desk-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}
@media (max-width:560px){.desk-grid{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *{transition:none!important;animation:none!important}
}
"""

SITE_JS = """(function () {
  var toggle = document.querySelector('[data-theme-toggle]');
  function syncToggle() {
    var theme = document.documentElement.getAttribute('data-theme');
    if (toggle) {
      toggle.setAttribute('aria-pressed', theme === 'light' ? 'true' : 'false');
      toggle.textContent = theme === 'light' ? 'Dark' : 'Light';
    }
  }
  if (toggle) {
    toggle.addEventListener('click', function () {
      var next = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem('gv-theme', next); } catch (e) {}
      syncToggle();
    });
  }
  syncToggle();

  var items = Array.prototype.slice.call(document.querySelectorAll('[data-search-item]'));
  var emptyNote = document.querySelector('[data-search-empty]');
  var input = document.getElementById('site-search');
  var form = document.querySelector('[data-search-form]');
  function filterStories(query) {
    var q = (query || '').trim().toLowerCase();
    var visible = 0;
    items.forEach(function (item) {
      var match = !q || item.textContent.toLowerCase().indexOf(q) !== -1;
      item.hidden = !match;
      if (match) { visible += 1; }
    });
    if (emptyNote) { emptyNote.hidden = visible !== 0; }
    return visible;
  }
  if (input) {
    input.addEventListener('input', function () { filterStories(input.value); });
    var params = new URLSearchParams(window.location.search);
    var initial = params.get('q');
    if (initial) { input.value = initial; filterStories(initial); }
  }
  if (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (items.length === 0 && input && input.value.trim()) {
        window.location.href = form.getAttribute('data-news-href') + '?q=' + encodeURIComponent(input.value.trim());
      } else if (input) {
        filterStories(input.value);
      }
    });
  }

  function wireChips(chipSelector, itemSelector, attr) {
    var chips = Array.prototype.slice.call(document.querySelectorAll(chipSelector));
    var targets = Array.prototype.slice.call(document.querySelectorAll(itemSelector));
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        chips.forEach(function (c) { c.classList.remove('chip-active'); });
        chip.classList.add('chip-active');
        var value = chip.getAttribute(attr);
        targets.forEach(function (item) {
          item.hidden = value !== 'all' && item.getAttribute('data-cat') !== value;
        });
      });
    });
  }
  wireChips('[data-guide-chip]', '[data-guide-item]', 'data-guide-chip');
  wireChips('[data-play-chip]', '[data-play-item]', 'data-play-chip');

  var briefing = document.querySelector('[data-briefing-form]');
  if (briefing) {
    briefing.addEventListener('submit', function (event) {
      event.preventDefault();
      var note = document.querySelector('[data-briefing-note]');
      if (note) {
        note.textContent = 'Demo only. Nothing was stored or sent. '
          + 'The real briefing opens when a mailing list exists behind this form.';
      }
      briefing.reset();
    });
  }
})();
"""



def write(rel_path, content):
    path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content)
    print("wrote", rel_path, len(content.encode("utf-8")), "bytes")


def main():
    write("index.html", home_page())
    write("news/index.html", news_page())
    write("gta-6/index.html", gta6_page())
    write("play/index.html", play_page())
    write("about/index.html", about_page())
    write("contact/index.html", contact_page())
    write("404.html", not_found_page())
    write("assets/tokens.css", TOKENS_CSS)
    write("assets/site.css", SITE_CSS)
    write("assets/site.js", SITE_JS)
    routes = ["", "news/", "gta-6/", "play/", "about/", "contact/"]
    urls = "".join(
        f"  <url><loc>{PAGES_BASE}/{route}</loc><lastmod>2027-01-01</lastmod></url>\n"
        for route in routes)
    write("sitemap.xml",
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + urls + "</urlset>\n")
    write("robots.txt",
          "User-agent: *\nAllow: /\n"
          f"Sitemap: {PAGES_BASE}/sitemap.xml\n")


if __name__ == "__main__":
    main()
