# Maze Solver – DFS, BFS et A*

Projet réalisé dans le cadre du cours **INF5183 – Fondements de l’Intelligence Artificielle**.

## Description

Ce projet implémente trois algorithmes de recherche pour résoudre un labyrinthe :

- Depth First Search (DFS)
- Breadth First Search (BFS)
- A* Search

Le programme génère un labyrinthe et compare les performances des algorithmes selon :

- le nombre de nœuds explorés
- la longueur du chemin
- le temps d'exécution

## Structure du projet

maze.py → génération du labyrinthe  
dfs.py → algorithme DFS  
bfs.py → algorithme BFS  
astar.py → algorithme A*  
main.py → exécution et comparaison

## Exécution
-----------
Dans le terminal :
python main.py --seed 10 --show
Cette commande permet de :

- générer un labyrinthe reproductible grâce au paramètre `seed = 10`
- appliquer les algorithmes DFS, BFS et A*
- afficher le chemin trouvé et les statistiques de performance
- afficher un tableau comparatif des résultats.
-----------
## Exemple de résultat

Le programme affiche :

- le labyrinthe
- les chemins trouvés
- un tableau comparatif des performances

## Etudiant

Freddy-Fabrice Glazan
Université du Québec en Outaouais