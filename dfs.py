# dfs.py
from __future__ import annotations
from typing import Dict, List, Optional, Set, Tuple

Coord = Tuple[int, int]
Maze = List[List[str]]


def reconstruct_path(parent: Dict[Coord, Optional[Coord]], goal: Coord) -> List[Coord]:
    path: List[Coord] = []
    cur: Optional[Coord] = goal
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()
    return path


def dfs(maze: Maze, start: Coord, goal: Coord, neighbor_order: str = "RDLU"):
    """
    DFS with explicit stack.
    neighbor_order default: Right, Down, Left, Up
    Returns: (path, explored_set)
    """
    stack: List[Coord] = [start]
    explored: Set[Coord] = set([start])
    parent: Dict[Coord, Optional[Coord]] = {start: None}

    moves = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1),
    }

    while stack:
        r, c = stack.pop()

        if (r, c) == goal:
            return reconstruct_path(parent, goal), explored

        # IMPORTANT: to respect neighbor_order with stack (LIFO),
        # we push neighbors in reverse order.
        for ch in reversed(neighbor_order):
            dr, dc = moves[ch]
            nr, nc = r + dr, c + dc
            if maze[nr][nc] == "#":
                continue
            nxt = (nr, nc)
            if nxt in explored:
                continue
            explored.add(nxt)
            parent[nxt] = (r, c)
            stack.append(nxt)

    return [], explored