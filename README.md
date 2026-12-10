# Shubham Gade — Academic Website

Source for the academic website of **Shubham Gade**, an agricultural engineer and precision agriculture researcher who completed his doctoral defense at the Asian Institute of Technology (AIT), Thailand, in December 2026.

**Website:** https://shubham-anil-gade.github.io/

## Technology and deployment

- Astro 7, Node.js 24, GitHub Pages.
- Install with `npm ci`; build with `npm run build`.
- `.github/workflows/deploy.yml` builds pull requests and deploys changes merged into `main`.
- Cloudflare Web Analytics is integrated through `src/components/Analytics.astro`. Analytics reports are kept in the private Cloudflare dashboard, not shown publicly.

## Website pages

- Home: academic introduction and recent journal publications.
- About: academic background, teaching and skills.
- Research: scientific questions, experimental approaches and related published work.
- Publications: journal articles, book chapters and conference contributions.
- Projects: doctoral and collaborative projects.
- Research Reading (`/posts/`): selected links to published research.
- Awards: awards and recognition.
- Contact: academic email and research profiles.

## Publications

The website combines reviewed records in `src/data/publications.json` with automatically synchronized records in `src/data/synced-publications.json`.

`.github/workflows/publication-sync.yml` checks ORCID, Crossref and OpenAlex each Monday (02:27 UTC). Eligible new DOI records are validated before publishing. Journal versions of existing preprints can link to their earlier preprint without displaying the same work twice.

For immediate processing of a verified DOI, run **Synchronize Publications** using its manual workflow inputs. New records also feed the homepage's recent journal publication list and the `/rss.xml` publications feed.

## Content quality and testing

Public-facing templates live in `src/pages/` and `src/components/`. Internal review notes, draft announcements and editorial instructions do not belong on published pages.

- `python -m unittest discover -s scripts -p 'test_*.py'` runs publication and public-content checks.
- `npm run build` validates the static site.
- Use pull requests for changes, check the GitHub Actions result, and inspect desktop and mobile layouts before considering an update complete.

The academic CV available on the site is a public copy; do not commit private contact information to the repository.
