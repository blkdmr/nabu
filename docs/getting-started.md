# Getting Started

This guide walks you through writing your first documentation site with pydocs.

## 1. Install dependencies

```bash
pip install -r requirements.txt
```

The only runtime dependencies are:

| Package    | Purpose                          |
|------------|----------------------------------|
| `markdown` | Parse Markdown to HTML           |
| `Jinja2`   | HTML templating                  |
| `Pygments` | Syntax highlighting in code blocks |

## 2. Create your docs folder

Create a `docs/` directory (or any name you like) and add Markdown files:

```
docs/
├── index.md         ← home page
├── guide.md
└── api/
    ├── index.md     ← /api/ landing page
    └── endpoints.md
```

!!! tip "Home page"
    The file named `index.md` at the root of your docs folder becomes the site home page (`/index.html`).

## 3. Write Markdown

pydocs supports all standard Markdown plus several extensions:

### Fenced code blocks

````md
```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```
````

Renders as:

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

### Tables

```md
| Column A | Column B |
|----------|----------|
| value 1  | value 2  |
```

### Admonitions

```md
!!! note "Optional title"
    This is a note.

!!! warning
    Something to be careful about.

!!! tip
    A helpful hint.
```

Supported types: `note`, `info`, `tip`, `warning`, `danger`, `success`.

## 4. Build the site

```bash
python build.py docs -t "My Project"
```

Output goes to `site/` by default. Open `site/index.html` in any browser.

## 5. Serve locally

```bash
python -m http.server 8000 --directory site
# open http://localhost:8000
```

## 6. Deploy

The `site/` directory is entirely static — upload it anywhere:

- **GitHub Pages** — push to `gh-pages` branch or configure Pages from `site/`
- **Netlify / Vercel** — drag-and-drop or connect your repo
- **Any web server** — copy files to your server's web root

!!! info "No server required"
    Every feature (search, navigation, highlighting) works without a web server.
    You can open `site/index.html` directly from disk.
