"""Warm the Bowl First — a one-line recipe for the perfect bowl of ramen.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Blanch pork bones, simmer ginger 3h, kombu off-boil last 20 min; 2 tbsp shoyu tare + 1 tsp black garlic oil in a warmed bowl, 400ml broth, 120g noodles 90 sec, 6.5-min egg, chashu, scallion, nori."


def _output_dir():
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output", "./"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            if os.access(candidate, os.W_OK):
                return candidate
        except OSError:
            continue
    return "./"


def main():
    out = _output_dir()
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
