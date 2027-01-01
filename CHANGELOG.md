# Changelog

## Known weaknesses first

- Visual screenshot verification depends on a headless renderer that previously refused to start.
  Status is recorded honestly in `screenshots/README.txt`. Nothing is faked.
- Card art is inline SVG illustration only. Real editorial photography waits for verified rights.
- Guide desks carry preparation status. No guide is invented to fill a panel.
- Briefing form is a labelled local demo. No mailing list exists behind it.
- Newsroom email, UniBuddy address, Auralyn address all read as Not stated.
- Two newest story cards link to the live publication home until exact slugs are verified.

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
