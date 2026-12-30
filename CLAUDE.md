# kingsmint.org

The website, in English and Slovak (`docs/sk/`). GitHub Pages serves `docs/` from `main`: a merge is live in some minutes.

- This repository is public. Personal data (IBANs, names, amounts, real statements) never goes into it; examples are made up.
- The question pages and the links to them on the main pages are built: `uv run python web/build.py` writes them into `docs/`.
  The layout is in `web/question.html` and `web/card.html`, the texts in `web/questions/<question>.toml` (one file per
  question, both languages) and `web/texts.toml`, the look in `docs/style.css`. Never edit those pages by hand.
- `uv run pytest` must pass: the pages are built, and each link and picture within the site exists.
- An address that was once published goes on working: the installed apps open `https://kingsmint.org/#download`.
- The videos are at videos.kingsmint.org, the installers at download.kingsmint.org and the demo at demo.kingsmint.app
  (all Cloudflare), none of them here.
- A commit message says what changed in the first line, and in the body why.
