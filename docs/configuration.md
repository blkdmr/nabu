# Configuration

pydocs is designed to need zero config files. Everything is controlled by CLI flags.

## CLI reference

```
python build.py [DOCS_DIR] [options]
```

| Argument / Flag       | Default         | Description                        |
|-----------------------|-----------------|------------------------------------|
| `DOCS_DIR` (positional) | `docs`        | Folder containing your `.md` files |
| `-o`, `--output`      | `site`          | Output directory for the site      |
| `-t`, `--title`       | `Documentation` | Site title shown in the header     |

### Examples

```bash
# Minimal — reads docs/, writes site/
python build.py

# Custom title
python build.py -t "Acme Corp Docs"

# Custom input and output
python build.py content -o public -t "My Blog"
```

## Folder naming

Folder names become section headings in the sidebar. pydocs automatically converts
hyphens and underscores to spaces and title-cases the result:

| Folder name      | Sidebar heading |
|------------------|-----------------|
| `getting-started`| Getting Started |
| `api_reference`  | Api Reference   |
| `v2`             | V2              |

### Ordering pages

Prefix file and folder names with numbers to control sort order:

```
docs/
├── index.md
├── 01-getting-started.md   → "Getting Started"
├── 02-configuration.md     → "Configuration"
└── 03-reference/
    ├── index.md
    └── api.md
```

The numeric prefix is stripped from the displayed title automatically.

## Front matter

You can set a custom page title using YAML front matter:

```md
---
title: My Custom Page Title
---

# The heading here is ignored for the title
```

!!! warning "Front matter position"
    Front matter must appear at the very top of the file, before any other content.

## Navigation order

The sidebar is built from the file system:

1. `index.md` at the root is always first (Home)
2. Other files and folders are sorted alphabetically (or by numeric prefix)
3. Each sub-folder becomes a collapsible section
4. A folder's `index.md` is the section's landing page link

## Search index

pydocs writes a `search-index.json` to the site root containing the title, URL, and
a text excerpt for every page. The search is fully client-side — no server or API needed.
