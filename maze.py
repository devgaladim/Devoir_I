"""
@@@@@@@@@  Generation et gestion du labyrinthe
"""

import random
import sys


def generate_maze(size=16, seed=None):
    """
    Genere un labyrinthe de taille size x size.
    - Les bords sont des murs (#)
    - S est en position (1,1), G est en bas a droite
    -  Avec un chemin valide garanti entre S et G
    """
    if seed is not None:
        random.seed(seed)

    maze = [['#' for _ in range(size)] for _ in range(size)]

    # Recursive backtracking - cellules aux indices impairs (1,3,5,...)
    maze[1][1] = '.'

    def carve(r, c):
        directions = [(0, 2), (2, 0), (0, -2), (-2, 0)]
        random.shuffle(directions)
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 1 <= nr < size - 1 and 1 <= nc < size - 1 and maze[nr][nc] == '#':
                maze[r + dr // 2][c + dc // 2] = '.'
                maze[nr][nc] = '.'
                carve(nr, nc)

    old_limit = sys.getrecursionlimit()
    sys.setrecursionlimit(10000)
    carve(1, 1)
    sys.setrecursionlimit(old_limit)

    maze[1][1] = 'S'

    # G: placer sur la derniere cellule impaire accessible en bas a droite
    # Pour size=16, la derniere cellule impaire est (13,13)
    # Puis ouvrir un passage de (13,13) vers (size-2, size-2) = (14,14)
    last_odd = size - 3 if (size - 2) % 2 == 0 else size - 2
    # Trouver la cellule impaire la plus en bas a droite
    gr_cell = last_odd  # ex: 13 pour size=16
    gc_cell = last_odd

    # Connecter (gr_cell, gc_cell) vers (size-2, size-2)
    # Ouvrir les cases intermediaires
    goal_r, goal_c = size - 2, size - 2
    # Ouvrir la case goal et les cases entre gr_cell et goal
    for r in range(gr_cell, goal_r + 1):
        if maze[r][gc_cell] == '#':
            maze[r][gc_cell] = '.'
    for c in range(gc_cell, goal_c + 1):
        if maze[goal_r][c] == '#':
            maze[goal_r][c] = '.'

    maze[goal_r][goal_c] = 'G'
    return maze


def print_maze(maze):
    for row in maze:
        print(' '.join(row))


def maze_to_string(maze):
    return '\n'.join(' '.join(row) for row in maze)


def get_start(maze):
    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == 'S':
                return (r, c)
    return None


def get_goal(maze):
    for r, row in enumerate(maze):
        for c, cell in enumerate(row):
            if cell == 'G':
                return (r, c)
    return None


def is_passable(maze, r, c):
    return maze[r][c] != '#'


def copy_maze(maze):
    return [row[:] for row in maze]


def display_exploration(maze, visited, path=None):
    display = copy_maze(maze)
    for (r, c) in visited:
        if display[r][c] not in ('S', 'G'):
            display[r][c] = 'p'
    if path:
        for (r, c) in path:
            if display[r][c] not in ('S', 'G'):
                display[r][c] = '*'
    print_maze(display)
