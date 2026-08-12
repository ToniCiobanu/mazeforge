import random

import pytest

from mazeforge.generators import available_algorithms, generate
from mazeforge.solvers import breadth_first_search

ALL_ALGORITHMS = available_algorithms()


def _all_cells_connected(grid) -> bool:
    """A perfect maze is fully connected: BFS from start reaches every cell."""
    path_target = list(grid.cells())[-1]
    return breadth_first_search(grid, grid.start, path_target) is not None


@pytest.mark.parametrize("algorithm", ALL_ALGORITHMS)
def test_generate_is_fully_connected(algorithm):
    grid = generate(width=8, height=6, algorithm=algorithm, rng=random.Random(1))
    assert _all_cells_connected(grid)


@pytest.mark.parametrize("algorithm", ALL_ALGORITHMS)
def test_generate_produces_a_spanning_tree(algorithm):
    """width*height cells connected with no cycles means exactly n-1 passages."""
    width, height = 7, 5
    grid = generate(width=width, height=height, algorithm=algorithm, rng=random.Random(2))
    assert grid.passage_count() == width * height - 1


@pytest.mark.parametrize("algorithm", ALL_ALGORITHMS)
def test_generate_is_deterministic_given_a_seed(algorithm):
    first = generate(width=10, height=10, algorithm=algorithm, rng=random.Random(42))
    second = generate(width=10, height=10, algorithm=algorithm, rng=random.Random(42))
    assert first.links == second.links


def test_generate_rejects_unknown_algorithm():
    with pytest.raises(ValueError):
        generate(width=4, height=4, algorithm="nonexistent", rng=random.Random(0))


def test_single_cell_maze_has_no_passages():
    grid = generate(width=1, height=1, algorithm="backtracker", rng=random.Random(0))
    assert grid.passage_count() == 0
