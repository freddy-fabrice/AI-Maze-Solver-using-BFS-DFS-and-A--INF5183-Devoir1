# bfs.py
from __future__ import annotations
from collections import deque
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


def bfs(maze: Maze, start: Coord, goal: Coord):
    """
    Returns: (path, explored_set)
    """
    q = deque([start])
    explored: Set[Coord] = set([start])
    parent: Dict[Coord, Optional[Coord]] = {start: None}

    # 4-neighbors (order doesn't affect optimality, but keep consistent)
    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # R, D, L, U

    while q:
        r, c = q.popleft()

        if (r, c) == goal:
            return reconstruct_path(parent, goal), explored

        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            if maze[nr][nc] == "#":
                continue
            nxt = (nr, nc)
            if nxt in explored:
                continue
            explored.add(nxt)
            parent[nxt] = (r, c)
            q.append(nxt)

    return [], explored