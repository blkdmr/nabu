# API Reference

## `Builder`

```python
class Builder:
    def __init__(
        self,
        docs_dir: Path,
        site_dir: Path,
        title: str = "Documentation",
    ): ...
```

The top-level build orchestrator.

### `Builder.build()`

Runs the full build pipeline: cleans output, copies assets, renders all pages, writes the search index.

```python
from pathlib import Path
from src.builder import Builder

Builder(Path("docs"), Path("site"), title="My Docs").build()
```

---

## `NavItem`

```python
@dataclass
class NavItem:
    title: str
    url: str | None          # None for sections with no index.md
    children: list[NavItem]
    is_section: bool
```

Represents one node in the sidebar navigation tree.

---

## `build_nav(docs_dir)`

```python
def build_nav(docs_dir: Path) -> list[NavItem]: ...
```

Walks `docs_dir` recursively and returns the root navigation list. Files are sorted
alphabetically; numeric prefixes (`01-`) control order and are stripped from titles.

---

## `flatten_nav(nav)`

```python
def flatten_nav(nav: list[NavItem]) -> list[dict]: ...
```

Returns a flat, depth-first ordered list of `{"title": str, "url": str}` dicts —
used to compute previous / next page links.

---

## `render_page(md_file)`

```python
def render_page(md_file: Path) -> tuple[str, str, str, str]: ...
```

Converts one Markdown file to HTML.

**Returns** `(html_content, title, toc_html, plain_text)`:

| Return value   | Type  | Description                                  |
|----------------|-------|----------------------------------------------|
| `html_content` | `str` | Full HTML body of the page                   |
| `title`        | `str` | Page title (from front matter, H1, or name)  |
| `toc_html`     | `str` | HTML `<div class="toc">…</div>` or `""`      |
| `plain_text`   | `str` | Stripped text for the search index           |

### Markdown extensions enabled

| Extension     | What it adds                                      |
|---------------|---------------------------------------------------|
| `fenced_code` | ` ``` `lang code blocks                           |
| `tables`      | GFM-style pipe tables                             |
| `admonition`  | `!!! note` / `!!! warning` etc.                  |
| `codehilite`  | Pygments syntax highlighting                      |
| `toc`         | Auto TOC + `¶` anchor links on headings           |
| `attr_list`   | `{.class #id}` attributes on any element         |
| `smarty`      | Smart quotes and dashes                           |
| `meta`        | YAML-style `---` front matter                     |

!!! note "Pygments style"
    The Monokai colour scheme is appended to `site/static/style.css` at build time.
    To change it, edit `Builder._append_pygments_css()` in `src/builder.py` and pass
    a different style name to `HtmlFormatter(style="...")`.
