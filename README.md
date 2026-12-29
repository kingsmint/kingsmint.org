# kingsmint.org

The website of [Kingsmint](https://kingsmint.org), an app for your money. GitHub Pages serves `docs/` as it is.

    uv run python web/build.py   # writes the pages of the questions into docs/
    uv run pytest                # they are built, and no link of the site is broken
    python3 -m http.server -d docs

Until 2026-12-29 the site was in [kingsmint/kingsmint](https://github.com/kingsmint/kingsmint), the first app; its history is
here too.
