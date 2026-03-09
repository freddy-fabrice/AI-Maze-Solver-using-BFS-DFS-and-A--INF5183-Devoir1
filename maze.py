# maze.py
from __future__ import annotations
import random
from typing import List, Tuple, Iterable, Optional, Set

Coord = Tuple[int, int]  # (row, col)
Maze = List[List[str]]   # grid of "#", ".", "S", "G"


def manhattan(a: Coord, b: Coord) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def in_bounds(maze: Maze, r: int, c: int) -> bool:
    return 0 <= r < len(maze) and 0 <= c < len(maze[0])


def is_free(maze: Maze, r: int, c: int) -> bool:
    return maze[r][c] != "#"


def get_neighbors(maze: Maze, node: Coord, order: str = "RDLU") -> List[Coord]:
    """
    Returns valid neighbors in a chosen order:
    - "RDLU" means Right, Down, Left, Up (common requirement for DFS order).
    """
    r, c = node
    moves = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1),
    }
    out: List[Coord] = []
    for ch in order:
        dr, dc = moves[ch]
        nr, nc = r + dr, c + dc
        if in_bounds(maze, nr, nc) and is_free(maze, nr, nc):
            out.append((nr, nc))
    return out


def print_maze(maze: Maze) -> None:
    for row in maze:
        print(" ".join(row))


def overlay_maze(
    maze: Maze,
    explored: Optional[Set[Coord]] = None,
    path: Optional[List[Coord]] = None,
) -> Maze:
    """
    Returns a COPY of maze where:
    - explored cells are marked with 'p' (except S,G)
    - path cells are marked with '*'
    Path has priority over explored.
    """
    explored = explored or set()
    path = path or []

    new_grid = [row[:] for row in maze]

    for (r, c) in explored:
        if new_grid[r][c] not in ("S", "G", "#"):
            new_grid[r][c] = "p"

    for (r, c) in path:
        if new_grid[r][c] not in ("S", "G", "#"):
            new_grid[r][c] = "*"

    return new_grid


def _carve_simple_path(size: int, start: Coord, goal: Coord) -> List[Coord]:
    """
    Create a simple random-ish path from start to goal by moving closer,
    occasionally deviating. Guarantees reach goal.
    """
    r, c = start
    gr, gc = goal
    path = [(r, c)]
    rng = random.random

    while (r, c) != (gr, gc):
        candidates: List[Coord] = []
        # preferred moves that reduce manhattan
        if r < gr:
            candidates.append((r + 1, c))
        if r > gr:
            candidates.append((r - 1, c))
        if c < gc:
            candidates.append((r, c + 1))
        if c > gc:
            candidates.append((r, c - 1))

        # sometimes add a side step (still inside inner area)
        side: List[Coord] = []
        for nr, nc in [(r, c + 1), (r, c - 1), (r + 1, c), (r - 1, c)]:
            if 1 <= nr <= size - 2 and 1 <= nc <= size - 2:
                side.append((nr, nc))

        # choose: mostly preferred, sometimes side
        if candidates and rng() < 0.85:
            nr, nc = random.choice(candidates)
        else:
            nr, nc = random.choice(side)

        # keep inside inner area
        nr = max(1, min(size - 2, nr))
        nc = max(1, min(size - 2, nc))

        r, c = nr, nc
        if path[-1] != (r, c):
            path.append((r, c))

    return path


def generate_maze(size: int = 16, wall_prob: float = 0.30, seed: Optional[int] = None) -> Tuple[Maze, Coord, Coord]:
    """
    Generate a maze of given size.
    - Borders are walls '#'
    - Start S at (1,1), Goal G at (size-2,size-2)
    - First carve a guaranteed path from S to G, then add random walls elsewhere.
    """
    if seed is not None:
        random.seed(seed)

    # start with all free inner cells
    maze: Maze = [["." for _ in range(size)] for _ in range(size)]

    # borders walls
    for i in range(size):
        maze[0][i] = "#"
        maze[size - 1][i] = "#"
        maze[i][0] = "#"
        maze[i][size - 1] = "#"

    start: Coord = (1, 1)
    goal: Coord = (size - 2, size - 2)

    # carve guaranteed path cells
    guaranteed_path = set(_carve_simple_path(size, start, goal))

    # place random walls in inner area except guaranteed path cells
    for r in range(1, size - 1):
        for c in range(1, size - 1):
            if (r, c) in guaranteed_path:
                continue
            if random.random() < wall_prob:
                maze[r][c] = "#"

    # set start / goal
    maze[start[0]][start[1]] = "S"
    maze[goal[0]][goal[1]] = "G"

    return maze, start, goal


def path_to_coords_str(path: List[Coord], start_label: str = "S", goal_label: str = "G") -> str:
    if not path:
        return "(aucun chemin)"
    parts = []
    for i, (r, c) in enumerate(path):
        if i == 0:
            parts.append(f"{start_label}({r},{c})")
        elif i == len(path) - 1:
            parts.append(f"{goal_label}({r},{c})")
        else:
            parts.append(f"({r},{c})")
    return " -> ".join(parts)