# SEO recommendations: pythonforthelab.com

*From the December 2026 portfolio audit. Evidence, query tables and per-article data: [`../seo-reports/pythonforthelab.md`](../seo-reports/pythonforthelab.md). Owner decisions: [`../DECISIONS.md`](../DECISIONS.md). Repo conventions: [`AGENTS.md`](AGENTS.md).*

## What happened

The flagship site, and the strongest domain in the portfolio. Search clicks fell **from ~1,600/month (Oct 2025) to 413/month (Nov 2026)**, in two phases:

1. **Dec 2025 – Jun 2026:** positions held at about 7–9, but the share of searchers who clicked fell 60–75%, mostly in the US. This matches Google's AI Overviews answering beginner "what is…" queries.
2. **Jul – Nov 2026:** impressions fell about 75% in every country, and head terms slid to page 2 ("hdf5" 10.5 → 22.6, "h5py" 7.4 → 12.4). This looks like a core-update re-evaluation of ageing tutorials.

A self-inflicted canonical/redirect conflict that dates back to 2018, and pages weighing 11–22 MB, made both phases worse.

**Realistic target:** 700–900 clicks a month in 3–5 months. Much of the lost US click share won't come back.

## Decisions that apply

- **Edit articles, don't rewrite them.** Never change `date:`; add `modified:` instead.
- **Two-way links** with www.aquiles.me, the digital garden and Dispertech are encouraged.
- **D4:** allow all AI search and training bots.
- **D5:** past workshops are the best backlink opportunity (see §4).
- **D6:** LinkedIn is the only social profile.

## Done: branch `seo-fixes` (commit `f678bdf`, merged into `main`)

- [x] Stork search removed, along with the libssl/Stork download in the Netlify build (now just `make publish`).
- [x] Trailing-slash URLs for articles and pages, so canonicals, internal links, sitemap and feed all match the served URLs.
- [x] Wrong canonicals fixed (hire-me, 404, page, home, about, books, courses). Tag and author archives are `noindex`; the unlinked archive pages are no longer built.
- [x] 12 header PNGs (42 MB) converted to 1600 px JPEGs (3 MB). Homepage 22 MB → 1.6 MB; articles ~10 MB → ~1.7 MB.
- [x] JSON-LD: TechArticle + Breadcrumb on 44 articles, Organization + WebSite on the homepage, Book (ISBN) on /books/, ProfilePage on /about/, all using the `https://www.aquiles.me/#person` author.
- [x] An author box and the about page link to www.aquiles.me and the garden.
- [x] `llms.txt` generated from the article list; a `Sitemap:` line in robots.txt; the RSS link and feed domain fixed.
- [x] Visible bugs fixed: byline printing raw HTML, mobile menu hidden behind the header, the free-chapters PDF 404, the footer "Contact Us" 404 and the homepage OG image 404.
- [x] HDF5 article's original publish date (2018-03-19) restored, with `modified: 2026-01-09`.

## 1. Right after merging

- [x] Merge `seo-fixes` into `main`.
- [ ] Check the live deployment: URLs, canonicals, page weight, and that the build works without Stork (Netlify now, Cloudflare after the move: see `AGENTS.md`).
- [ ] **Search Console:** remove `https://www.pythonforthelab.com/sitemap.xml` and submit `https://pythonforthelab.com/sitemap.xml`. Check its 5 warnings.
- [ ] **Search Console → URL Inspection → Request indexing:**
  - the three pages where Google picked the redirecting URL: `complete-guide-to-imports-in-python-absolute-relative-and-more`, `monkey-patching-and-its-consequences`, `documenting-with-sphinx-and-readthedocs`;
  - the homepage.
- [x] **D6:** remove `twitter:creator` / `@aquicarattino` from `article.html`, `index.html` and `static_index.html`.

## 2. Titles, descriptions and targeted article edits

All of these are edits, not rewrites. Add `modified:` and a visible "Tested with Python 3.13 / <lib> x.y" line to each.

- [x] **Titles and meta descriptions for the top 15 articles** (done for all 45 articles, /books/ and /courses/): 130–155 characters, containing the query plus a "for scientists/lab" differentiator. Add descriptions to /books/ and /courses/. *S, M.*

All rows below are done (Dec 2026), with `modified: 2026-12-02` and a "Tested with" line. Singletons got only the new description.

| Article (source file) | Evidence | Change | Effort / impact |
|---|---|---|---|
| **HDF5** `02_HDF5_python.md` | 357 → 47 clicks; h5py `create_dataset`/compression queries ~2k impressions, 0 clicks | Add H2 "Compression and chunking with `create_dataset`" and a short H2 on pandas/PyTables vs h5py; a 5-line quick-answer box; retitle "How to Use HDF5 Files in Python (h5py Tutorial with Examples)" | M / H |
| **Threads data sharing** `32_Threads_Part_2.rst.md` | 312 → 87; "do threads share memory" 460 impressions, 0 clicks | Add H2 on free-threaded Python 3.13/3.14; H2 "Updating a GUI (Tkinter/Qt) from another thread"; a short "Do threads share memory? Yes…" answer near the top | M / H |
| **Matplotlib** `tips/05_matplotlib.md` | 123 → 18; figsize/dpi queries ~3.5k impressions at positions 10–15 | Add H2 "Setting figure size (`figsize`) and DPI"; mention `layout='constrained'`; retitle around figure size/DPI | S / H |
| **Imports** `37_absolute_relative_imports.md` | 78 → 16; relative-import queries at positions 10–20 | Add H2 on `python -m` and "attempted relative import with no known parent package"; replace `sys.path` hacks with `pyproject.toml` + `pip install -e .` | M / H |
| **setup.py** `38_creating_setup_py.md` | 242 → 5; teaches the deprecated `setup.py install` | Top note + H2 "Modern packaging: `pyproject.toml`"; keep setup.py as the legacy section; retitle | M / M |
| **Arduino** `39_use_arduino_with_python.md` | "how to program arduino with python" 3,890 impressions, 0 clicks, position 8.8 | Retitle "How to Program and Control an Arduino with Python (pySerial)"; add a section answering the query; mention pyFirmata/Telemetrix | S / M |
| **Basler** `44_basler_cameras.md` | 146 → 13; "pypylon" 2.8k impressions | "Tested with" line; H2 on `GrabStrategy`, hardware triggers and saving to HDF5; retitle "pypylon Tutorial: …" | S / M |
| **SQLite** `15_Storing_data_3.rst.md` | 116 → 19; "numpy vs sqlite" 644 impressions, 0 clicks | H2 "Storing NumPy arrays in SQLite, and when to use HDF5 instead" | S / M |
| **Mutable/immutable** + **copies** | ~10k impressions/90d each, CTR ~0.1% | Comparison tables; a "bugs it causes in scientific code" angle in the title | S / L–M |
| **Slots / descriptors / singleton** | positions 10–16 | `@dataclass(slots=True)`; `__set_name__`; properties-vs-descriptors table | S / L |

- [x] **Quick-answer blocks** (2–4 sentences + minimal code at the top) on the top 8 articles. They give AI answers a clean chunk to cite. *S, M.* Done on HDF5, threads, matplotlib, imports, mutable, copies, setup.py (note) and the new formats article; Arduino got a comparison section instead. Basler and SQLite have none yet.

## 3. New pages and internal linking

- [x] **`/lab-automation/` hub:** "python lab" and "lab python" get 5.8k impressions and currently land on the homepage. Link the instrument articles (NI, Arduino, Basler, network devices, ZMQ, Lantz, PFTL DAQ), the book and the courses. *M, H.*
- [x] **"HDF5 vs SQLite vs NumPy vs Zarr for scientific data":** links the 4 storing articles and targets "numpy vs sqlite". *M, M.*
- [x] **Series navigation:** render prev/next links for the existing `series:` front matter (Parallelizing, Saving Data, ZMQ). *S, M.*
- [x] **"Next steps" links** at the end of every article, pointing to the hub, book and courses. *S, M.*
- [x] **Homepage cards** (`HOMEPAGE_FEATURED` in `settings.py`): show the evergreen winners (threads, HDF5, Basler, matplotlib, imports, SQLite). *S, L–M.*
- [x] **Courses page:** add `Course` schema and a "Past workshops" list (D5). *S, M.*
- [x] **Core Web Vitals:** jQuery, jquery-migrate (which was a 404 on every page) and `functions.js` removed; the menu is plain JS. Unused Markazi Text font dropped. *M, L.*

## 4. Backlinks and outreach

- [ ] **Past workshop hosts:** ask each for a link from their course or resource page to the free material, book or courses, plus a testimonial. University links are the most valuable this site can get.
  - NPL (UK National Physical Laboratory): Dec 2024, Apr 2024
  - Uni Hamburg (CUI graduate school): Mar 2020
  - FOTEC: Jun 2019
  - LMU Munich: Apr 2019
  - VU Amsterdam: Jan 2019, Dec 2018
  - TU Delft: Aug 2018
- [ ] **GitHub/PyPI:**
  - Add a README to `PFTL/website_example_code` mapping each folder to its article.
  - Add a PFTL org profile README.
  - Book repos' homepage field → `https://pythonforthelab.com/books/`.
  - Fix the malformed `https:///www...` link in the `PFTL/pythonforthelab` README.
  - Add one-line READMEs to the workshop repos.
  - Add `project_urls` to `py4lab` and `experimentor` on their next release.
  - *Note: the PFTL org rejects the current `gh` token (lifetime > 366 days); shorten it to use the API.*
- [ ] **Maintainer and resource lists:** h5py docs/wiki, pypylon/Basler community resources, PyVISA/pymeasure/QCoDeS docs, scientific-Python and lab-automation awesome-lists, pythonbooks.org.
- [ ] **University LibGuides** (Python for scientists, lab automation): pitch the evergreen tutorials.
- [ ] **Newsletters:** resubmit updated articles to Python Weekly (already sends ~19 sessions per 90 days) and PyCoder's Weekly.
- [ ] **Syndication with canonical links:** dev.to and Hashnode for selected tutorials.

## 5. Manual tasks

- [ ] Check the dates of the Apr–Jun and Jul–Sep 2026 drops against the Google Search Status Dashboard (core and spam updates).
- [ ] **GA4:** filter `aocr.org` (~650 fake sessions in 90 days) and the other spam referrers. Add an "AI assistants" channel group.
- [ ] **Bing Webmaster Tools:** import from GSC, submit the sitemap, and set up IndexNow (key file + a post-deploy ping on Netlify).

## Success measures

- ≥ 800 clicks a month by mid-2027.
- The HDF5, threads and matplotlib articles back on page 1 for their head terms.
- ≥ 10 new referring domains from .edu, .ac or .nl sites.
