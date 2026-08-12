"""Render a maze (and optionally a solution path) as text.

The grid is drawn on a canvas twice its size plus one, so each cell gets a
center character and walls get the space between cells:

    +---+---+
    |     path|
    +---+ ...
"""
from __future__ import annotations

from typing import Iterable, List, Optional, Sequence

from .grid import Cell, Grid

_RESET = "\033[0m"
_GREEN = "\033[32m"
_BOLD_GREEN = "\033[1;32m"


def render(
    grid: Grid,
    path: Optional[Sequence[Cell]] = None,
    color: bool = True,
) -> str:
    """Render ``grid`` as a multi-line string.

    If ``path`` is given, those cells are marked; the start and end of the
    path are marked distinctly. ``color`` toggles ANSI coloring of the path.
    """
    path_cells = set(path or ())
    endpoints = {path[0], path[-1]} if path else set()

    canvas_width = grid.width * 4 + 1
    canvas_height = grid.height * 2 + 1
    canvas: List[List[str]] = [[" "] * canvas_width for _ in range(canvas_height)]

    # Draw corners and horizontal/vertical wall segments.
    for row in range(grid.height + 1):
        for col in range(grid.width + 1):
            canvas[row * 2][col * 4] = "+"

    for row in range(grid.height):
        for col in range(grid.width):
            cell = (row, col)
            cy, cx = row * 2 + 1, col * 4 + 2

            south = (row + 1, col)
            if not grid.in_bounds(south) or not grid.is_linked(cell, south):
                for dx in range(-1, 2):
                    canvas[cy + 1][cx + dx] = "-"

            east = (row, col + 1)
            if not grid.in_bounds(east) or not grid.is_linked(cell, east):
                canvas[cy][cx + 2] = "|"

            north = (row - 1, col)
            if not grid.in_bounds(north) or not grid.is_linked(cell, north):
                for dx in range(-1, 2):
                    canvas[cy - 1][cx + dx] = "-"

            west = (row, col - 1)
            if not grid.in_bounds(west) or not grid.is_linked(cell, west):
                canvas[cy][cx - 2] = "|"

            if cell in endpoints:
                mark = "S" if cell == grid.start else "G"
                canvas[cy][cx] = _colorize(mark, _BOLD_GREEN, color)
            elif cell in path_cells:
                canvas[cy][cx] = _colorize(".", _GREEN, color)

    return "\n".join("".join(row) for row in canvas)


def _colorize(text: str, code: str, enabled: bool) -> str:
    if not enabled:
        return text
    return f"{code}{text}{_RESET}"
