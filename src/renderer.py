import re
from pathlib import Path

import markdown
from markdown.extensions.toc import TocExtension


def render_page(md_file: Path) -> tuple[str, str, str, str]:
    """Return (html_content, title, toc_html, plain_text)."""
    source = md_file.read_text(encoding="utf-8")

    md = markdown.Markdown(
        extensions=[
            "fenced_code",
            "tables",
            "attr_list",
            "admonition",
            "codehilite",
            "smarty",
            "meta",
            TocExtension(permalink="¶", permalink_class="headerlink"),
        ],
        extension_configs={
            "codehilite": {
                "guess_lang": False,
                "use_pygments": True,
                "noclasses": False,
            }
        },
    )

    content = md.convert(source)

    # Title: prefer meta, then first H1, then filename
    title: str
    if hasattr(md, "Meta") and "title" in md.Meta:
        title = md.Meta["title"][0]
    else:
        m = re.search(r"^#\s+(.+)$", source, re.MULTILINE)
        title = m.group(1).strip() if m else _name_to_title(md_file.stem)

    toc: str = md.toc or ""  # type: ignore[attr-defined]
    plain_text = re.sub(r"<[^>]+>", " ", content)
    plain_text = re.sub(r"\s+", " ", plain_text).strip()

    return content, title, toc, plain_text


def _name_to_title(name: str) -> str:
    name = re.sub(r"^\d+[-_]", "", name)
    return name.replace("-", " ").replace("_", " ").title()
