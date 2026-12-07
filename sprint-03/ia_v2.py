# Défi 3 : mon IA de dessins · v2 (un arbre de décision)
# Une fois, dans le terminal : pip install pandas scikit-learn
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

df = pd.read_csv("dessins_mini.csv")
cases = ["p%d" % i for i in range(25)]


def vers_pixels(grille):
    return [1 if c == "#" else 0 for ligne in grille for c in ligne]


tests = [
    [".....", ".###.", ".#.#.", ".###.", "....."],     # un petit rond
    ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"],     # une croix
    [".....", ".....", ".....", "#####", "....."],     # un trait couché
]

# TODO 1 : X = les 25 colonnes des cases, y = la colonne etiquette
# TODO 2 : arbre = DecisionTreeClassifier(random_state=0), puis arbre.fit(X, y)
# TODO 3 : pour chaque test, arbre.predict(pd.DataFrame([vers_pixels(t)], columns=cases))
# TODO 4 : print(export_text(arbre, feature_names=cases)) et lis la 1re question
# TODO 5 : essaie max_depth=2 : que gagne-t-on, que perd-on ?
