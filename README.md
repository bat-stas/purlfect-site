# purlfect-site

Public pages and data for the Purlfect iOS app (crochet and knitting row counter).

- `library/v1/index.json` — the Library feed: links to free patterns their designers publish online, plus Purlfect's own patterns (`library/v1/purlfect/`). Curation rules: see the app repository's `docs/library/CURATION.md`. Designers: to list or remove a pattern, write to the support address in the app.
- `library/v1/validate.py` — feed validator (`python3 validate.py index.json --http`).

Nothing here is the app's source code.
