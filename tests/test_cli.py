from click.testing import CliRunner

from mazeforge.cli import main


def test_cli_runs_successfully_with_defaults():
    runner = CliRunner()
    result = runner.invoke(main, [])
    assert result.exit_code == 0
    assert "Path length" in result.output


def test_cli_no_solve_skips_solving():
    runner = CliRunner()
    result = runner.invoke(main, ["--no-solve"])
    assert result.exit_code == 0
    assert "Path length" not in result.output


def test_cli_same_seed_is_reproducible():
    runner = CliRunner()
    first = runner.invoke(main, ["--seed", "123", "-w", "10", "-h", "6"])
    second = runner.invoke(main, ["--seed", "123", "-w", "10", "-h", "6"])
    assert first.exit_code == 0
    assert first.output == second.output


def test_cli_different_seeds_usually_differ():
    runner = CliRunner()
    first = runner.invoke(main, ["--seed", "1", "-w", "10", "-h", "6"])
    second = runner.invoke(main, ["--seed", "2", "-w", "10", "-h", "6"])
    assert first.output != second.output


def test_cli_rejects_nonpositive_dimensions():
    runner = CliRunner()
    result = runner.invoke(main, ["-w", "0"])
    assert result.exit_code != 0


def test_cli_rejects_unknown_algorithm():
    runner = CliRunner()
    result = runner.invoke(main, ["-a", "not-a-real-algorithm"])
    assert result.exit_code != 0


def test_cli_all_algorithm_solver_combinations_succeed():
    runner = CliRunner()
    for algorithm in ("backtracker", "prims"):
        for solver in ("bfs", "astar"):
            result = runner.invoke(main, ["-a", algorithm, "-s", solver, "--seed", "5"])
            assert result.exit_code == 0, result.output
