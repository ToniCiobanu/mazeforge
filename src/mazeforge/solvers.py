"""Pathfinding algorithms for solving a carved maze."""
from __future__ import annotations

import heapq
from collections import deque
from typing import Callable, Dict, List, Optional

from .grid import Cell, Grid

Solver = Callable[[Grid, Cell, Cell], Optional[List[Cell]]]

_REGISTRY: Dict[str, Solver] = {}


def register(name: str) -> Callable[[Solver], Solver]:
    def decorator(fn: Solver) -> Solver:
        _REGISTRY[name] = fn
        return fn

    return decorator


def available_solvers() -> list[str]:
    return sorted(_REGISTRY)


def solve(grid: Grid, start: Cell, goal: Cell, solver: str) -> Optional[List[Cell]]:
    try:
        fn = _REGISTRY[solver]
    except KeyError as exc:
        choices = ", ".join(available_solvers())
        raise ValueError(f"unknown solver '{solver}' (choices: {choices})") from exc
    return fn(grid, start, goal)


def _reconstruct(came_from: Dict[Cell, Cell], start: Cell, goal: Cell) -> List[Cell]:
    path = [goal]
    while path[-1] != start:
        path.append(came_from[path[-1]])
    path.reverse()
    return path


@register("bfs")
def breadth_first_search(grid: Grid, start: Cell, goal: Cell) -> Optional[List[Cell]]:
    if start == goal:
        return [start]

    frontier: deque[Cell] = deque([start])
    came_from: Dict[Cell, Cell] = {}
    seen = {start}

    while frontier:
        current = frontier.popleft()
        if current == goal:
            return _reconstruct(came_from, start, goal)
        for neighbor in grid.passable_neighbors(current):
            if neighbor not in seen:
                seen.add(neighbor)
                came_from[neighbor] = current
                frontier.append(neighbor)

    return None


def _manhattan(a: Cell, b: Cell) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


@register("astar")
def a_star(grid: Grid, start: Cell, goal: Cell) -> Optional[List[Cell]]:
    if start == goal:
        return [start]

    counter = 0  # tie-breaker so heap never compares Cell tuples directly
    open_heap = [(_manhattan(start, goal), counter, start)]
    came_from: Dict[Cell, Cell] = {}
    cost_so_far: Dict[Cell, int] = {start: 0}
    visited = set()

    while open_heap:
        _, _, current = heapq.heappop(open_heap)
        if current in visited:
            continue
        visited.add(current)
        if current == goal:
            return _reconstruct(came_from, start, goal)

        for neighbor in grid.passable_neighbors(current):
            new_cost = cost_so_far[current] + 1
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + _manhattan(neighbor, goal)
                counter += 1
                heapq.heappush(open_heap, (priority, counter, neighbor))
                came_from[neighbor] = current

    return None
