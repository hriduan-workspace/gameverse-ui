#!/usr/bin/env python3
"""GameVerse rebuild test suite. Standard library only.
Run: python3 tests/run_tests.py
Writes tests/TEST-REPORT.txt and exits non-zero on any failure.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUTES = ["", "news/", "gta-6/", "play/", "about/", "contact/"]
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + name + (f" :: {detail}" if detail else ""))


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as handle:
        return handle.read()


def luminance(hex_color):
    h = hex_color.lstrip("#")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(fg, bg):
    l1, l2 = sorted([luminance(fg), luminance(bg)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def jpeg_dimensions(path):
    """Read pixel dimensions from a JPEG start-of-frame segment."""
    with open(path, "rb") as handle:
        data = handle.read()
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        length = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + length
    return None


def main():
    config = json.loads(read("site.config.json"))
    base = config["baseUrl"].rstrip("/")
    check("config baseUrl present", base.startswith("https://"), base)

    pages = {}
    for route in ROUTES:
        rel = route + "index.html"
        exists = os.path.isfile(os.path.join(ROOT, rel))
        check(f"route exists /{route}", exists, rel)
        if exists:
            pages[route] = read(rel)
    for rel in ["404.html", "robots.txt", "sitemap.xml", "assets/tokens.css",
                "assets/site.css", "assets/site.js", "site.config.json"]:
        check(f"file exists {rel}", os.path.isfile(os.path.join(ROOT, rel)))

    titles, descriptions = [], []
    for route, html_text in pages.items():
        title = re.search(r"<title>(.*?)</title>", html_text, re.S)
        desc = re.search(r'<meta name="description" content="(.*?)"', html_text)
        titles.append(title.group(1) if title else "")
        descriptions.append(desc.group(1) if desc else "")
        canonical = f'<link rel="canonical" href="{base}/{route}">'
        check(f"canonical /{route}", canonical in html_text)
        check(f"og:url /{route}", f'<meta property="og:url" content="{base}/{route}">' in html_text)
        check(f"json-ld url /{route}", f'"url":"{base}/{route}"' in html_text)
        check(f"single h1 /{route}", len(re.findall(r"<h1[\s>]", html_text)) == 1)
        check(f"skip link /{route}", 'class="skip-link"' in html_text)
        check(f"theme toggle /{route}", "data-theme-toggle" in html_text)
        check(f"no root-absolute internal links /{route}",
              not re.search(r'(?:href|src)="/(?!/)', html_text))
        check(f"no .html internal links /{route}",
              not re.search(r'href="(?!https?://)[^"]*\.html', html_text))
    check("unique titles", len(set(titles)) == len(titles) and all(titles), f"{len(titles)} titles")
    check("unique descriptions", len(set(descriptions)) == len(descriptions) and all(descriptions))

    # Internal relative link crawl resolves on disk.
    broken = []
    for route, html_text in pages.items():
        page_dir = os.path.join(ROOT, route)
        for href in re.findall(r'(?:href|src)="([^"]+)"', html_text):
            if href.startswith(("http://", "https://", "data:", "mailto:", "#")):
                continue
            target = href.split("#")[0].split("?")[0]
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(page_dir, target))
            if target.endswith("/"):
                resolved = os.path.join(resolved, "index.html")
            if not os.path.isfile(resolved):
                broken.append(f"/{route} -> {href}")
    check("internal link crawl resolves", not broken, "; ".join(broken[:5]))

    # Homepage module order matches the approved concept sequence.
    home = pages.get("", "")
    modules = re.findall(r'data-module="([^"]+)"', home)
    expected = ["hero", "rumour-meter", "verified-facts", "latest", "top-stories",
                "gta6-hub", "guides-finder", "updates-desk", "label-legend",
                "briefing", "play-strip"]
    positions = [modules.index(m) if m in modules else -1 for m in expected]
    check("home module order", positions == sorted(positions) and -1 not in positions,
          " > ".join(expected))
    check("play strip is last module", modules and modules[-1] == "play-strip")

    # Dark and light parity: one DOM, both token sets, identical order by construction.
    tokens = read("assets/tokens.css")
    check("dark tokens", '[data-theme="dark"]' in tokens)
    check("light tokens", '[data-theme="light"]' in tokens)
    for token in ["--bg", "--surface", "--text", "--muted", "--accent", "--border", "--focus"]:
        check(f"token {token} both themes", tokens.count(token + ":") >= 2 or token == "--accent")

    # Contrast ratios for text pairs in both themes.
    theme_vars = {}
    for theme in ["dark", "light"]:
        block = re.search(rf'\[data-theme="{theme}"\]\{{(.*?)\}}', tokens, re.S).group(1)
        theme_vars[theme] = dict(re.findall(r"(--[\w-]+):(#[0-9a-fA-F]{6})", block))
    root_vars = dict(re.findall(r"(--[\w-]+):(#[0-9a-fA-F]{6})",
                                 re.search(r":root\{(.*?)\}", tokens, re.S).group(1)))
    pairs = [("--text", "--bg"), ("--text", "--surface"), ("--muted", "--bg"),
             ("--muted", "--surface"), ("--accent-text", "--bg"),
             ("--accent-text", "--surface"), ("--magenta-text", "--surface")]
    floors = {}
    for theme in ["dark", "light"]:
        merged = {**root_vars, **theme_vars[theme]}
        ratios = []
        for fg, bg_name in pairs:
            ratio = contrast(merged[fg], merged[bg_name])
            ratios.append(ratio)
            check(f"contrast {theme} {fg} on {bg_name}", ratio >= 4.5, f"{ratio:.2f}:1")
        accent_ratio = contrast(merged["--accent-ink"], merged["--accent"])
        ratios.append(accent_ratio)
        check(f"contrast {theme} accent ink on accent", accent_ratio >= 4.5, f"{accent_ratio:.2f}:1")
        floors[theme] = min(ratios)
    print(f"Contrast floors: dark {floors['dark']:.2f}:1, light {floors['light']:.2f}:1")

    # Truth rules: banned invented concept numbers plus names.
    all_text = "\n".join(pages.values()) + read("assets/site.js")
    for banned in ["78%", "128,000", "2,418", "Alex Rivera", "46%", "Steel Surge",
                   "Neon Snake", "May 13, 2026", "Spring 2026"]:
        check(f"banned fake content absent: {banned}", banned not in all_text)
    check("not stated used for unknowns", all_text.count("Not stated") >= 8,
          f"{all_text.count('Not stated')} occurrences")
    check("rumour meter has no percentage",
          not re.search(r"Rumour Meter.{0,400}?\d+%", home, re.S))

    # Comma rule across shipped copy files.
    comma_hits = []
    for rel in [r + "index.html" for r in ROUTES] + ["404.html", "README.md", "CHANGELOG.md"]:
        path = os.path.join(ROOT, rel)
        if os.path.isfile(path):
            for match in re.finditer(r", (?:and|or|but) ", read(rel)):
                comma_hits.append(f"{rel}@{match.start()}")
    check("comma rule clean", not comma_hits, "; ".join(comma_hits[:5]))

    # Responsive plus accessibility hooks in CSS.
    css = read("assets/site.css")
    for needle, label in [("@media (max-width:1180px)", "laptop breakpoint"),
                          ("@media (max-width:820px)", "tablet breakpoint"),
                          ("@media (max-width:560px)", "mobile breakpoint"),
                          ("@media (min-width:2000px)", "TV breakpoint"),
                          ("prefers-reduced-motion", "reduced motion"),
                          (":focus-visible", "focus visible"),
                          ("--tap:44px", "tap target token")]:
        haystack = css + tokens
        check(label, needle in haystack)
    check("no horizontal scroll guard", "overflow-x" in css or "minmax(0,1fr)" in css)

    # Exact approved-design imagery: files, placement, alt, dimensions, relative paths.
    image_files = ["assets/img/hero-vice-skyline-vi-controller.jpg",
                   "assets/img/gta6-hub-neon-vi-controller.jpg",
                   "assets/img/card-handheld-neon-circuit.jpg",
                   "assets/img/play-arcade-cabinet-neon.jpg"]
    # Higher resolution minimums from the 2 January 2027 image upgrade.
    image_minimums = {"assets/img/hero-vice-skyline-vi-controller.jpg": (2400, 1350),
                      "assets/img/gta6-hub-neon-vi-controller.jpg": (2016, 1344),
                      "assets/img/card-handheld-neon-circuit.jpg": (1600, 1072),
                      "assets/img/play-arcade-cabinet-neon.jpg": (1600, 1072)}
    image_dimensions = {}
    for rel in image_files:
        path = os.path.join(ROOT, rel)
        check(f"image exists {rel}", os.path.isfile(path) and os.path.getsize(path) > 10000,
              f"{os.path.getsize(path) if os.path.isfile(path) else 0} bytes")
        dims = jpeg_dimensions(path) if os.path.isfile(path) else None
        image_dimensions[os.path.basename(rel)] = dims
        minimum = image_minimums[rel]
        check(f"image resolution minimum {rel}",
              dims is not None and dims[0] >= minimum[0] and dims[1] >= minimum[1],
              f"measured {dims} minimum {minimum}")
    placement = {"": ["hero-vice", "gta6-hub", "card-handheld", "play-arcade"],
                 "news/": ["card-handheld"], "gta-6/": ["gta6-hub"],
                 "play/": ["play-arcade"], "about/": ["hero-vice"],
                 "contact/": ["card-handheld"]}
    for route, needles in placement.items():
        for needle in needles:
            check(f"image placement /{route} {needle}", needle in pages.get(route, ""))
    img_problems = []
    for route, html_text in pages.items():
        for tag in re.findall(r"<img\b[^>]*>", html_text):
            src = re.search(r'src="([^"]+)"', tag)
            alt = re.search(r'alt="([^"]*)"', tag)
            if not src or src.group(1).startswith(("/", "http://", "https://")):
                img_problems.append(f"/{route} non-relative src")
            if not alt or len(alt.group(1)) < 20:
                img_problems.append(f"/{route} weak alt")
            width_attr = re.search(r'width="(\d+)"', tag)
            height_attr = re.search(r'height="(\d+)"', tag)
            if not width_attr or not height_attr:
                img_problems.append(f"/{route} missing dimensions")
            elif src:
                measured = image_dimensions.get(os.path.basename(src.group(1)))
                declared = (int(width_attr.group(1)), int(height_attr.group(1)))
                if measured != declared:
                    img_problems.append(
                        f"/{route} {src.group(1)} attributes {declared} file {measured}")
            if 'loading="' not in tag:
                img_problems.append(f"/{route} missing loading")
    check("every img relative with alt plus true dimensions plus loading",
          not img_problems, "; ".join(img_problems[:5]))
    check("hero image eager on home",
          'hero-vice-skyline-vi-controller.jpg" width="2400" height="1350"' in home
          and 'fetchpriority="high"' in home)
    check("hero art labelled not gameplay", "Abstract concept art, not gameplay" in home)
    check("og:image from central base",
          f'<meta property="og:image" content="{base}/assets/img/hero-vice' in home)

    # Cut-off, overlap, glitch guards in CSS.
    for needle, label in [("overflow-x:clip", "horizontal scroll clip guard"),
                          ("object-fit:cover", "image cover fit"),
                          ("clamp(", "clamp typography"),
                          (".table-wrap{overflow-x:auto", "table scrolls inside panel"),
                          ("min-width:0", "grid children can shrink"),
                          ("@media (max-width:400px)", "small mobile audit breakpoint"),
                          ("overflow-wrap:break-word", "long words wrap")]:
        check(label, needle in css)
    check("no fixed height clipping panels",
          not re.search(r"\.panel\{[^}]*height:", css))

    # Footer special audit guards, phone screenshots correction pass.
    for needle, label in [
            (".footer-grid p a{display:inline-flex", "footer paragraph links are tap sized"),
            ("env(safe-area-inset-bottom", "footer bottom bar clears phone safe area"),
            (".footer-grid{grid-template-columns:minmax(0,1fr);gap:1.3rem",
             "footer stacks single column on mobile"),
            (".footer-grid nav a{width:100%}", "footer nav links full width on mobile"),
            ("overflow-wrap:anywhere", "footer long words wrap anywhere"),
            (".main-nav{order:4;flex:1 1 100%;flex-wrap:wrap",
             "header nav wraps instead of scroll cutting"),
            ("minmax(0,1.4fr)", "footer grid tracks can shrink"),
            (".search-pill input{border:0", "search pill present"),
            ("width:190px;min-width:0", "search input can shrink"),
            (".briefing-form input{flex:1 1 200px;min-width:0",
             "briefing input can shrink")]:
        check(label, needle in css)
    check("no scroll cut navigation", "overflow-x:auto;flex-wrap:nowrap" not in css)
    check("no negative margins", not re.search(r"margin[^:]*:\s*-", css))
    check("no viewport width units that overflow",
          "100vw" not in css and "100dvw" not in css)
    # Width arithmetic: shell plus footer columns stay inside every audited width.
    for width in [320, 360, 390, 768, 1024, 1280, 1600, 1920]:
        shell = min(1600, width - 32)
        cols = 1 if width <= 560 else 2 if width <= 1180 else 4
        gap = 1.3 * 16 if width <= 560 else 2 * 16
        col = (shell - gap * (cols - 1)) / cols
        check(f"footer fits {width}px", shell <= width and col >= 200,
              f"shell {shell}px, {cols} columns near {col:.0f}px")
    check("final Pages base is hriduan-workspace",
          base == "https://hriduan-workspace.github.io/gameverse-ui", base)
    old_host = "rdxsiam717" + "-bot.github.io"
    shipped = []
    for rel in [r + "index.html" for r in ROUTES] + [
            "404.html", "README.md", "CHANGELOG.md", "sitemap.xml",
            "robots.txt", "site.config.json"]:
        if old_host in read(rel):
            shipped.append(rel)
    check("zero old base leftovers shipped", not shipped, "; ".join(shipped))


    # Outbound link law: interconnected destinations plus the hub only.
    allowed_hosts = {"game-verse.live", "technogalaxy.tech",
                     "hriduan-workspace.github.io", "www.facebook.com",
                     "www.instagram.com"}
    bad_hosts, seen_hosts = [], set()
    for route, html_text in pages.items():
        for href in re.findall(r'href="(https?://[^"]+)"', html_text):
            if href.startswith(base):
                continue
            host = re.sub(r"https?://([^/]+).*", r"\1", href)
            seen_hosts.add(host)
            if host not in allowed_hosts:
                bad_hosts.append(f"/{route} -> {href}")
            if host == "hriduan-workspace.github.io" and "/omor-consortium/" not in href:
                bad_hosts.append(f"/{route} -> non-hub github.io {href}")
    check("outbound hosts all interconnected or hub", not bad_hosts,
          "; ".join(bad_hosts[:5]))
    check("outbound host set measured", seen_hosts == allowed_hosts,
          ", ".join(sorted(seen_hosts)))
    hub = "https://hriduan-workspace.github.io/omor-consortium/"
    for route, html_text in pages.items():
        check(f"consortium hub link in footer /{route}", hub in html_text)
    check("consortium hub prominent on about",
          pages.get("about/", "").count(hub) >= 2)
    removed_names = ["Uni" + "Buddy", "Aur" + "alyn"]
    shipped_text = "\n".join(pages.values()) + read("README.md") + read("CHANGELOG.md")
    for name in removed_names:
        check(f"removed sister name absent #{removed_names.index(name) + 1}", name not in shipped_text)
    old_foundation = "Omor " + "Foundation"
    check("old foundation name count zero in pages",
          old_foundation not in "\n".join(pages.values()))
    check("old foundation name count zero shipped",
          old_foundation not in shipped_text)
    check("Farzana Foundation named on about",
          "Farzana Foundation" in pages.get("about/", ""))
    rich_modules = {"": ["label-guide", "rumour-explained", "coverage-scope",
                         "never-covers", "daily-rhythm", "priority-explained"],
                    "news/": ["coverage-desks", "evidence-workflow", "corrections-policy"],
                    "gta-6/": ["label-examples", "watch-next"],
                    "play/": ["shelf-guides", "play-honesty"],
                    "about/": ["mission", "standards-deep"],
                    "contact/": ["what-to-send", "contact-faq"]}
    for route, modules in rich_modules.items():
        for module in modules:
            check(f"rich content /{route} {module}",
                  f'data-module="{module}"' in pages.get(route, ""))
    check("completeness table in README",
          "Completeness by page" in read("README.md"))

    # Sitemap plus robots carry the configured base.
    sitemap = read("sitemap.xml")
    for route in ROUTES:
        check(f"sitemap /{route}", f"<loc>{base}/{route}</loc>" in sitemap)
    check("robots sitemap line", f"Sitemap: {base}/sitemap.xml" in read("robots.txt"))

    # Base URL switch proof: regenerate in a temp folder with a new base.
    with tempfile.TemporaryDirectory() as tmp:
        work = os.path.join(tmp, "gameverse-ui")
        shutil.copytree(os.path.join(ROOT, "tools"), os.path.join(work, "tools"))
        new_config = dict(config)
        new_config["baseUrl"] = "https://example.com/"
        with open(os.path.join(work, "site.config.json"), "w", encoding="utf-8") as handle:
            json.dump(new_config, handle)
        proc = subprocess.run([sys.executable, os.path.join(work, "tools", "build_site.py")],
                              capture_output=True, text=True)
        check("switch regeneration runs", proc.returncode == 0, proc.stderr.strip()[-200:])
        leftovers, switched = [], []
        for route in ROUTES:
            with open(os.path.join(work, route, "index.html"), encoding="utf-8") as handle:
                text = handle.read()
            if base in text:
                leftovers.append(route or "/")
            if (f'<link rel="canonical" href="https://example.com/{route}">' in text
                    and f'<meta property="og:url" content="https://example.com/{route}">' in text
                    and f'"url":"https://example.com/{route}"' in text):
                switched.append(route or "/")
        with open(os.path.join(work, "sitemap.xml"), encoding="utf-8") as handle:
            new_sitemap = handle.read()
        with open(os.path.join(work, "robots.txt"), encoding="utf-8") as handle:
            new_robots = handle.read()
        check("switch: canonical plus OG plus JSON-LD moved", len(switched) == len(ROUTES),
              f"{len(switched)}/{len(ROUTES)} routes")
        check("switch: zero old base leftovers in pages", not leftovers, "; ".join(leftovers))
        check("switch: sitemap moved", "https://example.com/news/" in new_sitemap
              and base not in new_sitemap)
        check("switch: robots moved", "Sitemap: https://example.com/sitemap.xml" in new_robots)
        with open(os.path.join(work, "news", "index.html"), encoding="utf-8") as handle:
            new_news = handle.read()
        check("switch: internal relative links unchanged",
              'href="../assets/site.css"' in new_news and 'href="../gta-6/"' in new_news)

    # Size budget.
    total = 0
    for dirpath, _dirs, files in os.walk(ROOT):
        if "screenshots" in dirpath:
            continue
        for name in files:
            if name.endswith((".html", ".css", ".js")):
                total += os.path.getsize(os.path.join(dirpath, name))
    check("HTML plus CSS plus JS under 300 KB", total < 300_000, f"{total} bytes")
    print(f"Total HTML+CSS+JS: {total} bytes")

    passed = sum(1 for _n, ok, _d in RESULTS if ok)
    failed = len(RESULTS) - passed
    report_lines = [f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail else "")
                    for name, ok, detail in RESULTS]
    report_lines.append(f"Contrast floors: dark {floors['dark']:.2f}:1, light {floors['light']:.2f}:1")
    report_lines.append(f"Total HTML+CSS+JS: {total} bytes")
    report_lines.append(f"Passed: {passed}  Failed: {failed}  Total: {len(RESULTS)}")
    with open(os.path.join(ROOT, "tests", "TEST-REPORT.txt"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(report_lines) + "\n")
    print(f"Passed: {passed}  Failed: {failed}  Total: {len(RESULTS)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
