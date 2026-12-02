#!/usr/bin/env python3
"""Smoky Miso Brown-Butter Fried Rice — print the full recipe.

Entry for make.fun bounty "The Seriously Upgraded Fried Rice Recipe".
The recipe itself lives in RECIPE.md; this script prints it to the terminal.
"""

import pathlib


def main():
    recipe_path = pathlib.Path(__file__).with_name("RECIPE.md")
    print(recipe_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
