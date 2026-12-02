#!/usr/bin/env python3
"""Smoky Miso Brown-Butter Fried Rice — print the full recipe.

Entry for make.fun bounty "The Seriously Upgraded Fried Rice Recipe".
The recipe itself lives in RECIPE.md; this script prints it to the terminal.

Usage:
    python3 main.py                      print the whole recipe
    python3 main.py --section ingredients
                                          print the shopping list only
    python3 main.py --section method      print the cooking steps only
    python3 main.py --section variations  print the two variations only
    python3 main.py --section tips        print the three tips only
"""

import argparse
import pathlib
import re
import sys

SECTIONS = {
    "ingredients": "## Ingredients",
    "method": "## Method",
    "variations": "## Two variations",
    "tips": "## Three tips",
}


def split_sections(text):
    """Split the recipe markdown into (heading, body) pairs."""
    parts = re.split(r"(?m)^(## .+)$", text)
    sections = []
    title = parts[0]
    for i in range(1, len(parts), 2):
        heading = parts[i]
        body = parts[i + 1] if i + 1 < len(parts) else ""
        sections.append((heading, body))
    return title, sections


def main():
    parser = argparse.ArgumentParser(description="Print the fried rice recipe.")
    parser.add_argument(
        "--section",
        choices=["all", "ingredients", "method", "variations", "tips"],
        default="all",
        help="which part of the recipe to print (default: all)",
    )
    args = parser.parse_args()
    recipe_path = pathlib.Path(__file__).with_name("RECIPE.md")
    text = recipe_path.read_text(encoding="utf-8")
    if args.section == "all":
        print(text)
        return
    title, sections = split_sections(text)
    wanted = SECTIONS[args.section]
    for heading, body in sections:
        if heading.startswith(wanted):
            print(title + heading + body, end="")
            return
    print(f"section not found: {args.section}", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
