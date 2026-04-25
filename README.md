# Nabu

A lightweight Python tool that turns a folder of Markdown files into a beautiful, fully static documentation website — no frameworks, no config files, no server required.

> Named after the Mesopotamian god of writing and knowledge.

## Features

- Auto-generates sidebar navigation from your folder structure
- Collapsible sections, active-page highlighting, prev/next links
- Per-page table of contents with scroll-spy
- Syntax-highlighted code blocks (Monokai theme) with a copy button
- Admonition blocks (`note`, `tip`, `warning`, `danger`, `info`)
- Logo support — image beside or in place of the site title
- Images and other assets copied automatically to the output
- Fully responsive — mobile-friendly slide-out drawer
- Pure static output — host anywhere, open from disk

## Installation

**Requires Python 3.10+**

```bash
pip install -r requirements.txt
```

Dependencies: `markdown`, `Jinja2`, `Pygments` — nothing else.

## Usage

```bash
python build.py [DOCS_DIR] [options]
```

| Argument / Flag | Default | Description |
|---|---|---|
| `DOCS_DIR` | `docs` | Folder containing your `.md` files |
| `-o`, `--output` | `site` | Output directory |
| `-t`, `--title` | `Documentation` | Site title shown in the header |
| `-l`, `--logo` | — | Path to a logo image (PNG, SVG, …) |
| `--logo-only` | — | Show only the logo, hide the title text |

### Examples

```bash
# Quickstart — reads docs/, writes site/
python build.py

# Custom title
python build.py -t "Nabu Docs"

# Custom input and output directories
python build.py content -o public -t "My Project"

# With a logo beside the title
python build.py -t "My Project" -l logo.png

# Logo only, no title text
python build.py -l logo.svg --logo-only
```

Then open `site/index.html` in any browser, or serve it locally:

```bash
python -m http.server 8000 --directory site
# → http://localhost:8000
```

## Folder structure

Nabu mirrors your `docs/` layout into `site/`:

```
docs/
├── index.md          →  site/index.html        (home page)
├── guide.md          →  site/guide.html
└── reference/
    ├── index.md      →  site/reference/index.html
    └── api.md        →  site/reference/api.html
```

- Name the root file `index.md` — it becomes the site home page.
- Any subfolder becomes a collapsible section in the sidebar. Give it an `index.md` to make the section title a clickable link.
- Prefix files or folders with numbers (`01-intro.md`) to control sort order — the prefix is stripped from the displayed title.

## Images and assets

Place images (or any other files) anywhere inside `docs/`. Nabu copies them to the same relative path in `site/`, so standard Markdown syntax works out of the box:

```
docs/
├── guide.md          ← ![screenshot](img/shot.png)
└── img/
    └── shot.png      →  site/img/shot.png  ✓
```

## Writing content

Nabu supports standard Markdown plus several extensions.

### Code blocks

````md
```python
def hello(name: str) -> str:
    return f"Hello, {name}!"
```
````

### Tables

```md
| Column A | Column B |
|----------|----------|
| foo      | bar      |
```

### Admonitions

```md
!!! note
    A general note.

!!! tip "Pro tip"
    A helpful hint with a custom title.

!!! warning
    Something to watch out for.

!!! danger
    A critical warning.
```

### Front matter

Set a custom page title at the top of any file:

```md
---
title: My Custom Title
---
```

## Deployment

The `site/` output is entirely static. Copy it to any host:

- **GitHub Pages** — push `site/` to the `gh-pages` branch, or configure Pages to build from it.
- **Netlify / Vercel** — drag-and-drop the folder, or connect your repo and set the publish directory to `site`.
- **Any web server** — copy the files to your server's web root.
