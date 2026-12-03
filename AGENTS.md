# Python for the Lab: Agent Guide

Pelican site for https://www.pythonforthelab.com (canonical host is www; the apex 301s to it). It's Aquiles Carattino's oldest and most successful project: tutorials, a book and courses on Python for experimental scientists.

## Build

- Python 3.13 (`.python-version`; Netlify `PYTHON_VERSION`). gensim does not build on 3.14. Install with `pip install -r requirements.txt`.
- Dependencies: top-level packages live in `requirements.in`; `requirements.txt` is the full lock. To change or update them, edit `requirements.in` and run `uv pip compile requirements.in --python-version 3.13 --upgrade -o requirements.txt`. Pelican 4.12 caps pygments below 2.20, so the pygments ReDoS advisory (PYSEC-2026-2987) stays open until Pelican lifts the cap; it only affects build-time highlighting, which the site doesn't use (Prism runs in the browser).
- Theme CSS: Tailwind 3.x (`theme/package.json`). After changing templates or `theme/src/style.css`, run `npx tailwindcss -i src/style.css -o static/css/tw_style.css` in `theme/` and commit the CSS.
- Local: `make run`. Production: `make publish` (uses `settings_publish.py`, `SITEURL = https://www.pythonforthelab.com`). `output/` is generated and not committed.
- **Cloudflare** (static-assets Worker, `wrangler.jsonc`): Workers Builds build command `pip install -r requirements.txt && make publish`, deploy command `npx wrangler deploy`. `content/static/_headers` is copied to `output/_headers`. Both `www` and the apex are Worker custom domains; `src/worker.js` 301s every non-www request to the same path and query on `https://www.pythonforthelab.com` (`run_worker_first: true`). Always write PFTL links as `https://www.pythonforthelab.com/...`. Per D4, keep "Block AI bots" off.
- Netlify (`netlify.toml`) still works the same way until the DNS moves.
- There is no site search. Stork was removed on purpose in Dec 2026 for page weight, so don't re-add it.

## Content rules

- **Edit articles, don't rewrite them.** Targeted improvements are fine: new sections, updated code, titles and descriptions, internal links. Whole-article rewrites are not.
- **Never change an article's `date:`.** When updating, add or bump `modified: YYYY-MM-DD` instead.
- Every article needs a `description:` (130–155 chars, including the main query) and an `image:`.
- Header images: JPEG, at most 1600 px wide, ideally under 300 KB. Never commit multi-MB PNGs.
- Link between articles with `{filename}` links so URLs stay correct.

## URL and SEO conventions

- URLs end with a slash: `blog/{slug}/`, `{slug}/`. Templates link with `{{ SITEURL }}/path/`, never slashless or relative paths. Slugs in front matter have no trailing slash.
- Every template outputs exactly one correct canonical, or `noindex` (tag/author archives, 404).
- JSON-LD: TechArticle + BreadcrumbList on articles, Organization + WebSite on the homepage, Book on /books/, ProfilePage on /about/. The author is always `AUTHOR_PERSON` from `settings.py` (`@id https://www.aquiles.me/#person`).
- `llms.txt` is generated from `theme/templates/llms.txt`. `robots.txt` lives in `content/static/robots.txt`.

## Owner Decisions (2026-12-02; full log in `../DECISIONS.md`)

- **Persona:** links with www.aquiles.me and the digital garden (notes.aquiles.me) go both ways (author box, /about/). Keep them to authorship links, not sitewide link blocks.
- **D1:** Aquiles is not publicly the founder of Venturi Labs or Solbion; never describe him that way.
- **D4: AI crawlers allowed.** robots.txt allows all search and training bots.
- **D5: workshops.** The most recent was NPL (UK), December 2024 (`github.com/PFTL/NPL_241202`). Earlier workshops (NPL, LMU, VU, TU Delft, FOTEC, Hamburg) are confirmed and listed in `../DECISIONS.md`.
- **D6: LinkedIn is the only social profile** (`https://www.linkedin.com/in/aquic/`). Remove `twitter:creator` / `@aquicarattino` and any X, Mastodon or Bluesky links.
