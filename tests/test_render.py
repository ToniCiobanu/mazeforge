from mazeforge.grid import Grid
from mazeforge.render import render
from mazeforge.solvers import solve


def test_render_dimensions_match_grid_size():
    grid = Grid(width=4, height=3)
    output = render(grid, color=False)
    lines = output.split("\n")
    assert len(lines) == grid.height * 2 + 1
    assert all(len(line) == grid.width * 4 + 1 for line in lines)


def test_render_without_path_has_no_markers():
    grid = Grid(width=3, height=3)
    grid.link((0, 0), (0, 1))
    output = render(grid, color=False)
    assert "S" not in output
    assert "G" not in output
    assert "." not in output


def test_render_with_path_marks_start_and_goal():
    grid = Grid(width=3, height=3)
    grid.link((0, 0), (0, 1))
    grid.link((0, 1), (0, 2))
    grid.link((0, 2), (1, 2))
    grid.link((1, 2), (2, 2))
    path = solve(grid, grid.start, grid.goal, "bfs")
    output = render(grid, path, color=False)
    assert "S" in output
    assert "G" in output


def test_render_color_disabled_has_no_ansi_codes():
    grid = Grid(width=2, height=2)
    grid.link((0, 0), (0, 1))
    grid.link((0, 1), (1, 1))
    path = solve(grid, grid.start, grid.goal, "bfs")
    output = render(grid, path, color=False)
    assert "\033" not in output


def test_render_color_enabled_includes_ansi_codes():
    grid = Grid(width=2, height=2)
    grid.link((0, 0), (0, 1))
    grid.link((0, 1), (1, 1))
    path = solve(grid, grid.start, grid.goal, "bfs")
    output = render(grid, path, color=True)
    assert "\033" in output


def test_outer_boundary_is_fully_walled():
    grid = Grid(width=2, height=2)
    output = render(grid, color=False)
    lines = output.split("\n")
    assert lines[0] == "+---+---+"
    assert lines[-1] == "+---+---+"
    assert lines[1][0] == "|"
    assert lines[1][-1] == "|"
