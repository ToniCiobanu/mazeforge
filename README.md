# mazeforge

A small, fast command-line tool that generates mazes and solves them,
right in your terminal.

```
+---+---+---+---+---+---+---+---+
| S | .   .   . |               |
+   +   +---+   +   +---+---+   +
| .   . |   | . |   |       |   |
+---+---+   +   +   +   +   +   +
|           | . |       |   |   |
+---+   +   +   +   +---+   +---+
|       |   | . |       |       |
+   +---+---+   +---+---+   +   +
|           | .   .   . |   |   |
+   +---+   +---+---+   +   +   +
|   |   |           | . |   |   |
+   +   +---+   +---+   +---+   +
|           |         .   .   G |
+---+---+---+---+---+---+---+---+

Algorithm: backtracker  Solver: astar  Path length: 15 steps
```

## Why this exists

It's a compact demo of a full, working slice of software: real algorithms
(two maze generators, two pathfinders), a clean package layout, a friendly
CLI, and a test suite that actually checks the interesting invariants
(mazes are fully connected spanning trees, solvers agree on path length,
output is reproducible from a seed) rather than just "it didn't crash."

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Requires Python 3.9+. The only runtime dependency is
[click](https://click.palletsprojects.com/).

## Usage

```bash
mazeforge                                  # 20x10 maze, sensible defaults
mazeforge -w 30 -h 15 --seed 42            # reproducible maze
mazeforge -a prims -s bfs                  # different generator/solver
mazeforge --no-solve                       # just print the maze
mazeforge --help
```

| Option | Description | Default |
|---|---|---|
| `-w, --width` | Maze width in cells | `20` |
| `-h, --height` | Maze height in cells | `10` |
| `-a, --algorithm` | `backtracker` or `prims` | `backtracker` |
| `-s, --solver` | `bfs` or `astar` | `astar` |
| `--seed` | Integer seed for reproducible output | random |
| `--no-solve` | Skip pathfinding, print maze only | off |
| `--no-color` | Disable ANSI coloring of the path | off |

## How it works

- **Generation** (`src/mazeforge/generators.py`) — both algorithms carve a
  *perfect maze*: a spanning tree over the grid, so every cell is reachable
  and there's exactly one simple path between any two cells.
  - `backtracker`: randomized depth-first carve — long, winding corridors.
  - `prims`: randomized Prim's algorithm — shorter, bushier branches.
- **Solving** (`src/mazeforge/solvers.py`) — `bfs` (breadth-first search)
  and `astar` (A* with a Manhattan-distance heuristic) both return a
  shortest path; on a perfect maze there's only one path to find, so they
  always agree.
- **Rendering** (`src/mazeforge/render.py`) — draws the maze as a
  box-drawing ASCII grid, overlaying the solution path (`.`, with `S`/`G`
  endpoints) in green when writing to a terminal.

## Tests

```bash
pytest
```

41 tests cover the grid data structure, both generators (connectivity,
spanning-tree property, determinism), both solvers (correctness on a
hand-built maze, agreement on generated mazes, no-path cases), the
renderer, and the CLI (exit codes, reproducibility, error handling).

## License

MIT — see [LICENSE](LICENSE).
