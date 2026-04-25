#!/usr/bin/env python3
"""
pydocs — turn a folder of Markdown files into a beautiful static site.

Usage:
    python build.py                              # docs/ → site/
    python build.py path/to/docs                 # custom docs dir
    python build.py docs -o public               # custom output dir
    python build.py docs -t "My Docs"            # custom site title
    python build.py docs -l logo.png             # logo beside title
    python build.py docs -l logo.png --logo-only # logo instead of title
"""

import argparse
import sys
from pathlib import Path

from src.builder import Builder


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build a static documentation site from Markdown files."
    )
    parser.add_argument(
        "docs",
        nargs="?",
        default="docs",
        metavar="DOCS_DIR",
        help="Directory containing .md files (default: docs)",
    )
    parser.add_argument(
        "-o", "--output",
        default="site",
        metavar="SITE_DIR",
        help="Output directory (default: site)",
    )
    parser.add_argument(
        "-t", "--title",
        default="Documentation",
        metavar="TITLE",
        help="Site title shown in the header",
    )
    parser.add_argument(
        "-l", "--logo",
        default=None,
        metavar="IMAGE",
        help="Path to a logo image (PNG/SVG/…) shown in the header",
    )
    parser.add_argument(
        "--logo-only",
        action="store_true",
        help="Show only the logo in the header, hide the title text",
    )
    args = parser.parse_args()

    docs_dir = Path(args.docs)
    site_dir = Path(args.output)

    if not docs_dir.exists():
        print(f"Error: docs directory '{docs_dir}' does not exist.", file=sys.stderr)
        sys.exit(1)

    logo_path = Path(args.logo) if args.logo else None
    if logo_path and not logo_path.exists():
        print(f"Error: logo file '{logo_path}' does not exist.", file=sys.stderr)
        sys.exit(1)

    print(f"Building '{args.title}' from '{docs_dir}' -> '{site_dir}'\n")
    Builder(docs_dir, site_dir, args.title, logo_path, args.logo_only).build()


if __name__ == "__main__":
    main()
