"""Turn a letter grid with color sets into PNG avatars and a preview sheet.

Usage: python pixels.py DESIGN.json OUTPUT_FOLDER [--size 1024]
"""
import argparse
import json
import re
import struct
import sys
import zlib
from pathlib import Path

WHITE = (255, 255, 255)
BIG, SMALL, PAD = 320, 48, 24


class Stop(Exception):
    pass


def color(text):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(text)):
        raise Stop(f"'{text}' isn't a color like #5CC2B2")
    return tuple(int(text[i:i + 2], 16) for i in (1, 3, 5))


def load(path):
    design = json.loads(Path(path).read_text(encoding="utf-8"))
    grid, palettes = design.get("grid"), design.get("palettes")
    if not grid or not palettes:
        raise Stop("The design needs a grid and at least one palette.")
    for number, row in enumerate(grid, 1):
        if len(row) != len(grid):
            raise Stop(f"Row {number} has {len(row)} squares, but there are {len(grid)} rows. The grid must be square.")
    letters, ready = set("".join(grid)), {}
    for name, colors in palettes.items():
        if not re.fullmatch(r"[\w -]+", name):
            raise Stop(f"Palette name '{name}' can only have letters, numbers, spaces and dashes.")
        if letters - set(colors):
            raise Stop(f"Palette '{name}' has no color for: {' '.join(sorted(letters - set(colors)))}")
        ready[name] = {letter: color(colors[letter]) for letter in letters}
    return grid, ready


def png(path, rows):
    """rows: a list of bytes, three per pixel."""
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    head = struct.pack(">IIBBBBB", len(rows[0]) // 3, len(rows), 8, 2, 0, 0, 0)
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head)
                           + chunk(b"IDAT", zlib.compress(b"".join(b"\0" + r for r in rows), 9)) + chunk(b"IEND", b""))


def full(grid, colors, size):
    square = max(1, round(size / len(grid)))
    rows = []
    for line in grid:
        rows += [b"".join(bytes(colors[letter]) * square for letter in line)] * square
    return rows


def circle(grid, colors, size, detail=4):
    """The design cut to a circle on white, averaged so it looks the way a site shrinks it."""
    n, fine, rows = len(grid), size * detail, []
    middle = fine / 2
    for y in range(size):
        row = []
        for x in range(size):
            total = [0, 0, 0]
            for dy in range(detail):
                for dx in range(detail):
                    fx, fy = x * detail + dx, y * detail + dy
                    inside = (fx + .5 - middle) ** 2 + (fy + .5 - middle) ** 2 <= middle ** 2
                    spot = colors[grid[fy * n // fine][fx * n // fine]] if inside else WHITE
                    total = [a + b for a, b in zip(total, spot)]
            row.append(tuple(round(v / detail ** 2) for v in total))
        rows.append(row)
    return rows


def sheet(grid, palettes, across=3):
    names = list(palettes)
    columns = min(across, len(names))
    cell_w, cell_h = BIG + 2 * PAD, BIG + SMALL + 3 * PAD
    lines = -(-len(names) // columns)
    canvas = [[WHITE] * (cell_w * columns) for _ in range(cell_h * lines)]
    for index, name in enumerate(names):
        left, top = index % columns * cell_w + PAD, index // columns * cell_h + PAD
        for size, x, y in ((BIG, left, top), (SMALL, left + (BIG - SMALL) // 2, top + BIG + PAD)):
            for offset, row in enumerate(circle(grid, palettes[name], size, 2 if size == BIG else 4)):
                canvas[y + offset][x:x + size] = row
    return [b"".join(map(bytes, row)) for row in canvas]


def cut_off(grid):
    """How many drawn squares would be cut, even partly, by a round frame."""
    n, background = len(grid), grid[0][0]
    def far(i):  # distance from the middle to the outer edge of a square
        return max(abs(i - n / 2), abs(i + 1 - n / 2))
    return sum(letter != background and far(x) ** 2 + far(y) ** 2 > (n / 2) ** 2
               for y, row in enumerate(grid) for x, letter in enumerate(row))


def main(argv=None):
    ask = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ask.add_argument("design")
    ask.add_argument("folder")
    ask.add_argument("--size", type=int, default=1024)
    args = ask.parse_args(argv)
    try:
        grid, palettes = load(args.design)
        folder = Path(args.folder)
        folder.mkdir(parents=True, exist_ok=True)
        for name, colors in palettes.items():
            png(folder / f"{name}.png", full(grid, colors, args.size))
            print(folder / f"{name}.png")
        png(folder / "sheet.png", sheet(grid, palettes))
        print(folder / "sheet.png", "- left to right, top to bottom:", ", ".join(palettes))
        if cut_off(grid):
            print(f"Warning: {cut_off(grid)} squares would be cut off in a round frame.")
    except (Stop, OSError, ValueError) as problem:
        print(f"Stopped: {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
