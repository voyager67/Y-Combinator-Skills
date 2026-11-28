# Y Combinator Skills website

A static, responsive product website and interactive skill catalogue. The site is intentionally dependency-free: no build framework, CDN scripts, fonts, analytics, cookies, backend, or third-party trackers are required.

## Local preview

From the repository root:

```bash
python scripts/build_site_catalog.py
python -m http.server 8000 --directory site
```

Open `http://localhost:8000` in a browser. A local HTTP server is required because the catalogue is fetched as JSON; opening `index.html` directly through `file://` may block that request.

## Catalogue source of truth

`data/skills.json` is generated from `skills/*/SKILL.md`:

```bash
python scripts/build_site_catalog.py
python scripts/build_site_catalog.py --check
```

CI checks that the generated catalogue matches the canonical skill files. Do not hand-edit `data/skills.json`; edit the skill frontmatter and rebuild it.

## Publish with GitHub Pages

The workflow in `.github/workflows/pages.yml` publishes the `site/` directory to GitHub Pages on changes to the site, canonical skill files, or catalogue generator. In repository settings, set **Pages → Build and deployment → Source: GitHub Actions**. The first deployment may require enabling Pages for the repository owner.

This source ZIP does not itself publish a live site. After pushing the repository, enable GitHub Pages with Actions as the source; the workflow then deploys the `site/` directory. The configured canonical URL is `https://voyager67.github.io/y-combinator-skills/`. Update the canonical, social-card, and sitemap URLs if the repository owner or publishing domain changes.

## Accessibility and privacy

The site uses semantic sections, labelled form controls, keyboard-accessible filters, reduced-motion handling, responsive layout, and visible focus states. It loads no analytics, embeds, or external scripts. The catalogue fetch is same-origin and contains only public skill metadata—not customer information or run data.

The site clearly identifies the project as unofficial and does not use Y Combinator logos or imply an affiliation.
