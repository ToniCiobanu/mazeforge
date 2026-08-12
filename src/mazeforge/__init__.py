"""mazeforge: generate and solve mazes from the command line."""

from .grid import Grid
from .generators import available_algorithms, generate
from .solvers import available_solvers, solve

__all__ = ["Grid", "available_algorithms", "generate", "available_solvers", "solve"]
__version__ = "0.1.0"
