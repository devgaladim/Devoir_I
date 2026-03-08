"""
@@@@@@@@@@  Implementation de algo A* 
"""

import time
import heapq
from maze import get_start, get_goal, is_passable, display_exploration


def manhattan(a, b):
    """Distance de Manhattan entre deux points."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(maze):
    """
    Recherche informee A* utilisant une file de priorite.
    f(n) = g(n) + h(n)
      g(n) : cout reel depuis le depart
      h(n) : heuristique (distance de Manhattan jusqu'au but)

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

    # Directions: droite, bas, gauche, haut
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    # File de priorite: (f, g, position, chemin)
    h0 = manhattan(start, goal)
    open_set = [(h0, 0, start, [start])]
    visited = set()

    while open_set:
        f, g, (r, c), path = heapq.heappop(open_set)

        if (r, c) in visited:
            continue
        visited.add((r, c))

        if (r, c) == goal:
            exec_time = (time.time() - start_time) * 1000
            return path, visited, exec_time

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols
                    and (nr, nc) not in visited
                    and is_passable(maze, nr, nc)):
                new_g = g + 1
                new_h = manhattan((nr, nc), goal)
                new_f = new_g + new_h
                heapq.heappush(open_set, (new_f, new_g, (nr, nc), path + [(nr, nc)]))

    exec_time = (time.time() - start_time) * 1000
    return None, visited, exec_time


def run_astar(maze, verbose=True):
    """Execute A* et affiche les resultats."""
    path, visited, exec_time = astar(maze)

    if verbose:
        print("=" * 50)
        print("A* (A-Star) - Manhattan Heuristic")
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
