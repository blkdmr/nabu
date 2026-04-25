# Reference

This section covers the internals of pydocs for those who want to extend or embed it.

## Modules

| Module | Responsibility |
|--------|---------------|
| `src/builder.py` | Orchestrates the full build pipeline |
| `src/nav.py` | Builds the navigation tree from the file system |
| `src/renderer.py` | Converts individual `.md` files to HTML |
| `src/templates/base.html` | Jinja2 template for every page |
| `src/static/style.css` | All styles (+ Pygments CSS appended at build time) |
| `src/static/app.js` | Search, sidebar toggle, TOC scroll, copy-code |

## Build pipeline

```
docs/ (input)
  │
  ├─▶ nav.build_nav()         builds NavItem tree
  ├─▶ nav.flatten_nav()       ordered list for prev/next
  │
  ├─▶ for each .md file:
  │     renderer.render_page()   markdown → HTML + TOC + plain text
  │     Jinja2 template.render() wraps content in page shell
  │     writes .html file
  │
  ├─▶ copies src/static/ → site/static/
  ├─▶ appends Pygments CSS to site/static/style.css
  └─▶ writes site/search-index.json

site/ (output)
```

## Extending pydocs

Because `Builder`, `NavItem`, and `render_page` are plain Python classes and functions,
you can import and compose them however you like:

```python
from pathlib import Path
from src.builder import Builder

Builder(
    docs_dir=Path("my-docs"),
    site_dir=Path("dist"),
    title="My Custom Site",
).build()
```

See [API reference](api.md) for the full public interface.
