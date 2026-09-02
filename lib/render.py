#!/usr/bin/env python3
"""
Markdown-to-ANSI renderer for ask, built on Rich.

Reads markdown from stdin and prints ANSI-styled terminal output.
Called by `ask` as: MD_WIDTH="$width" python3 lib/render.py

Width comes from the MD_WIDTH environment variable (default 76, min 50).
"""

import os
import sys

from rich.console import Console
from rich.markdown import Markdown
from rich.theme import Theme

WIDTH = max(50, int(os.environ.get("MD_WIDTH", "76")))

# Cyan accent matches ui.sh's ACCENT, so rendered markdown fits the
# box-drawing frame ask prints around it.
THEME = Theme(
    {
        "markdown.h1": "bold cyan underline",
        "markdown.h2": "bold cyan",
        "markdown.h3": "bold cyan",
        "markdown.h4": "bold cyan",
        "markdown.h5": "bold cyan",
        "markdown.h6": "dim cyan",
        "markdown.block_quote": "cyan",
        "markdown.item.bullet": "bold cyan",
        "markdown.item.number": "cyan",
        "markdown.hr": "dim",
        "markdown.link": "dim cyan",
        "markdown.link_url": "underline cyan",
        "markdown.code": "bold cyan",
        "markdown.code_block": "cyan",
        "markdown.table.border": "cyan",
        "markdown.table.header": "bold cyan",
    }
)


def main() -> None:
    text = sys.stdin.read()
    console = Console(
        width=WIDTH,
        theme=THEME,
        force_terminal=True,
        color_system="standard",
        highlight=False,
    )
    console.print(Markdown(text, code_theme="monokai"))


if __name__ == "__main__":
    main()