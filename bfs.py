"""
@@@@@@@@@@  Implementation de algo BFS 
"""

import time
from collections import deque
from maze import get_start, get_goal, is_passable, display_exploration


def bfs(maze):
    """
    Recherche en largeur (BFS) utilisant une file (FIFO).
    Garantit le chemin le plus court.

    Retourne:
        path      : liste de tuples (r, c) du chemin S -> G, ou None
        visited   : ensemble des noeuds explores
        exec_time : temps d'execution en ms
    """
    start_time = time.time()

    start = get_start(maze)
    goal = get_goal(maze)
    rows = len(maze)
    cols = len(maze[0])

    # Directions: droite, bas, gauche, puis haut
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    queue = deque()
    queue.append((start, [start]))
    visited = set()
    visited.add(start)

    while queue:
        (r, c), path = queue.popleft()

        if (r, c) == goal:
            exec_time = (time.time() - start_time) * 1000
            return path, visited, exec_time

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and (nr, nc) not in visited
                    and is_passable(maze, nr, nc)):
                visited.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))

    exec_time = (time.time() - start_time) * 1000
    return None, visited, exec_time


def run_bfs(maze, verbose=True):
    """Execution BFS et affichage des resultats."""
    path, visited, exec_time = bfs(maze)

    if verbose:
        print("=" * 50)
        print("BFS - Breadth-First Search")
        print("=" * 50)

        print("\n--- Exploration (cases parcourues marquees 'p') ---")
        display_exploration(maze, visited)

        if path:
            print("\n--- Solution (chemin marque '*') ---")
            display_exploration(maze, visited, path)

            coords = []
            for i, (r, c) in enumerate(path):
                if i == 0:
                    coords.append(f"S({r}, {c})")
                elif i == len(path) - 1:
                    coords.append(f"G({r}, {c})")
                else:
                    coords.append(f"({r}, {c})")
            print("\nChemin: " + " -> ".join(coords))
        else:
            print("\nAucun chemin trouve.")

        print(f"\nNoeuds explores : {len(visited)}")
        print(f"Longueur du chemin : {len(path) if path else 0}")
        print(f"Temps d'execution : {exec_time:.3f} ms")

    return path, visited, exec_time
