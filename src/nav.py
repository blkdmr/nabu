from __future__ import annotations
import re
from pathlib import Path
from typing import Optional


class NavItem:
    def __init__(
        self,
        title: str,
        url: Optional[str] = None,
        children: Optional[list[NavItem]] = None,
        is_section: bool = False,
    ):
        self.title = title
        self.url = url
        self.children = children or []
        self.is_section = is_section


def _title_from_file(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        if m:
            return m.group(1).strip()
    except OSError:
        pass
    return _name_to_title(path.stem)


def _name_to_title(name: str) -> str:
    # Strip leading order prefix like "01-" or "1_"
    name = re.sub(r"^\d+[-_]", "", name)
    return name.replace("-", " ").replace("_", " ").title()


def _md_to_url(rel: Path) -> str:
    if rel.name == "index.md":
        parent = rel.parent
        base = "" if str(parent) == "." else str(parent).replace("\\", "/") + "/"
        return "/" + base + "index.html"
    return "/" + str(rel.with_suffix(".html")).replace("\\", "/")


def _sort_key(entry: Path) -> tuple:
    # Directories after files at root level, but keep index first
    name = entry.name
    is_index = name == "index.md"
    m = re.match(r"^(\d+)", name)
    order = int(m.group(1)) if m else 9999
    return (entry.is_dir(), not is_index, order, name.lower())


def _build_recursive(directory: Path, docs_dir: Path) -> list[NavItem]:
    items: list[NavItem] = []
    entries = sorted(directory.iterdir(), key=_sort_key)

    for entry in entries:
        if entry.name.startswith(".") or entry.name.startswith("_"):
            continue

        if entry.is_dir():
            section_title = _name_to_title(entry.name)
            section_url = None
            index = entry / "index.md"
            if index.exists():
                section_url = _md_to_url(index.relative_to(docs_dir))
                section_title = _title_from_file(index)
            children = _build_recursive(entry, docs_dir)
            items.append(NavItem(section_title, section_url, children, is_section=True))

        elif entry.suffix == ".md" and entry.name != "index.md":
            rel = entry.relative_to(docs_dir)
            items.append(NavItem(_title_from_file(entry), _md_to_url(rel)))

        elif entry.name == "index.md" and entry.parent == docs_dir:
            rel = entry.relative_to(docs_dir)
            items.insert(0, NavItem(_title_from_file(entry), _md_to_url(rel)))

    return items


def build_nav(docs_dir: Path) -> list[NavItem]:
    return _build_recursive(docs_dir, docs_dir)


def flatten_nav(nav: list[NavItem]) -> list[dict]:
    """Return ordered list of {title, url} for all leaf pages."""
    pages: list[dict] = []
    for item in nav:
        if item.url and not item.is_section:
            pages.append({"title": item.title, "url": item.url})
        if item.is_section:
            if item.url:
                pages.append({"title": item.title, "url": item.url})
            pages.extend(flatten_nav(item.children))
        elif item.children:
            pages.extend(flatten_nav(item.children))
    return pages
