# Qi Yang's academic website

[qiyang-ustc.github.io](https://qiyang-ustc.github.io/) is a static site. GitHub Actions publishes the contents of `docs/` when `main` changes.

## Update the site

1. Edit `data/public_cv.json` to update publications, talks, research, CV entries, software, and recent work. Use the last component of a DOI or arXiv URL when referencing a paper in the research and recent sections. Talk links in recent work refer to the talk's `id`.
2. Use `templates/` for page structure and the original HTML of the notes. Styles and browser interactions live in `docs/assets/`. The two tensor networks are generated in `scripts/diagrams.py`.
3. Build the HTML, Markdown mirrors and downloadable PDFs from the repository root with Python 3.10 or later.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/build_site.py
python3 scripts/build_public_cv.py
python3 scripts/check_site.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [the local site](http://127.0.0.1:8000/). The PDF layout uses Times New Roman and Arial on macOS and falls back to standard PDF fonts elsewhere. Check page breaks when the record or fonts change. Commit the generated files in `docs/` alongside the source changes. The deployment workflow copies the site as built locally.

The web fonts DM Sans and Source Serif 4 are distributed under the SIL Open Font License. Their licenses are in `docs/assets/fonts/`.
