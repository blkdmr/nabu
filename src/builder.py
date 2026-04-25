from __future__ import annotations

import json
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from pygments.formatters import HtmlFormatter

from .nav import build_nav, flatten_nav
from .renderer import render_page


class Builder:
    def __init__(
        self,
        docs_dir: Path,
        site_dir: Path,
        title: str = "Documentation",
        logo: Path | None = None,
        logo_only: bool = False,
    ):
        self.docs_dir = docs_dir
        self.site_dir = site_dir
        self.title = title
        self.logo = logo
        self.logo_only = logo_only
        self.src_dir = Path(__file__).parent
        self.env = Environment(
            loader=FileSystemLoader(str(self.src_dir / "templates")),
            autoescape=False,
            keep_trailing_newline=True,
        )

    def build(self) -> None:
        if self.site_dir.exists():
            shutil.rmtree(self.site_dir)
        self.site_dir.mkdir(parents=True)

        # Copy static assets and append Pygments CSS
        shutil.copytree(self.src_dir / "static", self.site_dir / "static")
        self._append_pygments_css()

        # Copy logo into site/static/ if provided
        logo_filename: str | None = None
        if self.logo:
            dest = self.site_dir / "static" / self.logo.name
            shutil.copy2(self.logo, dest)
            logo_filename = self.logo.name
            print(f"  Logo: static/{logo_filename}")

        nav = build_nav(self.docs_dir)
        flat_pages = flatten_nav(nav)

        # Copy all non-markdown files (images, PDFs, etc.) preserving structure
        n_assets = self._copy_assets()

        md_files = sorted(self.docs_dir.rglob("*.md"))
        search_index: list[dict] = []

        for md_file in md_files:
            self._render_file(md_file, nav, flat_pages, search_index, logo_filename)

        (self.site_dir / "search-index.json").write_text(
            json.dumps(search_index, ensure_ascii=False), encoding="utf-8"
        )
        print(f"\nDone — {len(search_index)} page(s), {n_assets} asset(s) written to '{self.site_dir}'")

    def _render_file(
        self,
        md_file: Path,
        nav: list,
        flat_pages: list[dict],
        search_index: list[dict],
        logo_filename: str | None = None,
    ) -> None:
        rel = md_file.relative_to(self.docs_dir)

        if rel.name == "index.md":
            out_rel = rel.parent / "index.html"
        else:
            out_rel = rel.with_suffix(".html")

        out_path = self.site_dir / out_rel
        out_path.parent.mkdir(parents=True, exist_ok=True)

        current_url = "/" + str(out_rel).replace("\\", "/")
        depth = len(out_rel.parts) - 1
        base_url = "../" * depth

        content, title, toc, plain_text = render_page(md_file)

        idx = next((i for i, p in enumerate(flat_pages) if p["url"] == current_url), None)
        prev_page = flat_pages[idx - 1] if idx and idx > 0 else None
        next_page = flat_pages[idx + 1] if idx is not None and idx < len(flat_pages) - 1 else None

        template = self.env.get_template("base.html")
        html = template.render(
            content=content,
            title=title,
            site_title=self.title,
            nav=nav,
            toc=toc,
            current_url=current_url,
            base_url=base_url,
            prev_page=prev_page,
            next_page=next_page,
            logo_filename=logo_filename,
            logo_only=self.logo_only,
        )

        out_path.write_text(html, encoding="utf-8")
        search_index.append({"title": title, "url": current_url, "text": plain_text[:800]})
        print(f"  {out_rel}")

    def _copy_assets(self) -> int:
        """Copy every non-.md file from docs/ into site/, preserving paths."""
        count = 0
        for src in self.docs_dir.rglob("*"):
            if src.is_dir() or src.suffix.lower() == ".md":
                continue
            rel = src.relative_to(self.docs_dir)
            dst = self.site_dir / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            print(f"  {rel}")
            count += 1
        return count

    def _append_pygments_css(self) -> None:
        try:
            formatter = HtmlFormatter(style="monokai")
        except Exception:
            formatter = HtmlFormatter()
        css = formatter.get_style_defs(".codehilite")
        style_path = self.site_dir / "static" / "style.css"
        with open(style_path, "a", encoding="utf-8") as f:
            f.write("\n/* Pygments */\n")
            f.write(css)
            f.write("\n")
