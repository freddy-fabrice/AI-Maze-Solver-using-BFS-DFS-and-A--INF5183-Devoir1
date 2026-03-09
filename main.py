# main.py
from __future__ import annotations
import argparse
import time
from typing import List, Tuple, Set

from maze import generate_maze, overlay_maze, print_maze, path_to_coords_str

from bfs import bfs
from dfs import dfs
from astar import astar

Coord = Tuple[int, int]


def run_algo(name: str, func, maze, start, goal):
    t0 = time.perf_counter()
    path, explored = func(maze, start, goal)
    t1 = time.perf_counter()

    length = len(path) - 1 if path else 0
    return {
        "name": name,
        "path": path,
        "explored": explored,
        "nodes": len(explored),
        "length": length,
        "time": (t1 - t0),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=None, help="seed for maze generation")
    parser.add_argument("--size", type=int, default=16, help="maze size (default 16)")
    parser.add_argument("--wall", type=float, default=0.30, help="wall probability (default 0.30)")
    parser.add_argument("--show", action="store_true", help="show mazes with explored/path for each algo")
    args = parser.parse_args()

    maze, start, goal = generate_maze(size=args.size, wall_prob=args.wall, seed=args.seed)

    print("\n=== Labyrinthe (original) ===")
    print_maze(maze)
    print(f"\nStart = {start}, Goal = {goal}\n")

    results = []
    results.append(run_algo("DFS", lambda m, s, g: dfs(m, s, g, neighbor_order="RDLU"), maze, start, goal))
    results.append(run_algo("BFS", bfs, maze, start, goal))
    results.append(run_algo("A*", astar, maze, start, goal))

    for res in results:
        print(f"\n=== {res['name']} ===")
        if res["path"]:
            print(f"Chemin (coords): {path_to_coords_str(res['path'])}")
        else:
            print("Aucun chemin trouvé (ceci ne devrait presque jamais arriver avec ce générateur).")

        print(f"Noeuds explorés : {res['nodes']}")
        print(f"Longueur chemin : {res['length']}")
        print(f"Temps (s)       : {res['time']:.6f}")

        if args.show:
            print("\n--- Labyrinthe exploré + chemin ---")
            vis = overlay_maze(maze, explored=res["explored"], path=res["path"])
            print_maze(vis)

    # Tableau comparatif
    print("\n\n=== Tableau comparatif ===")
    print(f"{'Algorithme':<10} {'Noeuds':>8} {'Longueur':>10} {'Temps(s)':>10}")
    print("-" * 42)
    for res in results:
        print(f"{res['name']:<10} {res['nodes']:>8} {res['length']:>10} {res['time']:>10.6f}")



if __name__ == "__main__":
    main()