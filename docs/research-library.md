# Searchable research library

Visit **https://xuzikang.github.io/Awesome-MedIA-Fairness/**.

The English research library reads the same approved `data/catalog.json` as the README. Search titles, authors, venues, summaries and taxonomy values. Combine methodology, year, modality/domain, research focus, protected attribute, article type and verified-code filters. Results default to newest first using the original publication-date precision. Filter and page state are saved in the URL for bookmarking and sharing. All filters intersect; reset them to return to the full catalog.

Only catalog entries are published. Candidate queues, exclusion evidence, private full texts, model configuration and human-review records are never copied to the Pages artifact. A code link means the catalog contains a verified link; absence does not establish that code is unavailable. Review and commentary entries are visibly labeled. Historical catalog entries retain their existing evidence limits and approvals.

## Maintainer workflow

The existing two-stage review remains authoritative: discovery and initial screening → human approval → full-text editorial classification and code verification → catalog/README commit. Updating `data/catalog.json` on `main` automatically rebuilds the site with `.github/workflows/deploy-pages.yml`. Screening-only updates do not change the published library. Nothing on this site grants approval or writes to the repository.

The website is a dependency-free static frontend in `site/`. `scripts/build_site.py` creates a small `_site/` artifact with an explicit field allowlist. GitHub Pages must use **GitHub Actions** as its publishing source. Pull requests build and test but do not deploy.

## Local preview

```sh
python3 scripts/build_site.py
python3 -m http.server 8765 --directory _site
```

Open http://localhost:8765/ (serve over HTTP rather than opening `index.html` directly).

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_catalog.py
node --test tests/site.test.mjs
```

The Markdown catalog remains available as a portable reference and a JavaScript-free alternative. Site annotations use the existing CC BY 4.0 terms; application code uses the repository MIT license.
