"""
@@@@@@@@@@   Implementation de algo DFS 
"""

import time
from maze import get_start, get_goal, is_passable, copy_maze, display_exploration


def dfs(maze):
    """
    Recherche en profondeur (DFS) utilisant une pile (LIFO).
    Explore les voisins dans l'ordre: droite, bas, gauche, haut.
    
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

    stack = [(start, [start])]   # (position_courante, chemin_jusqu_ici)
    visited = set()
    visited.add(start)

    while stack:
        (r, c), path = stack.pop()

        if (r, c) == goal:
            exec_time = (time.time() - start_time) * 1000
            return path, visited, exec_time

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and (nr, nc) not in visited
                    and is_passable(maze, nr, nc)):
                visited.add((nr, nc))
                stack.append(((nr, nc), path + [(nr, nc)]))

    exec_time = (time.time() - start_time) * 1000
    return None, visited, exec_time


def run_dfs(maze, verbose=True):
    """Execution DFS et affichage des resultats."""
    path, visited, exec_time = dfs(maze)

    if verbose:
        print("=" * 50)
        print("DFS - Depth-First Search")
        print("=" * 50)

        print("\n--- Exploration (cases parcourues marquees 'p') ---")
        display_exploration(maze, visited)

        if path:
            print("\n--- Solution (chemin marque '*') ---")
            display_exploration(maze, visited, path)

            coords = []
            start = path[0]
            goal = path[-1]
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
