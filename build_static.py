#!/usr/bin/env python3
"""Builds the SVGs that don't depend on live GitHub data: project cards,
toolbox panel, section labels and link pills. Edit design/content.py, then run
`python build_static.py`. The hero (live stats) is built by main.py."""
import os

from design import content as K
from design import midnight as M


def write(path, svg):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"{path}  {len(svg)//1024} KB")


def main():
    for i, p in enumerate(K.PROJECTS):
        write(f"assets/cards/{p['slug']}.svg", M.card(p, "left" if i % 2 == 0 else "right"))
    write("assets/stack.svg", M.stack(K.STACK, K.LANGUAGES))
    for key, (en, pt) in K.LABELS.items():
        write(f"assets/labels/{key}.svg", M.label(en, pt))
    for slug, text, _ in K.LINKS:
        write(f"assets/links/{slug}.svg", M.link_pill(text))


if __name__ == "__main__":
    main()
