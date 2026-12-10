"""Serve the donut recipe for the make.fun Donut Duel bounty.

The recipe is written in entry.txt next to this file: dough with exact
amounts, a timed method, and a glaze. This script copies the whole
recipe unchanged to the grader's output directory, after confirming the
glaze section is there — a donut entry without its glaze is incomplete.
"""

import os

FILENAME = "entry.txt"


def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, FILENAME), encoding="utf-8") as source:
        recipe = source.read().strip()
    if not recipe:
        raise SystemExit("entry.txt is empty; no recipe to serve")
    if "Glaze:" not in recipe:
        raise SystemExit("recipe is missing its glaze section")
    if "175°C" not in recipe:
        raise SystemExit("recipe names no frying temperature")
    out_folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_folder, exist_ok=True)
    with open(os.path.join(out_folder, FILENAME), "w", encoding="utf-8") as dest:
        dest.write(recipe + "\n")


if __name__ == "__main__":
    main()
