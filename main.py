"""
 Main principal du projet
Usage pour execution  avec un seed ou size:
    python main.py
    python main.py --seed 42
    python main.py --seed 42 --size 16
"""

import argparse
from maze import generate_maze, print_maze
from dfs import run_dfs
from bfs import run_bfs
from astar import run_astar


def print_comparison_table(results):
    """Affiche le tableau comparatif des trois algorithmes."""
    print("\n" + "=" * 50)
    print("Tableau Comparatif")
    print("=" * 50)
    header = f"{'Algorithme':<20} {'Noeuds':>8} {'Longueur':>10} {'Temps (ms)':>12}"
    print(header)
    print("-" * 52)
    for name, (path, visited, exec_time) in results.items():
        length = len(path) if path else 0
        nodes = len(visited)
        print(f"{name:<20} {nodes:>8} {length:>10} {exec_time:>12.3f}")
    print()


def main():
    parser = argparse.ArgumentParser(description="Labyrinthe - DFS, BFS, A*")
    parser.add_argument("--seed", type=int, default=None,
                        help="Graine aleatoire pour la reproductibilite")
    parser.add_argument("--size", type=int, default=16,
                        help="Taille du labyrinthe (defaut: 16)")
    args = parser.parse_args()

    print("=" * 50)
    print("Generation du labyrinthe...")
    print(f"Taille : {args.size}x{args.size}  |  Seed : {args.seed}")
    print("=" * 50)

    maze = generate_maze(size=args.size, seed=args.seed)

    print("\nLabyrinthe genere :")
    print_maze(maze)
    print()

    # Execution des trois algorithmes
    results = {}

    print("\n")
    path_dfs, visited_dfs, time_dfs = run_dfs(maze, verbose=True)
    results["DFS"] = (path_dfs, visited_dfs, time_dfs)

    print("\n")
    path_bfs, visited_bfs, time_bfs = run_bfs(maze, verbose=True)
    results["BFS"] = (path_bfs, visited_bfs, time_bfs)

    print("\n")
    path_astar, visited_astar, time_astar = run_astar(maze, verbose=True)
    results["A* (manhattan)"] = (path_astar, visited_astar, time_astar)

    # Tableau comparatif
    print_comparison_table(results)


if __name__ == "__main__":
    main()
