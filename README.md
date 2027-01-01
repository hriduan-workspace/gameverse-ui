# GameVerse UI

Static rebuild of the GameVerse website interface, built from scratch on 1 January 2027.

## Purpose

GameVerse is an article-first gaming newsroom with browser games as a secondary shelf.
GTA 6 coverage leads. Every claim carries an evidence label.
Browser play sits near the bottom of the page, never above the news.

## Locked design

Approved merged design: Vice Editorial plus Arcade Press.
Dark theme uses deep navy, lime, magenta. Light theme uses warm ivory.
Both themes share identical content, identical modules, identical order.
Serif display headlines, dense editorial grid, thin borders, rounded panels.
No other company design language is used anywhere in this build.

## Structure

- `index.html` home, news first, play strip last
- `news/` story index plus industry desk plus reviews desk
- `gta-6/` GTA 6 hub with verified facts, rumour meter, guides desk
- `play/` secondary game shelves, news links stay prominent
- `about/` editorial standard plus evidence labels
- `contact/` channels plus corrections route
- `404.html` self-contained not-found page
- `assets/img/` exact approved-design imagery, four descriptively named JPG files
  at higher resolution since v1.3.0: hero 2400x1350, hub 2016x1344,
  handheld 1600x1072, arcade 1600x1072, measured from the files on disk
- `assets/tokens.css` design tokens for both themes
- `assets/site.css` layout system, responsive breakpoints, focus states
- `assets/site.js` theme toggle, story search filter, chip filters, demo briefing form
- `tools/build_site.py` generator that emits every page from shared templates
- `tests/run_tests.py` standard-library test suite
- `site.config.json` one central base URL configuration

## Local run

```bash
python3 tools/build_site.py
python3 -m http.server 8000
```

Then open `http://localhost:8000/` in a browser.
Regeneration is safe to repeat. Output files are plain HTML, CSS, JavaScript.

## Test

```bash
python3 tests/run_tests.py
```

The suite checks routes, clean URLs, relative link resolution, module order,
dark plus light tokens, contrast ratios, comma rule, banned invented numbers,
exact image placement, alt text, image resolution minimums, true dimension
attributes matched against each image file, overflow guards, clamp type,
footer stacking, footer tap targets, safe-area clearance, outbound link law,
removed sister names, old foundation name count, rich content modules,
width arithmetic
at 320, 360, 390, 768, 1024, 1280, 1600, 1920 pixels,
sitemap, robots, size budget, base URL switching.
Results land in `tests/TEST-REPORT.txt`.

## Deployment boundary

GitHub Pages project site. Custom domain is skipped for now by Hriduan order on 1 January 2027.
Push plus Pages verification are authorised for this rebuild update only.
Internal links stay clean, relative, trailing-slashed.
The site works at a domain root, under a project subpath, on any static host.

## Custom domain later: the exact one-place change

One file controls every public URL: `site.config.json` at the repository root.
One field controls the address: `baseUrl`.
Current value: `https://hriduan-workspace.github.io/gameverse-ui/`
Example future value: `https://game-verse.live/`
Change that one field, run `python3 tools/build_site.py`, redeploy the folder.
Canonical tags, Open Graph URLs, sitemap, robots, structured data, share links
all update from that single value, immediately, consistently.
Internal relative links need no edits. They already work under any host.
No other file needs touching for the address switch.

## Interlink map

- Omor Consortium hub: https://hriduan-workspace.github.io/omor-consortium/
  linked in every footer plus the About network panel
- TechnoGalaxy: https://technogalaxy.tech/ linked in the network footer
- Live GameVerse publication: https://game-verse.live/ linked for full articles plus play
- Own Facebook Page plus own Instagram profile linked in the utility bar
- Nothing else is linked. Outbound hosts are guarded by an automated test.
- Farzana Foundation is named on the About page without a direct link.
  Readers reach it through the Omor Consortium hub.

## Completeness by page

Measured 2 January 2027 from the generated pages. Basis: five capped ratios
averaged per page. Sections count distinct content modules excluding story
cards. Words count visible text. Interactive counts buttons, inputs, details
elements. Images count image tags. Outbound counts allowed external links.
Targets describe a full build, so no page claims 100 percent yet.

| Page | Sections | Words | Interactive | Images | Outbound | Completeness |
|---|---|---|---|---|---|---|
| Home `/` | 17/18 | 1491/1700 | 15/16 | 14/15 | 27/28 | 93% |
| News `/news/` | 10/12 | 830/1050 | 10/11 | 9/10 | 20/21 | 88% |
| GTA 6 `/gta-6/` | 13/14 | 845/1150 | 10/11 | 7/8 | 15/16 | 88% |
| Play `/play/` | 7/10 | 532/850 | 10/11 | 9/10 | 15/16 | 81% |
| About `/about/` | 9/11 | 613/950 | 10/11 | 5/7 | 15/16 | 80% |
| Contact `/contact/` | 8/10 | 524/850 | 14/15 | 5/7 | 14/15 | 80% |

Header options map onto these pages: GTA 6, News, Updates, Industry, Guides,
Reviews, Play, Subscribe, Theme, Search. Updates plus Industry plus Reviews
anchor into the News page. Guides anchors into the GTA 6 page. Subscribe
anchors to the briefing panel. Theme plus Search work on every page.

## Truth rules

Concept artwork numbers never enter copy. No invented statistics, dates, people, prices.
Allegations stay labelled Unconfirmed. Sales figures stay labelled Estimate.
Unknown details read as Not stated. Rumour Meter stays qualitative, without a percentage.
Briefing form is a labelled local demo. Search filters the on-page story list for real.

## Known weaknesses

- Screenshot evidence depends on a working headless renderer. See `screenshots/README.txt`.
  Phone visual confirmation from Hriduan remains the final narrow-width check.
  The 2 January 2027 correction pass audited footers first at every width from
  320 to 1920 pixels in dark plus light tokens, fixing tap targets, stacking,
  safe-area clearance, wrapping navigation, shrinkable grid tracks.
- Imagery is generated exact-design artwork, labelled abstract concept art where it
  shows the Vice City style skyline. It is never presented as gameplay or evidence.
  Real editorial photography still waits for verified rights.
- Guide desks show honest preparation status until verified guides exist.
- Newsroom email stays Not stated until Hriduan publishes one.
- Two newest story cards link to the live publication home until exact article URLs are verified.
