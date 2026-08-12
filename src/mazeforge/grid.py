"""Grid data structure for maze generation and solving.

A maze is modeled as a perfect-or-imperfect graph over a rectangular grid of
cells. Two adjacent cells are "linked" when the wall between them has been
carved away, i.e. you can walk between them.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterator, List, Set, Tuple

Cell = Tuple[int, int]  # (row, col)

# Direction vectors, kept in a stable order so rendering/tests are deterministic.
NORTH: Cell = (-1, 0)
SOUTH: Cell = (1, 0)
EAST: Cell = (0, 1)
WEST: Cell = (0, -1)
DIRECTIONS: Tuple[Cell, ...] = (NORTH, SOUTH, EAST, WEST)


@dataclass
class Grid:
    """A width x height grid of cells with mutable wall state.

    ``links`` maps each cell to the set of neighboring cells it is directly
    connected to (wall removed). Links are always kept symmetric.
    """

    width: int
    height: int
    links: Dict[Cell, Set[Cell]] = field(init=False)

    def __post_init__(self) -> None:
        if self.width < 1 or self.height < 1:
            raise ValueError("grid dimensions must be positive")
        self.links = {cell: set() for cell in self.cells()}

    def cells(self) -> Iterator[Cell]:
        for row in range(self.height):
            for col in range(self.width):
                yield (row, col)

    def in_bounds(self, cell: Cell) -> bool:
        row, col = cell
        return 0 <= row < self.height and 0 <= col < self.width

    def neighbors(self, cell: Cell) -> List[Cell]:
        """All in-bounds grid neighbors of ``cell``, regardless of walls."""
        row, col = cell
        result = []
        for drow, dcol in DIRECTIONS:
            neighbor = (row + drow, col + dcol)
            if self.in_bounds(neighbor):
                result.append(neighbor)
        return result

    def link(self, a: Cell, b: Cell) -> None:
        """Carve a passage between two adjacent cells (symmetric)."""
        self.links[a].add(b)
        self.links[b].add(a)

    def is_linked(self, a: Cell, b: Cell) -> bool:
        return b in self.links.get(a, ())

    def passable_neighbors(self, cell: Cell) -> Set[Cell]:
        """Neighbors reachable from ``cell`` (wall already carved)."""
        return self.links[cell]

    def passage_count(self) -> int:
        """Number of undirected passages carved so far."""
        return sum(len(neighbors) for neighbors in self.links.values()) // 2

    @property
    def start(self) -> Cell:
        return (0, 0)

    @property
    def goal(self) -> Cell:
        return (self.height - 1, self.width - 1)
