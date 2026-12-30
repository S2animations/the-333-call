"""Render the hall set still (1080x1920)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from hall import hall_background

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    content = hall_background(uid="hall")
    svg_path = os.path.join(HERE, "hall.svg")
    png_path = os.path.join(HERE, "hall.png")
    write_svg(svg_path, content)
    render_svg(svg_path, png_path)
    prev = os.path.join(HERE, "_preview")
    os.makedirs(prev, exist_ok=True)
    render_svg(svg_path, os.path.join(prev, "hall_half.png"), width=540)
    print("wrote", png_path)


if __name__ == "__main__":
    main()
