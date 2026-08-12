from mazeforge.grid import Grid


def test_cells_covers_full_rectangle():
    grid = Grid(width=3, height=2)
    assert set(grid.cells()) == {
        (0, 0), (0, 1), (0, 2),
        (1, 0), (1, 1), (1, 2),
    }


def test_neighbors_respects_bounds():
    grid = Grid(width=2, height=2)
    assert set(grid.neighbors((0, 0))) == {(0, 1), (1, 0)}
    assert set(grid.neighbors((1, 1))) == {(0, 1), (1, 0)}


def test_link_is_symmetric():
    grid = Grid(width=2, height=1)
    grid.link((0, 0), (0, 1))
    assert grid.is_linked((0, 0), (0, 1))
    assert grid.is_linked((0, 1), (0, 0))


def test_unlinked_cells_report_false():
    grid = Grid(width=2, height=2)
    assert not grid.is_linked((0, 0), (1, 1))


def test_passage_count_counts_undirected_edges():
    grid = Grid(width=2, height=1)
    assert grid.passage_count() == 0
    grid.link((0, 0), (0, 1))
    assert grid.passage_count() == 1


def test_invalid_dimensions_raise():
    import pytest

    with pytest.raises(ValueError):
        Grid(width=0, height=5)


def test_start_and_goal_are_opposite_corners():
    grid = Grid(width=4, height=3)
    assert grid.start == (0, 0)
    assert grid.goal == (2, 3)
