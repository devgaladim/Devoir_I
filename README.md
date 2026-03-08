# Devoir I - INF-5183 Fondements de l'Intelligence Artificielle

## Description
Implementation de trois algorithmes de recherche (DFS, BFS, A*) pour resoudre un labyrinthe 16x16.

## Structure du Projet
```
Devoir_I/
    maze.py          # Generation et gestion du labyrinthe
    dfs.py           # Implementation de DFS
    bfs.py           # Implementation de BFS
    astar.py         # Implementation de A*
    main.py          # Point d'entree principal
    requirements.txt # Dependances (aucune externe requise)
    README.md        # Documentation
```

## Utilisation

### Execution de base
```bash
python main.py
```

### Avec une graine aleatoire (reproductibilite)
```bash
python main.py --seed 42
```

### Avec une taille personnalisee
```bash
python main.py --seed 42 --size 16
```

## Algorithmes implementes

### DFS (Depth-First Search)
- Recherche en profondeur avec une pile (LIFO)
- Exploration dans l'ordre : droite, bas, gauche, haut
- Ne garantit pas le chemin le plus court

### BFS (Breadth-First Search)
- Recherche en largeur avec une file (FIFO)
- Garantit le chemin le plus court

### A* (A-Star)
- Recherche informee avec une file de priorite
- Heuristique : distance de Manhattan h(n) = |xn - xG| + |yn - yG|
- f(n) = g(n) + h(n) ou g(n) est le cout reel depuis le depart

## Affichage
- `#` : mur
- `.` : case libre
- `S` : depart
- `G` : arrivee (goal)
- `p` : case exploree
- `*` : chemin trouve

## Exigences
- Python 3.11
- Aucune dependance externe
