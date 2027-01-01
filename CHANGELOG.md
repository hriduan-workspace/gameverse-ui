# Changelog

## Known weaknesses first

- Visual screenshot verification depends on a headless renderer that previously refused to start.
  Status is recorded honestly in `screenshots/README.txt`. Nothing is faked.
- Imagery is generated exact-design artwork. Real editorial photography waits for verified rights.
- Headless Chrome was retried on 1 January 2027 and refused to start again with the
  same domain policy error. The cut-off plus overlap audit therefore stands on CSS
  inspection plus automated guard tests, pending a real browser pass.
- Guide desks carry preparation status. No guide is invented to fill a panel.
- Briefing form is a labelled local demo. No mailing list exists behind it.
- Newsroom email reads as Not stated. Farzana Foundation is the only foundation name used.
- Two newest story cards link to the live publication home until exact slugs are verified.

## v1.4.0, 2 January 2027

- Outbound link law applied. GameVerse now links only to interconnected
  destinations plus the Omor Consortium hub. Nothing else is linked.
  Allowed hosts measured: game-verse.live, technogalaxy.tech,
  hriduan-workspace.github.io hub path only, facebook.com, instagram.com.
- Omor Consortium hub linked in every footer plus the About network panel.
- Non-interconnected sister mentions removed from pages, README, changelog.
- Farzana Foundation named on the About page. Old foundation name count is
  zero across generated pages, README, changelog, guarded by tests.
- Rich honest content added to every header page. Home gains label reading,
  rumour meter explanation, coverage scope, never-cover list, daily rhythm,
  priority explanation. News gains desks, evidence workflow, corrections
  policy, archive guide. GTA 6 gains label examples, watch-next signals,
  leak handling. Play gains shelf guides, session tips, accessibility notes.
  About gains mission, honest planned ownership, standards in practice.
  Contact gains sending guidance, response honesty, plain FAQ.
- Completeness measured per page in the README with the basis stated.
  No page claims 100 percent. Targets describe a fuller build.
- Exact high-resolution imagery, dark plus light parity, footer fixes held.

## v1.3.0, 2 January 2027

- Higher resolution exact approved-design imagery integrated at the same positions.
  Same subjects, composition, palette, crops, placement, alt text, lazy loading.
  No living creatures. No palm trees. Hero art stays labelled abstract concept art.
- Measured dimensions, old to new:
  Hero Vice skyline 1600x900 to 2400x1350, 695453 bytes.
  GTA 6 Hub artwork 1200x800 to 2016x1344, 447712 bytes.
  Handheld card art 1000x666 to 1600x1072, 326855 bytes.
  Arcade play tile art 1000x666 to 1600x1072, 413593 bytes.
- Width plus height attributes regenerated from the new measured dimensions.
- Automated guards now assert each image file meets its resolution minimum.
  Guards also assert every width plus height attribute matches its image file.
- GameVerse carries no Bangladesh map, so no map replacement applies here.
  Its only map content is GTA 6 map-claims text with evidence labels.

## v1.2.0, 2 January 2027

- Urgent correction pass after phone screenshot review. Footers audited first.
  Footer paragraph links now carry full 44 pixel tap targets.
  Footer stacks in one generous column on mobile. Nav links run full width.
  Bottom legal bar clears the phone safe area. Long footer words wrap anywhere.
- Header navigation wraps on tablet plus phone instead of scroll cutting options.
- Every grid track uses shrinkable minimums. Search plus briefing inputs can shrink.
  Long words wrap inside links, spans, strong text, small text, captions.
- Width arithmetic guards cover 320, 360, 390, 768, 1024, 1280, 1600, 1920 pixels.
  No negative margins. No viewport width units. No fixed height panel clipping.
- GitHub username rename followed through the one central base URL field.
  Final Pages address: https://hriduan-workspace.github.io/gameverse-ui/
  Canonical tags, Open Graph URLs, sitemap, robots, structured data regenerated.
  Zero old address leftovers in shipped pages, README, changelog, sitemap, robots.
  Internal links stay relative. Custom domain switch remains one field plus regenerate.

## v1.1.0, 1 January 2027

- Integrated the exact approved-design images at concept positions.
  Hero Vice skyline with neon VI plus controller. GTA 6 Hub artwork.
  Handheld card art. Arcade play tile art. Same subject, composition, palette.
  No living creatures. No palm trees. Hero art labelled abstract concept art, not gameplay.
- Top Stories, Latest thumbnails, Guides card, Play tiles reuse the exact images
  with distinct crops. News, GTA 6, Play, About, Contact pages carry matching banners.
- Cut-off plus overlap plus glitch audit across 360, 768, 1280, 1600, 1920 widths.
  Horizontal scroll clip guard added. Grid children can shrink below content size.
  Tables scroll inside their panel. Status rows use flex instead of floats.
  Briefing circuit pattern no longer covers heading text. Guide status wraps on mobile.
  Small-mobile breakpoint tightens brand, hero type, thumbnails, panel padding.
- Open Graph image added, derived from the one central base URL.
- Test suite grew with image placement, alt text, dimension, overflow guard checks.

## v1.0.0, 1 January 2027

- Rebuilt the GameVerse interface from scratch to match the approved merged design.
  Vice Editorial plus Arcade Press. News first. Browser gaming secondary.
- Homepage modules follow the concept order: utility bar, sticky header, lead story,
  evidence rail, top stories, GTA 6 hub, guides finder, updates desk, label legend,
  lime briefing panel, play strip last, network footer.
- Dark navy plus lime plus magenta theme. Warm ivory light theme.
  Identical modules, identical order, persisted toggle, system preference on first visit.
- Inline SVG Vice-style skyline art with neon VI sign plus controller silhouette.
  Artwork is labelled abstract concept art, never gameplay.
- Real verified stories only, each with an evidence label.
  Invented concept numbers, vote counts, reader counts, fake bylines all excluded.
- One central base URL in `site.config.json`, field `baseUrl`.
  Canonical tags, Open Graph URLs, sitemap, robots, structured data derive from it.
  Custom domain connection is skipped today. The switch later is one field plus regenerate plus redeploy.
- Relative clean URLs throughout, ready for a project subpath today, a custom domain later.
- Test suite covers routes, links, parity tokens, contrast, comma rule, truth rules,
  size budget, base URL switching with a proof regeneration.
