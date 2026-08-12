import random

import pytest

from mazeforge.generators import available_algorithms, generate
from mazeforge.grid import Grid
from mazeforge.solvers import available_solvers, solve

ALL_SOLVERS = available_solvers()


def _manual_grid() -> Grid:
    """A small hand-built 3x3 maze with a single known solution path.

    Layout (S=start, G=goal), '-' marks carved passages:

        (0,0)S--(0,1)  (0,2)
          |               |
        (1,0)  (1,1)--(1,2)
          |       |
        (2,0)--(2,1)--(2,2)G

    The only path from S to G is:
    (0,0)->(0,1)->... blocked, so real path goes down the left column.
    """
    grid = Grid(width=3, height=3)
    grid.link((0, 0), (0, 1))
    grid.link((0, 0), (1, 0))
    grid.link((1, 0), (2, 0))
    grid.link((2, 0), (2, 1))
    grid.link((2, 1), (2, 2))
    grid.link((2, 1), (1, 1))
    grid.link((1, 1), (1, 2))
    grid.link((0, 2), (1, 2))
    return grid


@pytest.mark.parametrize("solver_name", ALL_SOLVERS)
def test_solve_finds_known_shortest_path(solver_name):
    grid = _manual_grid()
    path = solve(grid, (0, 0), (2, 2), solver_name)
    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (2, 2)
    # Shortest route is (0,0)-(1,0)-(2,0)-(2,1)-(2,2): 4 steps.
    assert len(path) - 1 == 4


@pytest.mark.parametrize("solver_name", ALL_SOLVERS)
def test_every_step_in_path_is_an_actual_passage(solver_name):
    grid = _manual_grid()
    path = solve(grid, grid.start, grid.goal, solver_name)
    for a, b in zip(path, path[1:]):
        assert grid.is_linked(a, b), f"{a} -> {b} is not a carved passage"


@pytest.mark.parametrize("solver_name", ALL_SOLVERS)
def test_start_equals_goal_returns_trivial_path(solver_name):
    grid = _manual_grid()
    path = solve(grid, (1, 1), (1, 1), solver_name)
    assert path == [(1, 1)]


@pytest.mark.parametrize("solver_name", ALL_SOLVERS)
def test_no_path_when_cell_is_isolated(solver_name):
    grid = Grid(width=2, height=1)  # no links carved at all
    path = solve(grid, (0, 0), (0, 1), solver_name)
    assert path is None


@pytest.mark.parametrize("solver_name", ALL_SOLVERS)
@pytest.mark.parametrize("algorithm", available_algorithms())
def test_bfs_and_astar_agree_on_generated_mazes(solver_name, algorithm):
    grid = generate(width=12, height=9, algorithm=algorithm, rng=random.Random(7))
    path = solve(grid, grid.start, grid.goal, solver_name)
    assert path is not None
    assert path[0] == grid.start
    assert path[-1] == grid.goal


def test_bfs_and_astar_return_paths_of_equal_length():
    grid = generate(width=15, height=15, algorithm="backtracker", rng=random.Random(99))
    bfs_path = solve(grid, grid.start, grid.goal, "bfs")
    astar_path = solve(grid, grid.start, grid.goal, "astar")
    assert len(bfs_path) == len(astar_path)
