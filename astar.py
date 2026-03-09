# astar.py
from __future__ import annotations
import heapq
from typing import Dict, List, Optional, Set, Tuple

Coord = Tuple[int, int]
Maze = List[List[str]]


def manhattan(a: Coord, b: Coord) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct_path(parent: Dict[Coord, Optional[Coord]], goal: Coord) -> List[Coord]:
    path: List[Coord] = []
    cur: Optional[Coord] = goal
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()
    return path


def astar(maze: Maze, start: Coord, goal: Coord):
    """
    A* with Manhattan heuristic and uniform step cost = 1.
    Returns: (path, explored_set)
    """
    open_heap: List[Tuple[int, int, Coord]] = []  # (f, tie, node)
    tie = 0

    g_cost: Dict[Coord, int] = {start: 0}
    parent: Dict[Coord, Optional[Coord]] = {start: None}
    explored: Set[Coord] = set()

    f0 = manhattan(start, goal)
    heapq.heappush(open_heap, (f0, tie, start))

    moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # R, D, L, U

    while open_heap:
        _, _, current = heapq.heappop(open_heap)

        if current in explored:
            continue
        explored.add(current)

        if current == goal:
            return reconstruct_path(parent, goal), explored

        cr, cc = current
        for dr, dc in moves:
            nr, nc = cr + dr, cc + dc
            if maze[nr][nc] == "#":
                continue
            nxt = (nr, nc)

            tentative_g = g_cost[current] + 1
            if nxt not in g_cost or tentative_g < g_cost[nxt]:
                g_cost[nxt] = tentative_g
                parent[nxt] = current
                tie += 1
                f = tentative_g + manhattan(nxt, goal)
                heapq.heappush(open_heap, (f, tie, nxt))

    return [], explored