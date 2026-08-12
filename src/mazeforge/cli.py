"""Command-line interface for mazeforge."""
from __future__ import annotations

import random
import sys

import click

from . import generators, render, solvers
from .grid import Grid


@click.command()
@click.option("-w", "--width", default=20, show_default=True, help="Maze width in cells.")
@click.option("-h", "--height", default=10, show_default=True, help="Maze height in cells.")
@click.option(
    "-a",
    "--algorithm",
    default="backtracker",
    show_default=True,
    type=click.Choice(generators.available_algorithms()),
    help="Maze generation algorithm.",
)
@click.option(
    "-s",
    "--solver",
    default="astar",
    show_default=True,
    type=click.Choice(solvers.available_solvers()),
    help="Pathfinding algorithm.",
)
@click.option("--seed", type=int, default=None, help="Random seed for reproducible mazes.")
@click.option("--no-solve", is_flag=True, help="Only generate and print the maze, skip solving.")
@click.option("--no-color", is_flag=True, help="Disable ANSI color in the solution path.")
def main(
    width: int,
    height: int,
    algorithm: str,
    solver: str,
    seed: int,
    no_solve: bool,
    no_color: bool,
) -> None:
    """Generate a maze, solve it, and print the result to the terminal."""
    if width < 1 or height < 1:
        raise click.UsageError("--width and --height must be positive integers.")

    rng = random.Random(seed)
    grid: Grid = generators.generate(width, height, algorithm, rng)

    path = None
    if not no_solve:
        path = solvers.solve(grid, grid.start, grid.goal, solver)
        if path is None:
            click.echo("No path found between start and goal.", err=True)
            sys.exit(1)

    color = not no_color and sys.stdout.isatty()
    click.echo(render.render(grid, path, color=color))

    if path is not None:
        click.echo(f"\nAlgorithm: {algorithm}  Solver: {solver}  Path length: {len(path) - 1} steps")


if __name__ == "__main__":
    main()
