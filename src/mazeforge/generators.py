"""Maze generation algorithms.

Both algorithms produce a "perfect maze": a spanning tree over the grid's
cells, meaning every cell is reachable and there is exactly one simple path
between any two cells. That invariant is what makes the solvers testable.
"""
from __future__ import annotations

import random
from typing import Callable, Dict

from .grid import Grid

Algorithm = Callable[[int, int, random.Random], Grid]

_REGISTRY: Dict[str, Algorithm] = {}


def register(name: str) -> Callable[[Algorithm], Algorithm]:
    def decorator(fn: Algorithm) -> Algorithm:
        _REGISTRY[name] = fn
        return fn

    return decorator


def available_algorithms() -> list[str]:
    return sorted(_REGISTRY)


def generate(width: int, height: int, algorithm: str, rng: random.Random) -> Grid:
    try:
        fn = _REGISTRY[algorithm]
    except KeyError as exc:
        choices = ", ".join(available_algorithms())
        raise ValueError(f"unknown algorithm '{algorithm}' (choices: {choices})") from exc
    return fn(width, height, rng)


@register("backtracker")
def recursive_backtracker(width: int, height: int, rng: random.Random) -> Grid:
    """Randomized depth-first carve. Produces long, winding corridors."""
    grid = Grid(width, height)
    start = grid.start
    stack = [start]
    visited = {start}

    while stack:
        current = stack[-1]
        unvisited = [n for n in grid.neighbors(current) if n not in visited]
        if not unvisited:
            stack.pop()
            continue
        next_cell = rng.choice(unvisited)
        grid.link(current, next_cell)
        visited.add(next_cell)
        stack.append(next_cell)

    return grid


@register("prims")
def randomized_prims(width: int, height: int, rng: random.Random) -> Grid:
    """Randomized Prim's algorithm. Produces shorter, more uniform branches."""
    grid = Grid(width, height)
    start = grid.start
    in_maze = {start}
    frontier = [(start, n) for n in grid.neighbors(start)]

    while frontier:
        index = rng.randrange(len(frontier))
        frm, to = frontier.pop(index)
        if to in in_maze:
            continue
        grid.link(frm, to)
        in_maze.add(to)
        for neighbor in grid.neighbors(to):
            if neighbor not in in_maze:
                frontier.append((to, neighbor))

    return grid
