# Welcome to pydocs

**pydocs** turns a folder of Markdown files into a beautiful, fully static documentation website — no server required.

!!! tip "Quick start"
    Run `python build.py docs -t "My Project"` and open `site/index.html` in your browser.

## Features

- **Zero config** — point it at a folder and go
- **Auto navigation** — folder structure becomes the sidebar
- **Full-text search** — instant client-side search, no backend needed
- **Syntax highlighting** — fenced code blocks with Monokai theme
- **Table of contents** — auto-generated per page from headings
- **Admonitions** — `note`, `tip`, `warning`, `danger`, `info` blocks
- **Responsive** — works on mobile with a slide-out drawer
- **Prev / Next** — navigation links between pages in order
- **Copy button** — one click to copy any code block

## How it works

```
docs/
├── index.md          ← this page  (site root)
├── getting-started.md
├── configuration.md
└── reference/
    ├── index.md      ← section landing page
    └── api.md
```

Each `.md` file becomes an `.html` file at the same relative path.
A folder's `index.md` is its landing page.

## Installation

```bash
pip install -r requirements.txt
```

## Build

```bash
python build.py                       # docs/ → site/
python build.py path/to/docs          # custom docs dir
python build.py docs -o public        # custom output dir
python build.py docs -t "My Project"  # custom site title
```

Then open `site/index.html` — or serve it:

```bash
python -m http.server 8000 --directory site
```
